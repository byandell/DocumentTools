#!/usr/bin/env python3
"""
Inbound Deep-Link Checker for DocumentTools.

Scans sibling repositories (e.g., ~/Documents/GitHub) for links pointing to
https://byandell.github.io/DocumentTools/... and validates every target path,
redirect_from alias, and #anchor against the local DocumentTools repository.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

SKIP_DIRS = {
    ".git",
    ".github",
    ".quarto",
    ".Rproj.user",
    ".venv",
    "_site",
    "docs",
    "node_modules",
    "site_libs",
    "__pycache__",
}
DOC_EXTENSIONS = {".md", ".qmd", ".Rmd", ".html"}


@dataclass(frozen=True)
class RouteEntry:
    """Represents a published route in DocumentTools."""

    source_file: Path
    canonical_route: str
    anchors: frozenset[str]
    is_redirect: bool = False


@dataclass(frozen=True)
class Finding:
    """Represents one inbound link check result."""

    source_repo: str
    source_file: str
    line_num: int
    url: str
    status: str
    note: str


def slugify_heading(text: str) -> str:
    """Convert a Markdown heading into a GitHub/Jekyll-compatible anchor slug."""
    cleaned = text.strip().lower().replace("`", "")
    cleaned = re.sub(r"[^a-z0-9\s_-]", "", cleaned)
    return cleaned.replace(" ", "-")


def parse_frontmatter(raw: str) -> tuple[dict[str, str | list[str]], str]:
    """Parse simple YAML frontmatter (title, permalink, redirect_from) using stdlib only."""
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", raw, flags=re.DOTALL)
    if not match:
        return {}, raw

    fm_text = match.group(1)
    body = raw[match.end() :]
    data: dict[str, str | list[str]] = {}
    current_list_key: str | None = None

    for line in fm_text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if current_list_key and stripped.startswith("- "):
            item = stripped[2:].strip().strip("\"'")
            existing = data.setdefault(current_list_key, [])
            if isinstance(existing, list):
                existing.append(item)
            continue
        current_list_key = None
        if ":" in stripped:
            key, val = stripped.split(":", 1)
            key = key.strip()
            val = val.strip()
            if not val:
                data[key] = []
                current_list_key = key
            elif val.startswith("[") and val.endswith("]"):
                items = [
                    x.strip().strip("\"'")
                    for x in val[1:-1].split(",")
                    if x.strip()
                ]
                data[key] = items
            else:
                data[key] = val.strip("\"'")
    return data, body


def extract_anchors(markdown_body: str) -> frozenset[str]:
    """Extract heading anchors from Markdown body, ignoring fenced code blocks."""
    no_code = re.sub(r"^```.*?^```", "", markdown_body, flags=re.DOTALL | re.MULTILINE)
    anchors: set[str] = set()
    for match in re.finditer(r"^#{1,6}\s+(.+)$", no_code, flags=re.MULTILINE):
        heading = match.group(1).strip()
        # Support both GFM (preserves double-hyphen around &) and kramdown (collapses spaces)
        gfm_slug = slugify_heading(heading)
        kramdown_slug = re.sub(r"-+", "-", gfm_slug)
        anchors.add(gfm_slug)
        anchors.add(kramdown_slug)
    return frozenset(anchors)


def normalize_route(path: str) -> str:
    """Normalize a route path so leading slash is present and trailing slash is consistent."""
    if not path:
        return "/"
    if not path.startswith("/"):
        path = "/" + path
    return path


def build_route_index(target_repo: Path) -> dict[str, RouteEntry]:
    """Index canonical routes, redirect_from routes, and static HTML files in DocumentTools."""
    index: dict[str, RouteEntry] = {}
    config_path = target_repo / "_config.yml"
    pretty_mode = False
    if config_path.exists():
        cfg_text = config_path.read_text(encoding="utf-8", errors="ignore")
        pretty_mode = bool(re.search(r"^\s*permalink:\s*pretty\s*$", cfg_text, re.MULTILINE))

    for file_path in sorted(target_repo.rglob("*")):
        if not file_path.is_file():
            continue
        rel = file_path.relative_to(target_repo)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue

        if file_path.suffix == ".md":
            raw = file_path.read_text(encoding="utf-8", errors="ignore")
            fm, body = parse_frontmatter(raw)
            anchors = extract_anchors(body)

            permalink = fm.get("permalink")
            if isinstance(permalink, str) and permalink:
                canonical = normalize_route(permalink)
            elif rel.name in {"README.md", "index.md"}:
                parent_posix = rel.parent.as_posix()
                canonical = "/" if parent_posix == "." else f"/{parent_posix}/"
            elif pretty_mode:
                canonical = f"/{rel.with_suffix('').as_posix()}/"
            else:
                canonical = f"/{rel.with_suffix('.html').as_posix()}"

            entry = RouteEntry(
                source_file=rel,
                canonical_route=canonical,
                anchors=anchors,
                is_redirect=False,
            )
            index[canonical] = entry
            if canonical.endswith("/") and canonical != "/":
                index[canonical.rstrip("/")] = entry

            redirects = fm.get("redirect_from")
            if isinstance(redirects, str):
                redirects = [redirects]
            if isinstance(redirects, list):
                for redir in redirects:
                    r_norm = normalize_route(redir)
                    r_entry = RouteEntry(
                        source_file=rel,
                        canonical_route=canonical,
                        anchors=anchors,
                        is_redirect=True,
                    )
                    index[r_norm] = r_entry
                    if r_norm.endswith("/") and r_norm != "/":
                        index[r_norm.rstrip("/")] = r_entry

        elif file_path.suffix == ".html":
            route = f"/{rel.as_posix()}"
            index[route] = RouteEntry(
                source_file=rel,
                canonical_route=route,
                anchors=frozenset(),
                is_redirect=False,
            )

    return index


def scan_inbound_links(
    scan_dir: Path,
    target_repo: Path,
    base_url: str,
    index: dict[str, RouteEntry],
) -> list[Finding]:
    """Scan sibling repositories for links into base_url and validate them."""
    findings: list[Finding] = []
    target_resolved = target_repo.resolve()
    base_clean = base_url.rstrip("/")
    url_pattern = re.compile(
        re.escape(base_clean) + r'(?:/[^\s<>")\'\]`]*)?',
        flags=re.IGNORECASE,
    )

    if not scan_dir.exists():
        raise FileNotFoundError(f"Scan directory does not exist: {scan_dir}")

    for file_path in sorted(scan_dir.rglob("*")):
        if not file_path.is_file() or file_path.suffix not in DOC_EXTENSIONS:
            continue
        try:
            file_path.resolve().relative_to(target_resolved)
            continue  # Skip files inside DocumentTools itself
        except ValueError:
            pass

        rel_scan = file_path.relative_to(scan_dir)
        if any(part in SKIP_DIRS for part in rel_scan.parts):
            continue

        repo_name = rel_scan.parts[0] if len(rel_scan.parts) > 1 else scan_dir.name
        rel_in_repo = Path(*rel_scan.parts[1:]).as_posix() if len(rel_scan.parts) > 1 else rel_scan.name

        try:
            lines = file_path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue

        for line_num, line in enumerate(lines, start=1):
            for match in url_pattern.finditer(line):
                raw_url = match.group(0).rstrip(".,:;!")
                parsed = urlsplit(raw_url)
                base_path = urlsplit(base_clean).path.rstrip("/")
                sub_path = parsed.path
                if sub_path.lower().startswith(base_path.lower()):
                    sub_path = sub_path[len(base_path) :]
                route = normalize_route(sub_path)
                fragment = parsed.fragment

                entry = index.get(route) or index.get(route.rstrip("/") or "/")
                if entry is None:
                    findings.append(
                        Finding(
                            source_repo=repo_name,
                            source_file=rel_in_repo,
                            line_num=line_num,
                            url=raw_url,
                            status="BROKEN_PATH",
                            note="Target route not found in DocumentTools",
                        )
                    )
                elif fragment and entry.anchors and fragment not in entry.anchors:
                    findings.append(
                        Finding(
                            source_repo=repo_name,
                            source_file=rel_in_repo,
                            line_num=line_num,
                            url=raw_url,
                            status="BROKEN_ANCHOR",
                            note=f"Page exists ({entry.source_file}), but #{fragment} not found",
                        )
                    )
                elif entry.is_redirect:
                    findings.append(
                        Finding(
                            source_repo=repo_name,
                            source_file=rel_in_repo,
                            line_num=line_num,
                            url=raw_url,
                            status="REDIRECT",
                            note=f"Redirects to {base_clean}{entry.canonical_route}",
                        )
                    )
                else:
                    findings.append(
                        Finding(
                            source_repo=repo_name,
                            source_file=rel_in_repo,
                            line_num=line_num,
                            url=raw_url,
                            status="OK",
                            note=str(entry.source_file),
                        )
                    )
    return findings


def format_markdown_report(findings: list[Finding], show_ok: bool = False) -> str:
    """Format findings as a concise Markdown summary and table."""
    counts = {
        status: sum(1 for f in findings if f.status == status)
        for status in ("OK", "REDIRECT", "BROKEN_ANCHOR", "BROKEN_PATH")
    }
    lines = [
        "# Inbound Deep-Link Audit Report",
        "",
        f"- **Total links checked**: {len(findings)}",
        f"- **OK**: {counts['OK']} | **Redirected**: {counts['REDIRECT']} | "
        f"**Broken Anchors**: {counts['BROKEN_ANCHOR']} | **Broken Paths**: {counts['BROKEN_PATH']}",
        "",
    ]
    rows = findings if show_ok else [f for f in findings if f.status != "OK"]
    if rows:
        lines.extend(
            [
                "| Status | Source Repo | File:Line | Target URL | Note |",
                "| :--- | :--- | :--- | :--- | :--- |",
            ]
        )
        for item in rows:
            lines.append(
                f"| `{item.status}` | `{item.source_repo}` | `{item.source_file}:{item.line_num}` "
                f"| {item.url} | {item.note} |"
            )
    else:
        lines.append("All inbound deep links resolve cleanly.")
    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        description="Validate inbound deep links from sibling repos into DocumentTools."
    )
    parser.add_argument(
        "--target-repo",
        type=Path,
        default=Path("."),
        help="Path to the DocumentTools repository (default: current directory).",
    )
    parser.add_argument(
        "--scan-dir",
        type=Path,
        default=Path(".."),
        help="Parent directory containing sibling repositories to scan (default: ..).",
    )
    parser.add_argument(
        "--base-url",
        default="https://byandell.github.io/DocumentTools",
        help="Published base URL of DocumentTools.",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=None,
        help="Optional Markdown report output path.",
    )
    parser.add_argument(
        "--show-ok",
        action="store_true",
        help="Include OK links in the report table.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    args = parse_args(argv)
    index = build_route_index(args.target_repo)
    findings = scan_inbound_links(args.scan_dir, args.target_repo, args.base_url, index)
    report_text = format_markdown_report(findings, show_ok=args.show_ok)
    print(report_text)
    if args.report:
        args.report.write_text(report_text, encoding="utf-8")
    broken = sum(1 for f in findings if f.status in {"BROKEN_PATH", "BROKEN_ANCHOR"})
    return 1 if broken > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
