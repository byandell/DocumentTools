---
title: "Org Profile, Pins & Hub"
parent: "Team with Orgs"
grand_parent: "Share via GitHub"
nav_order: 1
---

# Org Profile, Pins & Hub

GitHub does not redirect `https://github.com/<org>` to `https://<org>.github.io/` or embed the Pages site directly. Instead, you can turn an organization's overview page into a clear front door—and connect it to a metarepo web hub—using four built-in pieces.

- [Connecting `github.com/<org>` to `<org>.github.io`](#connecting-githubcomorg-to-orggithubio)
- [Organization Profile README Patterns](#organization-profile-readme-patterns)
- [Automating Org Profile Setup with `gh` CLI](#automating-org-profile-setup-with-gh-cli)
- [Pinning Organization Repositories (UI-Only)](#pinning-organization-repositories-ui-only)
- [Pairing `<org>.github.io` as a Metarepo Hub](#pairing-orggithubio-as-a-metarepo-hub)

## Connecting `github.com/<org>` to `<org>.github.io`

| Component | Where It Lives | Role |
| :--- | :--- | :--- |
| **Organization Profile README** | Public `<org>/.github` repo → `profile/README.md` | Renders at the top of `https://github.com/<org>` with links to the hub and key repos |
| **Website URL & Description** | Org **Settings → Profile** (`blog`, `description`) | Displays a clickable `https://<org>.github.io/` link right in the org header |
| **Pinned Repositories** | Org **Overview** tab → right sidebar (UI-only) | Highlights up to 6 key repositories for **Public** and/or **Member** views |
| **Organization GitHub Pages** | `<org>/<org>.github.io` (**Settings → Pages**) | Serves `https://<org>.github.io/` from `main` `/` as the full web hub |

## Organization Profile README Patterns

An optional public `.github` repository in an organization provides an organization-level README (`profile/README.md`) and default community health files:

- **Simple overview**: [`byandell-envsys/.github/profile/README.md`](https://github.com/byandell-envsys/.github/blob/main/profile/README.md) — one-paragraph intro and links to resources.
- **Collapsible groups**: [`byandell-sysgen/.github/profile/README.md`](https://github.com/byandell-sysgen/.github/blob/main/profile/README.md) — organizes many repos with HTML `<details>` dropdowns:

  ```html
  <details>
  <summary>QTL Repos</summary>
  <br>
  ...
  </details>
  ```

- **Metarepo hub front door**: [`byandell-syseth/.github/profile/README.md`](https://github.com/byandell-syseth/.github/blob/main/profile/README.md) — links prominently to `https://byandell-syseth.github.io/`, tabulates the core coordination repos (`byandell-syseth.github.io`, `syseth_code`, `syseth_docs`), and groups underlying software and scholarship repos.

## Automating Org Profile Setup with `gh` CLI

With the GitHub CLI (`gh`) authenticated as an organization owner, you can create `<org>/.github`, publish `profile/README.md`, set the org website/description, and verify GitHub Pages from the terminal.

**macOS / Linux (`bash` / `zsh`):**

```bash
# 1. Create the public .github repo
gh repo create <org>/.github --public \
  --description "Organization profile and community health files" --add-readme

# 2. Upload profile/README.md via the Contents API
jq -n --rawfile body profile-readme.md \
  '{message: "Add organization profile README", content: ($body | @base64)}' \
  | gh api -X PUT repos/<org>/.github/contents/profile/README.md --input -

# 3. Set org website URL and description
gh api -X PATCH orgs/<org> \
  -f blog="https://<org>.github.io/" \
  -f description="Short organization description"

# 4. Verify GitHub Pages on <org>.github.io
gh api repos/<org>/<org>.github.io/pages --jq '{status, html_url, source}'
```

**Windows (PowerShell):**

```powershell
# 1. Create the public .github repo
gh repo create <org>/.github --public `
  --description "Organization profile and community health files" --add-readme

# 2. Upload profile/README.md via the Contents API
$b64 = [Convert]::ToBase64String([IO.File]::ReadAllBytes("profile-readme.md"))
@{ message = "Add organization profile README"; content = $b64 } |
  ConvertTo-Json |
  gh api -X PUT repos/<org>/.github/contents/profile/README.md --input -

# 3. Set org website URL and description
gh api -X PATCH orgs/<org> `
  -f blog="https://<org>.github.io/" `
  -f description="Short organization description"

# 4. Verify GitHub Pages on <org>.github.io
gh api repos/<org>/<org>.github.io/pages --jq '{status, html_url, source}'
```

## Pinning Organization Repositories (UI-Only)

GitHub does not provide a REST or GraphQL API for pinning organization repositories, and the UI differs slightly from a personal profile:

1. Open the organization's **Overview** tab (`https://github.com/<org>`, not the **Repositories** tab).
2. In the **right sidebar**, use the **View as** dropdown to select **Public** (and optionally repeat for **Member**).
3. Click **Pin repositories** in the right sidebar. *(Note: **Customize pins** only appears after at least one repository is already pinned; a fresh org has no "Popular repositories" heading.)*
4. Select up to 6 repositories and click **Save pins**.

## Pairing `<org>.github.io` as a Metarepo Hub

When an organization coordinates several independent repositories (separate Git histories, no Git submodules), `<org>.github.io` works well as a thin **metarepo hub**—for example, [`byandell-syseth.github.io`](https://github.com/byandell-syseth/byandell-syseth.github.io) coordinating sibling repos `syseth_code` and `syseth_docs`:

- **Multi-root workspace (`<org>.code-workspace`)**: Opens `.`, `../syseth_code`, and `../syseth_docs` side by side in VS Code or Antigravity (see [Multi-Folder Workspaces for Metarepos](../design/workspace.md)).
- **Machine-readable manifest (`repos.json`)**: Records repo roles, relative paths, and HTTPS/SSH remotes.
- **Architecture & agent metadata (`DESIGN.md`, `AGENTS.md`, `.agents/AGENTS.md`)**: Documents repo boundaries and shared agent rules with `nav_exclude: true` for Jekyll compatibility (see [Design a Metarepo](../design/metarepo.md)).
- **Deferred site generator**: Plain Markdown (`README.md`) publishes immediately on `https://<org>.github.io/`, leaving Jekyll/Just-the-Docs (`_config.yml`) or Quarto (`_quarto.yml`) easy to add later.
