---
title: "Links, Sync & Redirect Stubs"
parent: "Move a Repo"
grand_parent: "Share via GitHub"
nav_order: 1
redirect_from:
  - /github/move/links_redirects.html
---

# Links, Sync & Redirect Stubs

Architectural patterns and scripts for keeping documentation links, configuration files, and legacy GitHub Pages URLs intact when renaming or transferring a repository. See [Move a Repo](README.md) for the step-by-step execution checklists.

- [Core Architecture: The Single Source of Truth](#core-architecture-the-single-source-of-truth)
- [Dual-Link Strategy: Source Viability vs. Rendered Portability](#dual-link-strategy-source-viability-vs-rendered-portability)
- [Automated Markdown Link Synchronization](#automated-markdown-link-synchronization)
- [Preserving Legacy URLs: Redirect Options A vs. B](#preserving-legacy-urls-redirect-options-a-vs-b)
- [Back-Tracing Inbound Links](#back-tracing-inbound-links)

---

## Core Architecture: The Single Source of Truth

Rather than scattering repository URLs, account names, and project identifiers across dozens of files, centralize repository identity attributes into root configuration files:

```mermaid
flowchart TD
    CFG["Configuration (Single Source of Truth)<br/>config.R / _config.yml / .Rproj"] -->|Loads Config| RD["Build Pipeline (render_docs.R / Jekyll / Quarto)"]
    CFG -->|Syncs Links| MD["Markdown Guides (*.md, README, DEVELOPER)"]
    CFG -->|Loads Config| APP["Application Runtime (Shiny / Web App)"]
    CFG -->|Bundled into Build| GHA[".github/workflows/deploy.yaml"]
    RD -->|Generates Clean Assets| DOCS["Pages Output (HTML)"]
    APP -->|Dynamic Host Resolution| BROWSER["Client Browser Session"]
```

### Reference Configurations

#### A. R / Shiny Application Repositories (`config.R`)

```r
# config.R
# Central repository configuration — Single Source of Truth
# Update `owner` or `repo` when transferring or renaming the repository.

GITHUB_CONFIG <- list(
  owner  = "byandell",          # GitHub user or organization
  repo   = "DocumentTools",     # Repository name
  branch = "main"               # Default production branch
)

# Derived URLs (GitHub Pages subdomains are always lowercase)
GITHUB_CONFIG$pages_url <- sprintf("https://%s.github.io/%s", tolower(GITHUB_CONFIG$owner), GITHUB_CONFIG$repo)
GITHUB_CONFIG$repo_url  <- sprintf("https://github.com/%s/%s", GITHUB_CONFIG$owner, GITHUB_CONFIG$repo)
GITHUB_CONFIG$docs_url  <- sprintf("%s/docs", GITHUB_CONFIG$pages_url)
GITHUB_CONFIG$blob_url  <- sprintf("%s/blob/%s", GITHUB_CONFIG$repo_url, GITHUB_CONFIG$branch)
```

> **Avoid Hardcoded Fallback Blocks**: Do **not** duplicate `if (!exists("GITHUB_CONFIG")) { GITHUB_CONFIG <- list(owner = "old_owner", ...) }` inside `SHINY_APP/app.R` or `render_docs.R`. When a repository transfers ownership, fallback blocks silently keep the old owner unless updated manually. Prefer failing loudly (`stop("Missing config.R")`) when `config.R` is absent.

#### B. Jekyll / Documentation Repositories (`_config.yml`)

```yaml
# _config.yml
title: "Document Tools"
description: "Document Tools"
url: "https://byandell.github.io"
baseurl: "/DocumentTools"

nav_external_links:
  - title: DocumentTools Source
    url: https://github.com/byandell/DocumentTools
    opens_in_new_tab: true
```

#### C. RStudio Project Files

When renaming an R-based repository, rename `<OldRepo>.Rproj` to `<NewRepo>.Rproj` so RStudio sessions track the new project container.

---

## Dual-Link Strategy: Source Viability vs. Rendered Portability

Documentation must satisfy two conflicting requirements:

1. **Source Readers on GitHub**: Users reading raw Markdown files on `github.com` need absolute URLs (`https://<owner>.github.io/<repo>/docs/user_guide.html`) so clicking a link opens the live compiled documentation.
2. **Web Visitors & Local Testers**: The compiled HTML site on GitHub Pages or local preview must use clean relative links (`user_guide.html`) so links work offline, in local HTTP servers, and under custom domains.

### Dynamic Relativization at Build Time

Maintain fully qualified absolute URLs in Markdown source files, and configure the build script (`render_docs.R`) to strip the repository prefix when generating HTML:

```r
# In render_docs.R:
# Automatically relativize internal documentation URLs during HTML rendering
docs_pattern <- sprintf("https://%s\\.github\\.io/%s/docs/", GITHUB_CONFIG$owner, GITHUB_CONFIG$repo)
md_content <- gsub(docs_pattern, "", md_content)
# Catch generic fallback pattern in case of legacy links:
md_content <- gsub("https://[a-zA-Z0-9_-]+\\.github\\.io/[a-zA-Z0-9_-]+/docs/", "", md_content)
```

Result:

- On GitHub source view: `[User Guide](https://byandell.github.io/DocumentTools/docs/user_guide.html)` → **Clickable, live documentation**.
- On rendered web page: `<a href="user_guide.html">User Guide</a>` → **Fast, relative, portable link**.

---

## Automated Markdown Link Synchronization

When either `owner` or `repo` changes, an automated synchronization routine scans all Markdown and Quarto files and rewrites obsolete GitHub and GitHub Pages URLs.

### R Implementation

```r
#' Synchronize GitHub repository links across workspace documentation
#'
#' @param old_repo Previous repository name (e.g. "Documentation")
#' @param new_repo New repository name (e.g. "DocumentTools")
#' @param old_owner Previous owner (e.g. "byandell")
#' @param new_owner New owner (default matches old_owner)
#' @param dry_run If TRUE, preview updates without modifying files
sync_markdown_links <- function(old_repo, new_repo,
                                old_owner = "byandell", new_owner = old_owner,
                                dry_run = FALSE) {
  target_files <- list.files(
    pattern = "\\.(md|qmd|R|py|yml|yaml)$",
    recursive = TRUE,
    full.names = TRUE
  )
  # Exclude build, cache, and git directories
  target_files <- target_files[!grepl("^\\./(\\.git|site_libs|\\.quarto|_site)/", target_files)]

  updated_count <- 0

  old_pages <- sprintf("https://%s\\.github\\.io/%s", old_owner, old_repo)
  new_pages <- sprintf("https://%s.github.io/%s", tolower(new_owner), new_repo)

  old_repo_url <- sprintf("https://github\\.com/%s/%s", old_owner, old_repo)
  new_repo_url <- sprintf("https://github.com/%s/%s", new_owner, new_repo)

  for (f in target_files) {
    content <- readLines(f, encoding = "UTF-8", warn = FALSE)
    orig_text <- paste(content, collapse = "\n")
    new_text <- orig_text

    # 1. Update GitHub Pages URLs (case-insensitive for mixed-case org/user names)
    new_text <- gsub(old_pages, new_pages, new_text, ignore.case = TRUE)

    # 2. Update GitHub repository URLs
    new_text <- gsub(old_repo_url, new_repo_url, new_text, ignore.case = TRUE)

    # 3. Update Markdown repository badges/slugs: [old_owner/old_repo]
    old_slug <- sprintf("\\[%s/%s\\]", old_owner, old_repo)
    new_slug <- sprintf("[%s/%s]", new_owner, new_repo)
    new_text <- gsub(old_slug, new_slug, new_text, ignore.case = TRUE)

    if (new_text != orig_text) {
      if (!dry_run) {
        writeLines(strsplit(new_text, "\n")[[1]], f, useBytes = TRUE)
      }
      updated_count <- updated_count + 1
      cat(sprintf("  [%s] %s\n", if (dry_run) "Would update" else "Updated", f))
    }
  }

  invisible(updated_count)
}
```

### Python Implementation

A standalone Python script can be run across any repository without R dependencies:

```python
#!/usr/bin/env python3
import os
import re


def sync_links(
    old_repo: str,
    new_repo: str,
    old_owner: str = "byandell",
    new_owner: str | None = None,
    dry_run: bool = False,
) -> int:
    new_owner = new_owner or old_owner

    patterns = [
        (re.compile(rf"https://{old_owner}\.github\.io/{old_repo}", re.IGNORECASE), f"https://{new_owner.lower()}.github.io/{new_repo}"),
        (re.compile(rf"https://github\.com/{old_owner}/{old_repo}", re.IGNORECASE), f"https://github.com/{new_owner}/{new_repo}"),
        (re.compile(rf"\[{old_owner}/{old_repo}\]", re.IGNORECASE), f"[{new_owner}/{new_repo}]"),
        (re.compile(rf"localhost:4000/{old_repo}/", re.IGNORECASE), f"localhost:4000/{new_repo}/"),
    ]

    updated = 0
    for root, dirs, files in os.walk("."):
        if any(p in root for p in [".git", "site_libs", ".quarto", "_site"]):
            continue
        for f in files:
            if f.endswith((".md", ".qmd", ".yml", ".yaml", ".R", ".py")):
                path = os.path.join(root, f)
                with open(path, "r", encoding="utf-8") as fh:
                    orig = fh.read()
                new_text = orig
                for pattern, replacement in patterns:
                    new_text = pattern.sub(replacement, new_text)
                if new_text != orig:
                    if not dry_run:
                        with open(path, "w", encoding="utf-8") as fh:
                            fh.write(new_text)
                    print(f"[{'WOULD UPDATE' if dry_run else 'UPDATED'}] {path}")
                    updated += 1
    return updated
```

---

## Preserving Legacy URLs: Redirect Options A vs. B

While GitHub automatically issues HTTP 301 redirects for git operations and web code views (`github.com/old_owner/old_repo` → `github.com/new_owner/new_repo`), **GitHub Pages does not forward traffic from obsolete URLs**. As soon as a repository is renamed or transferred to another owner/org, visiting `https://<old_owner>.github.io/<old_repo>/` throws an HTTP 404 error, breaking external bookmarks, paper citations, and search engine links.

Choose the redirect strategy that matches your migration scope:

| Option | Best For | Preserves `github.com/<old_owner>/<old_repo>` Git/Code Redirect? |
| :--- | :--- | :--- |
| **Option A: Redirect Stub Repo** (`<old_owner>/<old_repo>`) | Repository **renames** (e.g., `Documentation` → `DocumentTools`) or transfers **outside** your GitHub domain (e.g., `byandell/MafADiscovery` → `Chalab2022/MafADiscovery`) | **No** — creating a new repo at `<old_owner>/<old_repo>` overrides GitHub's native redirect (include a `README.md` pointing to the new repo) |
| **Option B: User/Org Root Site** (`<old_owner>/<old_owner>.github.io`) | Transfers to an **organization still managed by you** when you already host `<old_owner>.github.io` (e.g., `byandell/ewing` → `byandell-syseth/ewing`) | **Yes** — do **not** create `<old_owner>/<old_repo>`; GitHub keeps `git clone` and `pak::pak("<old_owner>/<old_repo>")` forwarding intact |

```mermaid
flowchart LR
    A["Visitor / External Bookmark<br/>(old_owner.github.io/old_repo/page.html)"] -->|404 Handler| B["404.html / 404.md<br/>(Option A Stub or Option B Root Site)"]
    C["Visitor / Root URL<br/>(old_owner.github.io/old_repo/)"] -->|Meta Refresh| D["index.html<br/>(Option A Stub or Option B old_repo/index.html)"]
    B -->|Path-Preserving Redirect| E["Active Pages Site<br/>(new_owner.github.io/new_repo/page.html)"]
    D -->|Root Redirect| F["Active Pages Site<br/>(new_owner.github.io/new_repo/)"]
```

### Option A: The Redirect Stub Repository Pattern

Use Option A for renames or transfers outside your domain (such as `byandell/MafADiscovery` → `Chalab2022/MafADiscovery`). In a new public repository named `<old_repo>` under `<old_owner>`, place `index.html`, `404.html`, and a short `README.md` pointing to `https://github.com/<new_owner>/<new_repo>`:

#### 1. Root Forwarder (`index.html`)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Redirecting to new site...</title>
  <meta http-equiv="refresh" content="0; url=https://byandell.github.io/DocumentTools/">
  <link rel="canonical" href="https://byandell.github.io/DocumentTools/">
  <script>
    window.location.replace("https://byandell.github.io/DocumentTools/" + window.location.search + window.location.hash);
  </script>
</head>
<body>
  <p>This documentation has moved to <a href="https://byandell.github.io/DocumentTools/">DocumentTools</a>.</p>
</body>
</html>
```

#### 2. Deep-Link Forwarder (`404.html`)

GitHub Pages serves `404.html` for any unrecognized sub-path. This script strips the obsolete repository prefix and routes the reader to the exact corresponding page on the new site:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Redirecting to new site...</title>
  <script>
    const newBase = "https://byandell.github.io/DocumentTools";
    const oldBase = "/Documentation";
    let path = window.location.pathname;
    if (path.startsWith(oldBase)) {
      path = path.slice(oldBase.length);
    }
    window.location.replace(newBase + path + window.location.search + window.location.hash);
  </script>
</head>
<body>
  <p>Redirecting to <a href="https://byandell.github.io/DocumentTools/">DocumentTools</a>...</p>
</body>
</html>
```

#### 3. Activation

Under the stub repository's **Settings → Pages**:

- **Source**: Select **Deploy from a branch**.
- **Branch**: Select `main` (or `master`) and `/ (root)`.
- Click **Save**.

The redirect becomes active globally within 1–2 minutes.

### Option B: User/Org Root Site Redirect (`<old_owner>.github.io`)

Use Option B when transferring a repository into an organization you still manage (such as `byandell/ewing` → `byandell-syseth/ewing`) and you already maintain a user/org Pages repo at `<old_owner>/<old_owner>.github.io`.

1. Do **not** create a new `<old_owner>/<old_repo>` repository (this preserves GitHub's native code/git redirect on `github.com/<old_owner>/<old_repo>`).
2. Add `<old_repo>/index.html` to `<old_owner>/<old_owner>.github.io` using the same root forwarder HTML as Option A (Jekyll copies static `.html` files without frontmatter verbatim).
3. Add a path-guarded redirect block to root `404.md` (Jekyll) or `404.html` so deep links under `/<old_repo>/*` forward cleanly while other 404s remain untouched:

```html
<script>
  if (window.location.pathname === "/ewing" || window.location.pathname.startsWith("/ewing/")) {
    const path = window.location.pathname.slice("/ewing".length);
    window.location.replace("https://byandell-syseth.github.io/ewing" + (path || "/") + window.location.search + window.location.hash);
  }
</script>
```

---

## Back-Tracing Inbound Links

After updating internal links and deploying a redirect stub, audit other repositories that link to the old URL using [Back-Tracing Inbound Links Across Repositories](../../AI/prompts/check_links.md#back-tracing-inbound-links-across-repositories).
