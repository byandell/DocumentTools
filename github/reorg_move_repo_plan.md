---
title: "Plan: Reorganize GitHub Repo Renaming, Transfer & Account Migration Docs"
nav_exclude: true
---

# Plan: Reorganize GitHub Repo Renaming, Transfer & Account Migration Docs

## Prompt

> `https://byandell.github.io/DocumentTools/github/org.html#move-a-github-user-account-to-an-organization` and `https://byandell.github.io/DocumentTools/prompts/move_repo.html` have complementary and perhaps redundant information. Both concern renaming a repo. There may be other related sections. Create a plan to reorganize, with information to be in `github/` perhaps in a new folder if ample amount.

---

## 1. Audit of Current Content & Overlap

Four locations across `DocumentTools` currently touch on moving, renaming, or migrating GitHub repositories:

| Current Location | Lines | Focus | Relationship / Overlap |
| :--- | :---: | :--- | :--- |
| [prompts/move_repo.md](../prompts/move_repo.md) | 426 | Full engineering guide: Renaming (`Scenario A`), Ownership Transfer (`Scenario B`), Single Source of Truth (`config.R`/`_config.yml`), Dual-Link strategy, R/Python sync scripts, Shiny runtime resilience, CI/CD, Redirect Stub repo (`index.html` + `404.html`), checklists | **Misplaced under `prompts/`** — it is a GitHub architecture & migration guide rather than an AI prompt example. |
| [github/org.md](org.md#move-a-github-user-account-to-an-organization) | ~38 | `## Move a GitHub User Account to an Organization` (Jan 2026 deprecation, freeing username, *Move work to an organization* flow, GHES 3.20 & Issue Assignees caveats, 5 references) | **Complementary to `move_repo.md`** — represents `Scenario C` (bulk user-to-org repo migration) and shares transfer caveats. |
| [prompts/check_links.md](../prompts/check_links.md#back-tracing-inbound-links-across-repositories) | ~30 | `## Back-Tracing Inbound Links Across Repositories` | **Post-move verification step** — should stay in `check_links.md` and be cross-linked from the migration checklist. |
| [prompts/migrate.md](../prompts/migrate.md) | 253 | Historical case study migrating content from `R_for_data_sciences` (DSHub) into `Documentation` | **Distinct** (content migration, not GitHub repo rename/transfer) — keep in `prompts/`. |

> **Small cleanup spotted in `github/org.md`**: Line 37 has a missing closing parenthesis (`Institut (DSI`), and line 91 has a local `file:///Users/brianyandell/...` link that won't resolve on GitHub Pages. Both can be fixed while editing `org.md`.

---

## 2. Structural Options in `github/`

Both options stay cleanly within Just-the-Docs' **3-level navigation limit** (`Share Projects with GitHub` → `Move or Rename a GitHub Repo` → optional child pages).

### Option A — Single Unified Page: `github/move_repo.md` *(Recommended for simplicity)*

- **Structure**: Flat inside `github/` (matching every other guide in `github/`).
- **Content**:
  - Move `prompts/move_repo.md` → `github/move_repo.md` (`parent: "Share Projects with GitHub"`, `nav_order: 2`, right below `org.md`).
  - Add **Scenario C: Moving a Personal Account's Work to an Organization** (migrated from `github/org.md` with its 5 GitHub Docs/Changelog references) alongside Scenario A (Rename) and Scenario B (Single-Repo Ownership Transfer).
  - Add a brief step linking to [Back-Tracing Inbound Links](../prompts/check_links.md#back-tracing-inbound-links-across-repositories) at the end of the checklist.
  - Keep a short **3-line summary + cross-link** under `## Move a GitHub User Account to an Organization` in `github/org.md` so the existing anchor `#move-a-github-user-account-to-an-organization` never breaks.
- **Pros**: Matches `github/`'s flat layout, single page to search/read, zero extra navigation clutter.
- **Cons**: ~460 lines on one page (manageable with a top TOC).

### Option B — New Subfolder: `github/move/` *(Best if you prefer shorter modular pages)*

Because the combined material is ~460 lines spanning three distinct concerns, it can split cleanly into a 3-page subfolder:

| File | Just-the-Docs Frontmatter | Scope |
| :--- | :--- | :--- |
| `github/move/README.md` | `title: "Move or Rename a GitHub Repo"`, `parent: "Share Projects with GitHub"`, `has_children: true`, `permalink: /github/move/` | Overview, Failure Modes table, and Step-by-Step Checklists for **Scenario A (Rename)**, **Scenario B (Transfer)**, and **Scenario C (User Account → Organization)** (from `org.md`) + references. |
| `github/move/links_redirects.md` | `parent: "Move or Rename a GitHub Repo"`, `grand_parent: "Share Projects with GitHub"`, `nav_order: 1` | Single Source of Truth (`config.R`/`_config.yml`), Dual-Link Strategy, R & Python Link Sync Scripts, Redirect Stub Repository (`index.html` + `404.html`), and Inbound Link Back-Tracing. |
| `github/move/apps_ci.md` | `parent: "Move or Rename a GitHub Repo"`, `grand_parent: "Share Projects with GitHub"`, `nav_order: 2` | Shiny/Shinylive Runtime Resilience (`resolveDocsUrl`, `rel="opener"`) and Owner/Repo-Agnostic GitHub Actions. |

- **Pros**: Turns a 460-line monolith into 3 focused, scannable pages; gives a clean home if you add more migration topics later.
- **Cons**: First subfolder inside `github/` (though `R/` and `datasci/` already use subfolders cleanly).

---

## 3. Inbound Links & Companion Files to Update

Whichever option is chosen, update every inbound reference cleanly and remove the redundant `prompts/move_repo.md`:

1. [github/README.md](README.md) — Add link under *Additional Pages* (and intro sentence).
2. [github/org.md](org.md) — Condense `## Move a GitHub User Account to an Organization` into a brief pointer to the new location (preserving the anchor) + fix the typo and `file://` link.
3. [prompts/README.md](../prompts/README.md) — Update `Prepare to Move a GitHub Repo` link to point to `../github/...`.
4. [prompts/check_links.md](../prompts/check_links.md) — Update reference to `move_repo.md`.
5. [github/mermaid.md](mermaid.md) — Update the 2 Mermaid diagram index rows (`Core Architecture` and `Redirect Stub Repository Pattern`) to the new file path.
6. [AI/skills_collection.md](../AI/skills_collection.md) — Update the Tier 2 `move-github-repo` source link.
7. [quarto/github.qmd](../quarto/github.qmd) — Update the slide link for moving work/repos to an organization and re-render `quarto/github.html`.
8. Remove `prompts/move_repo.md` once all inbound links are updated and verified.

---

## 4. Verification Plan

- Verify zero remaining broken references to `prompts/move_repo` via `grep`.
- Confirm single `# H1` heading and valid 3-level Just-the-Docs frontmatter across all new/edited `.md` files.
- Re-render [quarto/github.qmd](../quarto/github.qmd) (`quarto render quarto/github.qmd`) and confirm exit code `0`.
