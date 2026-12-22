---
title: "Deploy with Posit Connect"
parent: "Share Projects with GitHub"
nav_order: 7
has_children: true
permalink: /github/connect/
---

# Deploy with Posit Connect

[Posit Connect](https://posit.co/products/enterprise/connect/) is a server platform for hosting and sharing interactive data products—such as R Shiny apps, Python apps (Shiny, Streamlit, Dash, FastAPI), and Quarto documents—directly from GitHub repositories or local deployment bundles.

Whereas [GitHub Pages](../pages/README.md) serves static HTML and client-side WebAssembly apps, Posit Connect runs live R and Python server processes, manages reproducible package environments with `renv` / `venv`, and provides institutional server-side authentication and encrypted environment variables.

- [When to Use Posit Connect vs. GitHub Pages](#when-to-use-posit-connect-vs-github-pages)
- [Core Deployment Workflow](#core-deployment-workflow)
- [Posit Connect References](#posit-connect-references)
- Additional Pages
  - [Manage Dependencies with `renv`](renv.md)
  - [Deploy Data with AWS S3 Bucket](s3bucket.md)
  - [Access Control & Secrets on Posit Connect](access.md)

---

## When to Use Posit Connect vs. GitHub Pages

| Need | Best Fit | Related Guide |
| :--- | :--- | :--- |
| Static docs, Quarto reports, or client-side Shinylive / Vite apps | **GitHub Pages** | [Publish GitHub Pages](../pages/README.md), [Serverless Deployment](../pages/serverless.md) |
| Pre-publication static Quarto report needing a shared passphrase | **GitHub Pages + StatiCrypt** | [Password Protect for GitHub Pages](../pages/password.md), [Private Repos with Public Report](../design/private.md) |
| Live R/Python Shiny app, large datasets, or server-side access control | **Posit Connect** | [Manage Dependencies with `renv`](renv.md), [Deploy Data with AWS S3 Bucket](s3bucket.md), [Access Control & Secrets](access.md) |

---

## Core Deployment Workflow

1. **Keep app bundles lightweight**: Commit only application code (`app.R`), dependency manifests (`manifest.json` / `renv.lock`), and small docs (`help.md`) in the deployment folder (`deploy/<AppName>/`). Keep large datasets out of Git and serve them from object storage (see [Deploy Data with AWS S3 Bucket](s3bucket.md)).
2. **Pin package sources cleanly**: Install GitHub-hosted packages via `renv::install()` (not `devtools::install_github()` or local `R CMD INSTALL`) before snapshotting or generating `manifest.json` (see [Manage Dependencies with `renv`](renv.md)).
3. **Configure access and secrets in the Connect UI**: Set viewer permissions in the **Access** panel and store credentials (such as read-only S3 keys) as encrypted values in the **Vars** panel (see [Access Control & Secrets on Posit Connect](access.md)).

---

## Posit Connect References

- [Posit Connect](https://posit.co/products/enterprise/connect/)
- [R Package Management on Posit Connect](https://docs.posit.co/connect/admin/r/package-management/)
- [Using `renv` with Posit Connect](https://pkgs.rstudio.com/renv/articles/rsconnect.html)
- [FounderTools](https://byandell-sysgen.github.io/FounderTools/) — Reference suite architecture for Posit Connect + S3/FST deployments.
