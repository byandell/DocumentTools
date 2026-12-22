---
title: "Password Protect for GitHub Pages"
parent: "Publish GitHub Pages"
grand_parent: "Share Projects with GitHub"
nav_order: 8
redirect_from:
  - /github/password.html
  - /github/password/
---

# Password Protect for GitHub Pages

During development of ideas in research,
or when working with confidential or sovereign data,
it is important to protect ideas and data.
One way to do that for GitHub Pages
is to use a password to protect a document
or public facing page.

## Password Protection for Quarto Document

A reusable workflow for rendering a Quarto document (`.qmd`)—including interactive HTML widgets such as Plotly—into a self-contained HTML page, encrypting it with **StatiCrypt** (client-side AES-256), and publishing it to [GitHub Pages](README.md) via [GitHub Actions](actions.md).

- [1. Prerequisites](#1-prerequisites)
- [2. One-Time GitHub Repository Setup](#2-one-time-github-repository-setup)
- [3. Generic GitHub Actions Workflow (`.github/workflows/publish.yml`)](#3-generic-github-actions-workflow-githubworkflowspublishyml)
- [4. Triggering & Verifying a Deployment](#4-triggering--verifying-a-deployment)
- [5. Local Preview & Testing](#5-local-preview--testing)
- [6. Rotating the Password or Making the Site Public](#6-rotating-the-password-or-making-the-site-public)
- [7. Security Boundaries](#7-security-boundaries)

---

## 1. Prerequisites

- A Quarto document (`<path/to/report>.qmd`) configured with `embed-resources: true` under `format: html` so all CSS, JavaScript, and interactive widgets live inside a single HTML file (required for StatiCrypt to encrypt the entire page):

```yaml
format:
  html:
    embed-resources: true
```

- A GitHub repository with GitHub Actions enabled.

---

## 2. One-Time GitHub Repository Setup

### Step A: Add the `SITE_PASSWORD` Secret

1. Open your repository on GitHub and go to **Settings → Secrets and variables → Actions**.
2. Make sure you are on the **Secrets** tab (the default tab—**not** the **Variables** tab; variables are stored in plaintext and shown in logs, whereas secrets are encrypted and masked).
3. Under the **Repository secrets** section (not *Environment secrets*, because the build/encrypt job runs outside the `github-pages` deployment environment), click **New repository secret**.
4. Fill in the two fields:
   - **Name:** `SITE_PASSWORD` (exact uppercase spelling to match {% raw %}`${{ secrets.SITE_PASSWORD }}`{% endraw %} in the workflow).
   - **Secret:** Type or paste a strong passphrase that you choose (GitHub does **not** auto-generate one; aim for 16+ characters, such as 4+ random words). Save a copy in your password manager so you can share it with collaborators.
5. Click **Add secret**.

#### Can You View or Modify `SITE_PASSWORD` Later?

- **View:** **No.** GitHub secrets are **write-only**. Once saved, GitHub shows only the secret's name and last-updated timestamp—never its value. (This is why keeping a copy in a password manager is important.)
- **Modify:** **Yes.** Click the **pencil (Update)** icon next to `SITE_PASSWORD` under **Repository secrets** to overwrite it with a new passphrase, or click the **trash** icon to delete it. After updating the secret, re-run the workflow so the newly encrypted HTML uses the updated passphrase.

### Step B: Enable GitHub Pages via GitHub Actions

1. Go to **Settings → Pages**.
2. Under **Build and deployment → Source**, select **GitHub Actions**.

---

## 3. Generic GitHub Actions Workflow (`.github/workflows/publish.yml`)

Adapt the `paths`, R/Python dependencies, and `<path/to/report>.qmd` path for your repository:

{% raw %}

```yaml
name: Publish Protected Quarto Report

on:
  workflow_dispatch:
  push:
    branches: [main]
    paths:
      - "<path/to/report>.qmd"
      - ".github/workflows/publish.yml"

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: "pages"
  cancel-in-progress: false

jobs:
  build-and-encrypt:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Quarto
        uses: quarto-dev/quarto-actions/setup@v2

      - name: Set up R
        uses: r-lib/actions/setup-r@v2
        with:
          use-public-rspm: true

      - name: Install R packages
        shell: Rscript {0}
        run: |
          install.packages(c("dplyr", "readr", "plotly", "htmlwidgets", "knitr", "rmarkdown"))

      - name: Render Quarto report
        run: |
          quarto render <path/to/report>.qmd
          mkdir -p _site
          cp <path/to/report>.html _site/index.html
          touch _site/.nojekyll

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: "20"

      - name: Encrypt report with StatiCrypt
        env:
          SITE_PASSWORD: ${{ secrets.SITE_PASSWORD }}
        run: |
          if [ -z "$SITE_PASSWORD" ]; then
            echo "Error: SITE_PASSWORD repository secret is not set." >&2
            exit 1
          fi
          npx --yes staticrypt@3 _site/index.html \
            -p "$SITE_PASSWORD" \
            -d _site \
            --remember false \
            --template-title "Protected Report" \
            --template-instructions "Enter the passphrase to view this report."

      - name: Upload GitHub Pages artifact
        uses: actions/upload-pages-artifact@v3
        with:
          path: _site

  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    needs: build-and-encrypt
    steps:
      - name: Deploy to GitHub Pages
        id: deployment
        uses: actions/deploy-pages@v4
```

{% endraw %}

> **Note on `.nojekyll`:** Creating `_site/.nojekyll` prevents GitHub Pages from running Jekyll over Quarto/Plotly output assets.

---

## 4. Triggering & Verifying a Deployment

- **Automatic:** Pushing changes to `main` that match the workflow's `paths` triggers a build and deployment.
- **Manual:** Go to **Actions → `<Workflow Name>` → Run workflow** to publish on demand (useful right after adding or rotating `SITE_PASSWORD`).
- **Live URL:** Shown in the `deploy` job summary and under **Settings → Pages**.

---

## 5. Local Preview & Testing

### Preview Unencrypted Report

```bash
quarto render <path/to/report>.qmd
open <path/to/report>.html
```

### Optional: Test StatiCrypt Encryption Locally

Requires Node.js:

```bash
mkdir -p _site
cp <path/to/report>.html _site/index.html
npx --yes staticrypt@3 _site/index.html -p "test-passphrase" -d _site --remember false
open _site/index.html
```

Remove temporary local outputs (`_site/` and rendered `.html` files) before committing if you prefer to keep `main` source-only.

---

## 6. Rotating the Password or Making the Site Public

- **Rotate password:** Overwrite `SITE_PASSWORD` under **Settings → Secrets and variables → Actions → Secrets → Repository secrets**, then manually re-run the workflow in the **Actions** tab.
- **Remove password protection later:** Delete the `Set up Node.js` and `Encrypt report with StatiCrypt` steps from `.github/workflows/publish.yml` and push to `main`.

---

## 7. Security Boundaries

- **Appropriate use:** Client-side AES-256 encryption via StatiCrypt is well-suited for sharing pre-publication research reports with collaborators when paired with a strong passphrase.
- **Not appropriate for regulated data:** Do **not** host human PHI or legally restricted data on public GitHub Pages even when encrypted with StatiCrypt; use server-side authentication (e.g., GitHub Enterprise private Pages, Posit Connect, or Cloudflare Access) instead.
- **Never commit secrets:** Keep the passphrase exclusively in the `SITE_PASSWORD` repository secret.
