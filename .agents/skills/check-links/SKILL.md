---
name: check-links
description: >-
  Audit external HTTP/HTTPS URLs, internal relative Markdown links, and inbound
  cross-repo references before moving or removing documentation files. Use when
  the user asks to check broken links, audit URLs, or back-trace inbound links.
---

# Check Links & Audit Broken References

Companion guide: `prompts/check_links.md` (and `scripts/check_links.py` in `DocumentTools`).

## Steps

1. **External URL Audit**:
   - Run `python3 scripts/check_links.py` (or `--file <path>` for a single document).
   - Optional flags: `--ignore-ssl`, `--threads 30`, `--timeout 5`, `--wayback-year <YYYY>`, `--report <path>`.
   - Inspect `link_check_report.md` (gitignored) for status codes `>= 400`, timeouts, or SSL errors.
2. **Categorize & Resolve Broken URLs**:
   - **Slug/structure change (404)**: Search the root domain for the moved page and update the URL.
   - **Bot-blocked / paywalled but valid**: Verify in a browser or mark with `⚠️` rather than deleting.
   - **Permanently dead**: Replace with a Wayback Machine snapshot (`--wayback-year`) or remove after confirming with the user.
   - **Never hallucinate replacement URLs**; only use empirically verified URLs.
3. **Internal Relative Link Audit**:
   - Verify all relative `.md`, `.html`, and `#anchor` links resolve to existing files and headings.
4. **Back-Trace Inbound Links Before Moving or Removing Files**:
   - Search local repos (`grep -rn "<filename>" .`) and GitHub (`owner:<org> "<filename>"`) to find inbound links before deleting or renaming pages.

## Verification

- Re-run `python3 scripts/check_links.py --file <edited-file>` (or full scan) and confirm resolved links return HTTP `< 400` or exit code `0`.
