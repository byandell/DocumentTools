---
title: "DocumentTools Companion Skills"
parent: "Context Engineering"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 3
---

# DocumentTools Companion Skills Collection

This page documents the design plan and inventory for turning the repeatable workflows in `DocumentTools` into a companion collection of executable Agent Skills under `.agents/skills/`. See [Create and Use AI Skills](skills.md) for the broader skills guide and daily usage instructions.

- [Prompt Used to Generate This Plan](#prompt-used-to-generate-this-plan)
- [1. Inventory of Embedded Workflows (Proto-Skills)](#1-inventory-of-embedded-workflows-proto-skills)
  - [Tier 1 — High-Reuse Core Skills](#tier-1--high-reuse-core-skills)
  - [Tier 2 — Specialized Skills](#tier-2--specialized-skills)
- [2. Repo Placement: Inside `DocumentTools` vs. Separate Repo](#2-repo-placement-inside-documenttools-vs-separate-repo)
- [3. How to Attach & Employ These Skills in Antigravity IDE](#3-how-to-attach--employ-these-skills-in-antigravity-ide)

---

## Prompt Used to Generate This Plan

> "It seems that this repo has a bunch of skills embedded in it. If this is correct, develop a plan to create a collection of skills as a companion to the repo contents. Suggest whether those skills should be part of this repo or belong in another repo. Suggest how those skills can be attached (or however employed) with Antigravity IDE."

Yes — `DocumentTools` already contains **10+ repeatable, multi-step workflows** documented as human-readable prompt blueprints (mostly in [`prompts/`](../prompts/)). Converting the highest-value ones into structured `SKILL.md` packages turns this documentation site into an **executable toolkit** that AI agents can load on demand across all your projects.

---

## 1. Inventory of Embedded Workflows (Proto-Skills)

### Tier 1 — High-Reuse Core Skills

These 6 skills are implemented in `.agents/skills/<skill-name>/SKILL.md`:

| Skill Name | Skill File | Source Guide in `DocumentTools` | What It Automates |
| :--- | :--- | :--- | :--- |
| **`check-links`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/check-links/SKILL.md) | [prompts/check_links.md](../prompts/check_links.md) | Audits internal relative links, external HTTP URLs, and back-traces inbound links before moving/removing files |
| **`quarto-slides`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/quarto-slides/SKILL.md) | [prompts/quarto.md](../prompts/quarto.md) | Creates/updates RevealJS decks (`custom.scss`, `embed-resources: true`, `history: false`, Slide 2 TOC anchors, `quarto render`) and R-to-`.pptx` decks |
| **`agents-craft`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/agents-craft/SKILL.md) | [prompts/agents_craft_templates.md](../prompts/agents_craft_templates.md), [AI/agents.md](agents.md) | Scaffolds token-efficient (20–35 line) CRAFT-structured `AGENTS.md` files by repo archetype (R/Shiny, Python, Polyglot, Docs, Academic) |
| **`refactor-docs`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/refactor-docs/SKILL.md) | [prompts/refactor.md](../prompts/refactor.md), [prompts/justthedocs.md](../prompts/justthedocs.md) | Refactors Markdown / Just-the-Docs folders: concise `README.md` indexes, single H1 + TOC hygiene, Jekyll frontmatter, and stub consolidation |
| **`r-workflow-package`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/r-workflow-package/SKILL.md) | [prompts/workflow.md](../prompts/workflow.md) | Refactors monolithic R scripts into `R/` package functions (`roxygen2`), a clean `workflow.qmd`, and reproducible outputs |
| **`version-r-history`** | [`SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/version-r-history/SKILL.md) | [prompts/github.md](../prompts/github.md) | Reconstructs clean Git commit history from legacy `*_v1.R`, `*_v2.R` files without overwriting the versioned originals |

### Tier 2 — Specialized Skills

Candidates to add later as needed:

- **`devel-guide`** ([prompts/devel_guide.md](../prompts/devel_guide.md)) — Scaffolds a `DEVELOPER.md` architecture blueprint.
- **`move-github-repo`** ([prompts/move_repo.md](../prompts/move_repo.md)) — Pre-transfer audit checklist before moving a GitHub repo.
- **`shiny-gallery`** ([prompts/gallery.md](../prompts/gallery.md), [prompts/debouncer.md](../prompts/debouncer.md)) — Builds a Shinylive/Quarto Shiny gallery and iframe/Plotly debouncer patterns.
- **`render-rmd-pages`** ([prompts/render_rmd.md](../prompts/render_rmd.md)) — Renders R Markdown reports for GitHub Pages (`docs/.nojekyll`).

---

## 2. Repo Placement: Inside `DocumentTools` vs. Separate Repo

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

## 3. How to Attach & Employ These Skills in Antigravity IDE

Antigravity discovers skills automatically via **progressive disclosure** (only `name` and `description` are loaded upfront; the full `SKILL.md` loads only when triggered). Four attachment patterns are supported:

### A. Automatic Inside `DocumentTools`

Place skills in `DocumentTools/.agents/skills/<skill-name>/SKILL.md`. Antigravity walks up from your current working directory to the repository root and discovers them automatically whenever you open `DocumentTools`.

### B. Global Machine-Wide Attachment (Recommended for Daily Use)

Register your local `DocumentTools` skills folder once in `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    {
      "path": "~/Documents/GitHub/DocumentTools/.agents/skills"
    }
  ]
}
```

Every repository you open in Antigravity IDE (R packages, Python projects, Quarto sites) then has access to your `DocumentTools` skills—no copying or symlinking. You can optionally add `"include_only"` or `"exclude"` arrays to filter which skills are active globally.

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

### D. Packaged as an Antigravity Plugin (Team Sharing & Toggle Control)

Wrap the folder with a `plugin.json` manifest (`plugins/document-tools/plugin.json` + `skills/` + optional `rules/AGENTS.md`) and register via `plugins.json`. This provides a single on/off switch in Antigravity **Settings → Plugins** (or `agy plugin enable` / `disable`) and lets collaborators install the full bundle in one step.
