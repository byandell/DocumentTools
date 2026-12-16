---
title: "DocumentTools Companion Skills"
parent: "Create and Use AI Skills"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 1
redirect_from:
  - /AI/skills_companion.html
  - /AI/skills/companion.html
---

# DocumentTools Companion Skills

This page documents the executable companion skills stored in [`.agents/skills/`](https://github.com/byandell/DocumentTools/tree/main/.agents/skills) and how to attach them across your other repositories. See [Create and Use AI Skills](README.md) for general Agent Skills concepts, authoring guidelines, and [how local skills relate to GitHub](README.md#relation-of-skills-on-your-computer-and-github).

- [Using `DocumentTools` as an Executable Toolkit](#using-documenttools-as-an-executable-toolkit)
- [Inventory of Embedded Workflows](#inventory-of-embedded-workflows)
  - [Tier 1: High-Reuse Core Skills](#tier-1-high-reuse-core-skills)
  - [Tier 2: Specialized Skills](#tier-2-specialized-skills)
- [Repo Placement: Inside `DocumentTools` vs. Separate Repo](#repo-placement-inside-documenttools-vs-separate-repo)
- [How to Attach and Employ These Skills in Antigravity IDE](#how-to-attach-and-employ-these-skills-in-antigravity-ide)

---

## Using `DocumentTools` as an Executable Toolkit

**Prompt used to generate this plan:**

> "It seems that this repo has a bunch of skills embedded in it. If this is correct, develop a plan to create a collection of skills as a companion to the repo contents. Suggest whether those skills should be part of this repo or belong in another repo. Suggest how those skills can be attached (or however employed) with Antigravity IDE."

A documentation repository like `DocumentTools` does not have to be a passive reference site that you copy-paste prompts from. By pairing the narrative guides in [`prompts/`](../../prompts/) with concise `SKILL.md` runbooks in [`.agents/skills/`](https://github.com/byandell/DocumentTools/tree/main/.agents/skills), `DocumentTools` becomes an **executable toolkit** across all of your repositories:

1. **Single source of truth**: Keep the human-readable rationale, examples, and background in `prompts/*.md`, and keep the crisp step-by-step execution checklist in `.agents/skills/<skill-name>/SKILL.md`.
2. **Zero duplication across repos**: Instead of copying prompt files into every R package, Python project, or Quarto site you maintain, point Antigravity IDE at your local `DocumentTools/.agents/skills` folder once.
3. **Lightweight via progressive disclosure**: Even if `DocumentTools` holds a dozen skills, only each skill's `name` and `description` are visible until you ask for a matching task (e.g., *"check broken links"*, *"refactor this R script into a package"*, or *"scaffold an `AGENTS.md`"*).

---

## Inventory of Embedded Workflows

### Tier 1: High-Reuse Core Skills

These 7 skills are implemented in `.agents/skills/<skill-name>/SKILL.md`:

| Skill Name | Skill File | Source Guide in `DocumentTools` | What It Automates |
| :--- | :--- | :--- | :--- |
| **`check-links`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/check-links/SKILL.md) | [prompts/check_links.md](../../prompts/check_links.md) | Audits internal relative links, external HTTP URLs, and back-traces inbound links before moving/removing files |
| **`quarto-slides`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/quarto-slides/SKILL.md) | [prompts/quarto.md](../../prompts/quarto.md) | Creates/updates RevealJS decks (`custom.scss`, `embed-resources: true`, `history: false`, Slide 2 TOC anchors, `quarto render`) and R-to-`.pptx` decks |
| **`agents-craft`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/agents-craft/SKILL.md) | [prompts/agents_craft_templates.md](../../prompts/agents_craft_templates.md), [AI/agents.md](../agents.md) | Scaffolds token-efficient (20–35 line) CRAFT-structured `AGENTS.md` files by repo archetype (R/Shiny, Python, Polyglot, Docs, Academic) |
| **`refactor-docs`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/refactor-docs/SKILL.md) | [prompts/refactor.md](../../prompts/refactor.md), [prompts/justthedocs.md](../../prompts/justthedocs.md) | Refactors Markdown / Just-the-Docs folders: concise `README.md` indexes, single H1 + TOC hygiene, Jekyll frontmatter, and stub consolidation |
| **`r-workflow-package`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/r-workflow-package/SKILL.md) | [prompts/workflow.md](../../prompts/workflow.md) | Refactors monolithic R scripts into `R/` package functions (`roxygen2`), a clean `workflow.qmd`, and reproducible outputs |
| **`version-r-history`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/version-r-history/SKILL.md) | [prompts/github.md](../../prompts/github.md) | Reconstructs clean Git commit history from legacy `*_v1.R`, `*_v2.R` files without overwriting the versioned originals |
| **`volcano-plot`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/volcano-plot/SKILL.md) | [datasci/volcano.md](../../datasci/volcano.md), [R/visualize/volcano.md](../../R/visualize/volcano.md) | Builds interactive R volcano plots (`plotly` + optional `limma`) from CSV/TSV/XLSX with BH FDR $q$ vs. raw $p$ toggle and optional `bslib` Shiny module/app |

### Tier 2: Specialized Skills

Candidates to add later as needed:

- **`devel-guide`** ([prompts/devel_guide.md](../../prompts/devel_guide.md)) — Scaffolds a `DEVELOPER.md` architecture blueprint.
- **`move-github-repo`** ([github/move/README.md](../../github/move/README.md)) — Pre-transfer audit checklist before moving or renaming a GitHub repo.
- **`shiny-gallery`** ([prompts/gallery.md](../../prompts/gallery.md), [prompts/debouncer.md](../../prompts/debouncer.md)) — Builds a Shinylive/Quarto Shiny gallery and iframe/Plotly debouncer patterns.
- **`render-rmd-pages`** ([prompts/render_rmd.md](../../prompts/render_rmd.md)) — Renders R Markdown reports for GitHub Pages (`docs/.nojekyll`).

---

## Repo Placement: Inside `DocumentTools` vs. Separate Repo

**Recommendation: Start inside `DocumentTools`** (with a clean path to split into a lightweight plugin repo later).

| Criterion | Inside `DocumentTools` (`.agents/skills/`) | Separate Repo (e.g., `DocumentTools-skills`) |
| :--- | :--- | :--- |
| **Doc-Skill Sync** | **Strong** — each `SKILL.md` evolves in the same commit as its `prompts/*.md` guide | Risk of drift between prose docs and skills |
| **Maintenance Overhead** | Low — single repo, already indexed by GitHub `type=ai_resources` | Extra repo, CI, and release maintenance |
| **Jekyll / Site Impact** | Clean — Jekyll ignores dot-folders (`.agents/`) by default | Clean |
| **Sharing with Others** | Easy for you locally; collaborators clone the whole docs repo | Lightweight clone; ideal for distributing as an installable plugin |

**Suggested evolution**:

1. **Phase 1 (Current)**: Author skills directly inside `DocumentTools/.agents/skills/<skill-name>/SKILL.md`. Keep each `SKILL.md` concise (~40–60 lines) and point back to the full narrative in `prompts/*.md`.
2. **Phase 2 (Optional, once stable)**: If collaborators (e.g., Attie Lab or ESIIL) want to install just the skills without cloning `DocumentTools`'s rendered HTML slides and images, package the stable skills into a lightweight companion plugin repo (`plugin.json` + `skills/`).

---

## How to Attach and Employ These Skills in Antigravity IDE

Antigravity discovers skills automatically via **progressive disclosure** (only `name` and `description` are loaded upfront; the full `SKILL.md` loads only when triggered). Because `skills.json` reads local filesystem paths (see [Relation of Skills on Your Computer and GitHub](README.md#relation-of-skills-on-your-computer-and-github)), point it at your local clone of `DocumentTools` using one of four patterns:

### A. Automatic Inside `DocumentTools`

Place skills in `DocumentTools/.agents/skills/<skill-name>/SKILL.md`. Antigravity walks up from your current working directory to the repository root and discovers them automatically whenever you open `DocumentTools`.

### B. Global Machine-Wide Attachment (Recommended for Daily Use)

Add the following entry to `~/.agents/skills.json` (`%USERPROFILE%\.agents\skills.json` on Windows) *(if the file already exists, add the `{ "path": ... }` object to its existing `"entries"` array instead of overwriting it)*:

```json
{
  "entries": [
    {
      "path": "/Users/<user-name>/Documents/GitHub/DocumentTools/.agents/skills"
    }
  ]
}
```

**Note:** Use the full absolute path with your personal `<user-name>` instead of `~/` (e.g., `"C:/Users/<user-name>/Documents/GitHub/DocumentTools/.agents/skills"` on Windows).
The home `~/` requires extra steps to get expanded and will interfere in the discovery of skills.

Because Antigravity IDE's global discovery root is `~/.gemini/config/` (`%USERPROFILE%\.gemini\config\` on Windows — just like your `AGENTS.md` symlink in [Agents and Workspace Rules](../agents.md#user-level-rules-agentsagentsmd)), symlink `skills.json` into it so Antigravity loads it across all repositories:

```bash
# macOS / Linux
mkdir -p ~/.gemini/config
ln -sf ~/.agents/skills.json ~/.gemini/config/skills.json
```

```powershell
# Windows (PowerShell — requires Developer Mode enabled or Run as Administrator)
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config"
New-Item -ItemType SymbolicLink -Force -Path "$env:USERPROFILE\.gemini\config\skills.json" -Target "$env:USERPROFILE\.agents\skills.json"
```

Every repository you open in Antigravity IDE (R packages, Python projects, Quarto sites) then has access to your `DocumentTools` skills—no copying or symlinking of individual skills. You can optionally add `"include_only"` or `"exclude"` arrays to filter which skills are active globally, and verify discovery in another repo by asking *"Which custom skills do you have available?"*.

### C. Per-Project Opt-In (Selective Attachment)

In any specific repository, add `.agents/skills.json` pointing to your local `DocumentTools` clone with `"include_only"`:

```json
{
  "entries": [
    {
      "path": "~/Documents/GitHub/DocumentTools/.agents/skills",
      "include_only": ["r-workflow-package", "agents-craft"]
    }
  ]
}
```

### D. Packaged as an Antigravity Plugin (Team Sharing and Toggle Control)

Wrap the folder with a `plugin.json` manifest (`plugins/document-tools/plugin.json` + `skills/` + optional `rules/AGENTS.md`) and register via `plugins.json`. This provides a single on/off switch in Antigravity **Settings → Plugins** (or `agy plugin enable` / `disable`) and lets collaborators install the full bundle in one step.

#### What Is `plugin.json`?

`plugin.json` is the **manifest file** that marks a directory as a self-contained, versioned AI agent plugin. Rather than sharing loose `SKILL.md` files one by one, a plugin bundles **skills** (`skills/`), **rules** (`rules/AGENTS.md`), **custom subagents**, **lifecycle hooks** (`hooks.json`), and **MCP server configs** (`mcp_config.json`) into a single namespaced package:

```json
{
  "$schema": "https://antigravity.google/schemas/v1/plugin.json",
  "name": "document-tools",
  "displayName": "DocumentTools Skills",
  "version": "1.0.0",
  "description": "Reusable workflows for link auditing, Quarto slides, CRAFT AGENTS.md, and R package refactoring."
}
```

- **Antigravity**: Reads `plugin.json` at the plugin root (or `.antigravity-plugin/plugin.json`) and validates it via `agy plugin validate`.
- **Claude Code**: Uses the same manifest pattern at `.claude-plugin/plugin.json`, so a single repository can expose skills cleanly to both tools.

**References:**

- [Google Antigravity Documentation: Plugins](https://antigravity.google/docs/plugins)
- [Claude Code Documentation: Plugins](https://code.claude.com/docs/en/plugins)
- [Claude Code Plugins Reference (`plugin.json` Schema)](https://code.claude.com/docs/en/plugins-reference)
