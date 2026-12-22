---
title: "Access Control & Secrets on Posit Connect"
parent: "Deploy with Posit Connect"
grand_parent: "Share Projects with GitHub"
nav_order: 3
---

# Access Control & Secrets on Posit Connect

When deploying pre-publication research apps, internal dashboards, or data-backed Shiny applications to [Posit Connect](README.md), authentication and secret management happen **server-side**—keeping credentials, private repositories, and restricted content out of public GitHub and browser source code.

- [Viewer Access Control (Access Panel)](#viewer-access-control-access-panel)
- [Encrypted Environment Variables (Vars Panel)](#encrypted-environment-variables-vars-panel)
- [Publishing Credentials & API Keys](#publishing-credentials--api-keys)
- [Posit Connect vs. Password-Protected GitHub Pages](#posit-connect-vs-password-protected-github-pages)
- [Related Guides](#related-guides)

---

## Viewer Access Control (**Access** Panel)

Every deployed content item in Posit Connect has an **Access** panel where owners control who can view or collaborate on the app:

- **Anyone — no login required**: Publicly accessible (appropriate for published papers, open demos, and public data portals).
- **All users — login required**: Restricted to authenticated users on your institutional Posit Connect server (e.g., campus SSO / LDAP / OAuth).
- **Specific users or groups**: Restricted to named collaborators or lab groups—ideal for pre-publication studies or internal review.

You can also assign **Collaborators** (co-owners who can update settings, view logs, and manage **Vars**) separately from **Viewers** (who can only interact with the published content).

---

## Encrypted Environment Variables (**Vars** Panel)

Never commit API tokens, database passwords, or AWS S3 keys to Git, `.Renviron`, or `.env` files. Instead, inject them at runtime via the content item's **Vars** panel:

1. Open the deployed content item in Posit Connect and select **Vars**.
2. Add each configuration variable (`FOUNDER_DATA_BACKEND`, `FOUNDER_S3_BUCKET`, `FOUNDER_S3_PREFIX`, etc.) and secret credential (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, database passwords, API tokens).
3. Save changes and restart the content process so the running R or Python workers pick up the updated environment.

**Best practices:**

- **Least-privilege read-only credentials**: Give deployed apps read-only credentials scoped to a single prefix or database schema (see [Credentials & IAM Scoping](s3bucket.md#2-credentials--iam-scoping)).
- **Never log secrets**: Startup diagnostics may log non-secret settings (backend type, bucket name, prefix, cache directory), but must never print secret values.
- **Keep a checked-in `.env.example`**: Document required variable names with placeholder values in Git while keeping any local `.env` file in `.gitignore`.

---

## Publishing Credentials & API Keys

- **Interactive publishing**: Publishers authenticate from RStudio / Positron (`rsconnect`) using their personal Connect account or API key.
- **Automated CI publishing (GitHub Actions)**: Store a dedicated Posit Connect API key (`CONNECT_API_KEY`) and server URL (`CONNECT_SERVER`) in GitHub **Settings → Secrets and variables → Actions → Repository secrets** (never in workflow YAML or repository variables).
- **Private GitHub repositories**: For git-backed publishing from a private GitHub repo, configure a GitHub personal access token (or institutional GitHub App integration) on the Connect server rather than embedding tokens in URLs or `DESCRIPTION` files.

---

## Posit Connect vs. Password-Protected GitHub Pages

| Criterion | Posit Connect (**Access** + **Vars**) | GitHub Pages + StatiCrypt |
| :--- | :--- | :--- |
| **Authentication model** | Server-side institutional login & user/group ACLs | Client-side AES-256 encryption with a shared passphrase |
| **Secret storage** | Encrypted server-side **Vars** (never sent to browser) | No server-side secrets (static HTML only) |
| **Live R / Python runtime** | Yes (Shiny, Quarto, APIs, scheduled reports) | No (static HTML or client-side WebAssembly only) |
| **Appropriate for regulated / PHI data** | Depends on institutional server compliance (often approved with proper IT governance) | **No** — never host regulated data or PHI on public GitHub Pages |
| **Best use case** | Live data apps, private collaborator portals, S3/DB-backed dashboards | Lightweight pre-publication Quarto HTML reports with zero server overhead |

For lightweight static reports when you do not need a Posit Connect server, see [Password Protect for GitHub Pages](../pages/password.md) and [Private Repos with Public Report](../design/private.md).

---

## Related Guides

- [Deploy with Posit Connect](README.md)
- [Manage Dependencies with `renv`](renv.md)
- [Deploy Data with AWS S3 Bucket](s3bucket.md)
- [Password Protect for GitHub Pages](../pages/password.md)
- [Private Repos with Public Report](../design/private.md)
