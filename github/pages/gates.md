---
title: "Quality Gates & Post-Deploy Verification"
parent: "Publish GitHub Pages"
grand_parent: "Share Projects with GitHub"
nav_order: 6
---

# Quality Gates & Post-Deploy Verification

Publishing a static site or data tool without a backend server does not mean skipping software assurance. Across the [ATNI Climate](https://github.com/atniclimate) portfolio (detailed in [pfGuides: Quality Gates & Verification](https://byandell.github.io/pfGuides/topics/gates/)), projects treat **merging a commit as necessary but not sufficient** — pairing static delivery with deterministic verification across four stages.

- [The Four-Stage Verification Model](#the-four-stage-verification-model)
- [1. Pre-Commit & Local Static Gates](#1-pre-commit--local-static-gates)
- [2. Cloud CI Build & Boundary Gates](#2-cloud-ci-build--boundary-gates)
- [3. Post-Deploy Live Proof](#3-post-deploy-live-proof)
- [4. Client Runtime & Workstation Self-Checks](#4-client-runtime--workstation-self-checks)
- [Practical Checklist for Data Science Repos](#practical-checklist-for-data-science-repos)

---

## The Four-Stage Verification Model

```mermaid
flowchart LR
  S1["1. Pre-Commit &amp; Local Gate<br/>hooks · leak scanners ·<br/>zero-network &amp; allowlist checks"]
  S2["2. Cloud CI Gate<br/>build · unit/contract tests ·<br/>boundary validator"]
  S3["3. Post-Deploy Live Audit<br/>SHA/nonce probe · HTTP Range ·<br/>Playwright + axe WCAG"]
  S4["4. Runtime Self-Check<br/>Web Crypto SHA-256 shards/DB ·<br/>CLI doctor &amp; preflight"]

  S1 --> S2 --> S3 --> S4
```

---

## 1. Pre-Commit & Local Static Gates

Local gates run on the maintainer's workstation where private drafts or raw data may exist, catching leaks before bytes ever reach Git:

- **Pre-commit hooks**: Block binary databases (`.db`, `.sqlite*`), credentials, or unmasked contact details (`ResIST`).
- **Verbatim leak scanners**: Compare local restricted drafts against the public output folder (e.g., 10-word shingle matching in `atni-task-force`'s `check_t1_leak.py`).
- **Exact file allowlists & offline checks**: Verify that only permitted file types and paths exist in `docs/` or `site/` (`check-pages-files.mjs` in `policy-sentinel`, `validate_public.py` in `atni-task-force` and `climate-action-taskforce`) and fail if any runtime network call or external CDN asset slips into an offline build (`tools/check.py` in `climate-curriculum`).
- **Staleness checks (`--check`)**: Prove generated HTML, JSON, or PDFs match their editable sources without rewriting files (`rebuild_all.py --check`, `build.py --check`).

---

## 2. Cloud CI Build & Boundary Gates

GitHub Actions workflows enforce deterministic checks on every pull request or push to `main` (see [Deploy with GitHub Actions](actions.md)):

- **Gated Pages deploys**: Run a boundary validator (`validate_public.py`) or build/size/contract gate (`npm run gate` + `strip:sourcemaps`) before `actions/upload-pages-artifact`; any failure halts deployment.
- **Read-only CI for local-only tools**: Even repositories that never deploy to GitHub Pages (such as native workstation tools like `ocr-engine-next`) use `permissions: contents: read` workflows to run synthetic-fixture SHA-256 sovereignty guards, lint/test suites, and banned-dependency checks (`cargo deny check`).

---

## 3. Post-Deploy Live Proof

CDN caching, misconfigured `.nojekyll` files, or broken HTTP `Range` headers can break a live site even when the build succeeds. Post-deploy audits verify the published URL directly:

- **Build-identity & Range probes**: Stamp the Git commit SHA and CI run nonce into the built HTML, then trigger a `workflow_run` audit (`verify-live.yml` in `dynamic-drought-module`) to confirm the live DOM matches `HEAD` and that `.pmtiles` archives answer HTTP `Range` requests — automatically opening a GitHub Issue on divergence.
- **Headless browser & accessibility audits**: Run Playwright against the live or staged URL to enforce request budgets, WCAG 2.2 AA / axe accessibility checks, responsive viewport fit, and PDF/DOCX export integrity (`verify-demo-browser.mjs` in `policy-sentinel`, `probe.js` in `climate-curriculum`, `presenter-fit.mjs` in `climate-action-taskforce`).

---

## 4. Client Runtime & Workstation Self-Checks

Verification can also run at load time in the visitor's browser or on the operator's workstation:

- **Browser Web Crypto SHA-256 checks**: Static apps that load JSON shards or SQLite-WASM databases (`ResIST`, `climate-action-taskforce`, `policy-sentinel`) verify downloaded bytes against a bundled SHA-256 manifest via `crypto.subtle.digest('SHA-256', ...)` before trusting the data.
- **Workstation diagnostics**: Local CLI tools provide `doctor` and `preflight` commands (`ocr-engine-next`) to verify external binaries, SHA-256 manifests, and batch limits before processing documents.

---

## Practical Checklist for Data Science Repos

1. Add a single local verification command (e.g., `npm run gate`, `pytest`, `quarto render`, or `python scripts/validate_public.py`) and document it in `AGENTS.md`.
2. Pair `.gitignore` exclusions for raw/private data with an automated boundary check before publishing `docs/` or `site/`.
3. Include `.nojekyll` at the root of static GitHub Pages outputs so underscore-prefixed folders are served intact.
4. For critical public tools, add a lightweight post-deploy check confirming the live URL serves the expected build and passes accessibility checks.

*See [Deploy a Serverless Interactive Website](serverless.md) for deployment patterns, [What is an AI Harness?](../../AI/tools/harness.md) for execution harnesses, and [pfGuides: Quality Gates & Verification](https://byandell.github.io/pfGuides/topics/gates/) for the full 9-repo matrix.*
