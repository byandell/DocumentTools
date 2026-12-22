---
title: "Private Repos with Public Report"
parent: "Design a GitHub Repository"
grand_parent: "Share Projects with GitHub"
nav_order: 3
redirect_from:
  - /github/private.html
  - /github/private/
---

# Private Repos with Public Report

Often a research team has a collection of work in various stages—some ready to share and others still private, pre-publication, or confidential. GitHub repositories must be either **public** or **private**, and on **GitHub Free**, publishing [GitHub Pages](../pages/README.md) is only available for **public** repositories. (GitHub Pro and Team allow GitHub Pages from private repos, though the published site itself remains publicly accessible; only GitHub Enterprise Cloud supports private access-controlled Pages.)

This guide compares patterns for keeping working data and drafts private while still publishing interactive reports—especially the **public `metarepo` + private working repo(s)** architecture.

- [Comparing Approaches](#comparing-approaches)
- [Architecture: Public `metarepo` and Private Working Repos](#architecture-public-metarepo-and-private-working-repos)
- [Deployment Patterns (Keeping Raw Data Off Public GitHub)](#deployment-patterns-keeping-raw-data-off-public-github)
  - [Pattern A (Recommended): Local Render and Encrypt](#pattern-a-recommended-local-render-and-encrypt)
  - [Pattern B: Private-Repo GitHub Actions Deploy](#pattern-b-private-repo-github-actions-deploy)
  - [Pattern C: Public `metarepo` Actions with Secret Fetch](#pattern-c-public-metarepo-actions-with-secret-fetch)
- [Alternative: Single Public Repo with `.gitignore`](#alternative-single-public-repo-with-gitignore)
- [Security Boundaries and Related Guides](#security-boundaries-and-related-guides)

---

## Comparing Approaches

| Approach | GitHub Backup of Private Work | Visibility of Code & Methods | CI / Setup Complexity | Privacy Strength |
| :--- | :--- | :--- | :--- | :--- |
| **Public `metarepo` + Private working repo(s)** | **Yes** (backed up in private repo) | Private code stays in private repo; `metarepo` holds only portal/published outputs | Moderate (two repos, optional deploy token) | **High** for pre-publication work (especially with [StatiCrypt](../pages/password.md)) |
| **Single public repo + `.gitignore` exclusions** | **No** (excluded `data/` and `doc/` stay local-only) | Methods/scripts in the repo are public | **Low** (single repo) | Moderate (requires careful `.gitignore` allowlists and leak checks) |
| **Server-authenticated hosting (Posit Connect / GitHub Enterprise)** | **Yes** (private repo) | Private | Higher (institutional server/plan required) | **Required** for regulated data or human PHI |

---

## Architecture: Public `metarepo` and Private Working Repos

One clean way to organize a multi-project research portfolio is to separate **private working repositories** from a **public `metarepo`** (see [Metarepos & Synthetic Monorepos](metarepo.md)):

- **Private working repo(s)**: Hold raw or processed data, exploratory scripts, analysis methods, and draft Quarto/R Markdown reports, with full Git history and GitHub backup.
- **Public `metarepo`**: Acts as the team's publishing portal and report hub, hosting GitHub Pages (`gh-pages` branch or Actions artifact) and coordinating links across one or more underlying projects.
- **Optional password protection**: Individual reports can be encrypted with [Password Protect for GitHub Pages](../pages/password.md) (`staticrypt`) before publishing so collaborators must enter a passphrase to view them.

```mermaid
flowchart LR
  subgraph PRIV["Private Working Repos (GitHub Private)"]
    R1["study-a-private (data, code, draft .qmd)"]
    R2["study-b-private (data, code, draft .qmd)"]
  end

  subgraph PUB["Public Metarepo (GitHub Public)"]
    META["team-reports-metarepo (portal index + encrypted/sanitized HTML)"]
    PAGES["GitHub Pages (collaborator report site)"]
  end

  R1 -->|"encrypted or sanitized HTML"| META
  R2 -->|"encrypted or sanitized HTML"| META
  META -->|"gh-pages / Actions"| PAGES
```

---

## Deployment Patterns (Keeping Raw Data Off Public GitHub)

When publishing through a public `metarepo`, raw data and private drafts should never be committed to the public repository. Three deployment patterns balance convenience against privacy:

### Pattern A (Recommended): Local Render and Encrypt

1. Work inside your **private repo** locally (data, scripts, and `<report-name>.qmd` stay private and backed up to the private GitHub repo).
2. Render `<report-name>.qmd` (with `embed-resources: true`) and encrypt it locally with `staticrypt` (see [Local Preview & Testing](../pages/password.md#5-local-preview--testing)).
3. Push **only** the encrypted `<report-name>.html` (plus `.nojekyll`) to the public `metarepo`'s publishing branch (`gh-pages` or `docs/`).

**Why this is safest:** Raw data and private source code never touch the public repository or public CI logs—GitHub only ever holds the AES-256 encrypted HTML page, and no cross-repo personal access token (PAT) is required.

### Pattern B: Private-Repo GitHub Actions Deploy

1. Keep the Quarto source, build workflow, and `SITE_PASSWORD` secret inside the **private repo** (where GitHub Actions logs are private to collaborators).
2. In the private repo's [GitHub Actions](../pages/actions.md) workflow, render the report, encrypt it with `staticrypt`, and push only the encrypted HTML + `.nojekyll` to the public `metarepo` using a fine-grained PAT or deploy key stored as a private-repo secret.

**Why choose this:** Preserves automated cloud builds on every push while keeping source code, data access, and build logs inside the private repo.

### Pattern C: Public `metarepo` Actions with Secret Fetch

1. Store a private download URL (e.g., from Box or cloud storage) or a fine-grained read-only PAT in the public `metarepo`'s **Repository secrets**.
2. Inside `.github/workflows/publish.yml`, download the required data files (e.g., CSV/TSV/RDS) at build time, run `quarto render`, encrypt with `staticrypt`, and deploy to GitHub Pages.

> **Caution (Public Actions Logs):** In a **public** repository, GitHub Actions build logs are publicly readable. Although GitHub masks registered secrets, any data summaries, column names, file paths, or warning messages printed to stdout during rendering will be visible in the public log. Prefer Pattern A or Pattern B whenever build output could reveal sensitive details.

---

## Alternative: Single Public Repo with `.gitignore`

Instead of maintaining separate private and public repositories, you can use a single public repo with `data/` and `doc/` folders excluded via `.gitignore` (or a strict root `.gitignore` allowlist—see [Sovereignty, Boundary Gates & Local-Only Repos](README.md#sovereignty-boundary-gates--local-only-repos)):

- **Pros**: Simpler day-to-day workflow with only one repository to manage.
- **Cons**: Excluded data and draft documents are **not** backed up to GitHub, and every code file you commit requires an explicit decision about what methods are safe to expose publicly.

---

## Security Boundaries and Related Guides

- **Appropriate for pre-publication research**: Client-side AES-256 encryption (`staticrypt`) on a public `metarepo` works well for sharing work-in-progress interactive reports with collaborators using a strong passphrase.
- **Not appropriate for regulated data or PHI**: Do **not** host human PHI or legally restricted data on public GitHub Pages even when encrypted. Use server-side authentication (such as Posit Connect or GitHub Enterprise private Pages); see [Security Boundaries](../pages/password.md#7-security-boundaries).
- **Related guides**:
  - [Design a GitHub Repository](README.md)
  - [Metarepos & Synthetic Monorepos](metarepo.md)
  - [Multi-Folder Workspaces for Metarepos](workspace.md)
  - [Password Protect for GitHub Pages](../pages/password.md)
  - [Publish GitHub Pages](../pages/README.md)
  - [Deploy with GitHub Actions](../pages/actions.md)
