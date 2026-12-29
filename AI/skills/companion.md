---
title: "DocumentTools Companion Skills"
parent: "Launch Skills"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 1
redirect_from:
  - /AI/skills_companion.html
  - /AI/skills/companion.html
---

# DocumentTools Companion Skills

This page documents the executable companion skills hosted canonically in the lightweight sister repository [**`byandell/DocumentSkills`**](https://github.com/byandell/DocumentSkills/tree/main/skills) and how to attach them across your repositories. See [Launch Skills](README.md) for general Agent Skills concepts and authoring guidelines, [Plan DocumentSuite Metarepo](documentskills.md) for the sister-repo architecture, [Stage Prompt-to-Skills Lifecycle](lifecycle.md) for how prompts incubate into skill candidates, and [Skills Autonomy & Portability Workflow](autonomy.md) for zero-prompt portability rules and the candidate-to-graduated promotion guide.

- [Using `DocumentTools` + `DocumentSkills` as an Executable Toolkit](#using-documenttools--documentskills-as-an-executable-toolkit)
- [Inventory of Companion Skills](#inventory-of-companion-skills)
  - [Active Graduated Skills (14 Skills in `DocumentSkills`)](#active-graduated-skills-14-skills-in-documentskills)
  - [Selective Presets (`presets/*.json`)](#selective-presets-presetsjson)
- [Repo Placement: Inside `DocumentTools` vs. Separate Repo](#repo-placement-inside-documenttools-vs-separate-repo)
- [How to Attach and Employ These Skills in Antigravity IDE](#how-to-attach-and-employ-these-skills-in-antigravity-ide)
  - [Choosing Between `skills.json` and Plugin Install](#choosing-between-skillsjson-and-plugin-install)
- [Organize and Scale a Growing Skill Collection](#organize-and-scale-a-growing-skill-collection)

---

## Using `DocumentTools` + `DocumentSkills` as an Executable Toolkit

### Original Prompt

> It seems that this repo has a bunch of skills embedded in it. If this is correct, develop a plan to create a collection of skills as a companion to the repo contents. Suggest whether those skills should be part of this repo or belong in another repo. Suggest how those skills can be attached (or however employed) with Antigravity IDE.

A documentation repository like `DocumentTools` does not have to be a passive reference site that you copy-paste prompts from. By pairing the narrative guides in [`AI/prompts/`](../prompts/) with self-contained `SKILL.md` runbooks in the sister repository [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills), the metarepo becomes an **executable toolkit** across all of your repositories:

1. **Single source of truth**: Keep the human-readable rationale, examples, and teaching slides in `DocumentTools`, and keep the self-contained `SKILL.md` checklists and helper scripts canonically in [`DocumentSkills/skills/`](https://github.com/byandell/DocumentSkills/tree/main/skills).
2. **Zero duplication across repos**: Instead of copying prompt files into every R package, Python project, or Quarto site you maintain, clone `DocumentSkills` (`< 1 MB`) once and point Antigravity IDE at your local `DocumentSkills/skills` folder.
3. **Lightweight via progressive disclosure**: Even with a growing catalog of skills, only each skill's `name` and `description` are visible until you ask for a matching task (e.g., *"check broken links"*, *"refactor this R script into a package"*, or *"scaffold an `AGENTS.md`"*).

---

## Inventory of Companion Skills

> **Note:** "Wave 1" and "Wave 2" below are documentation labels for prioritization—not subfolders inside `skills/`. See [Organize and Scale a Growing Skill Collection](#organize-and-scale-a-growing-skill-collection) for how to expose selective presets or domain bundles.

### Active Graduated Skills (14 Skills in `DocumentSkills`)

These 14 self-contained skills (Wave 1 + Wave 2) live in [`DocumentSkills/skills/<skill-name>/SKILL.md`](https://github.com/byandell/DocumentSkills/tree/main/skills):

| Skill Name | Preset | Skill File (`DocumentSkills`) | Source Guide in `DocumentTools` | What It Automates (with Bundled Assets) |
| :--- | :--- | :--- | :--- | :--- |
| **`check-links`** | `docs`, `core` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/check-links/SKILL.md) | [prompts/check_links.md](../prompts/check_links.md) | Audits internal relative links, external HTTP URLs, and inbound cross-repo links (`scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py`) |
| **`quarto-slides`** | `docs` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/quarto-slides/SKILL.md) | [prompts/quarto.md](../prompts/quarto.md) | Creates/updates RevealJS decks (including PDF-to-slides distillation with cropped figures) and R-to-`.pptx` decks (`assets/custom.scss`, `references/deck-template.qmd`, `references/pdf-to-slides.md`) |
| **`refactor-docs`** | `docs`, `core` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/refactor-docs/SKILL.md) | [prompts/refactor.md](../prompts/refactor.md), [prompts/justthedocs.md](../prompts/justthedocs.md) | Refactors Markdown / Just-the-Docs folders: concise `README.md` indexes, single H1 + TOC hygiene, Jekyll frontmatter, and stub consolidation (`references/just-the-docs.md`) |
| **`render-rmd-pages`** | `docs` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/render-rmd-pages/SKILL.md) | [prompts/render_rmd.md](../prompts/render_rmd.md) | Pre-renders `.Rmd` tutorials into self-contained Jekyll `.md` pages with base64 plots and optional interactive HTML widgets (generalized `scripts/render_rmd.R`, `references/frontmatter-pattern.md`) |
| **`video-outline`** | `docs` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/video-outline/SKILL.md) | [guides/video.md](../../guides/video.md) | Captures timestamped YouTube outlines (`yt-dlp`, `jq`, normalized VTT) and optional Just-the-Docs in-place player seek (`scripts/normalize_vtt.py`, `assets/head_custom.html`, `references/outline-template.md`) |
| **`agents-craft`** | `repo`, `core` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/agents-craft/SKILL.md) | [prompts/agents_craft_templates.md](../prompts/agents_craft_templates.md), [AI/context/agents.md](../context/agents.md) | Scaffolds token-efficient (20–35 line) CRAFT-structured `AGENTS.md` files by repo archetype (`references/templates.md`) |
| **`devel-guide`** | `repo` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/devel-guide/SKILL.md) | [prompts/devel_guide.md](../prompts/devel_guide.md) | Scaffolds contributor-facing `DEVELOPER.md` architecture guides and vignettes (`references/archetypes.md`) |
| **`move-github-repo`** | `repo` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/move-github-repo/SKILL.md) | [github/move/README.md](../../github/move/README.md) | Runs pre-/post-migration audits for renaming, transferring, or org-moving a GitHub repo (`references/move-checklist.md`) |
| **`repo-design-audit`** | `repo` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/repo-design-audit/SKILL.md) | [github/design/README.md](../../github/design/README.md) | Audits repo archetype, build-output boundaries, sovereignty gates, and `.agents` fit (`references/archetypes-checklist.md`) |
| **`nested-design`** | `r-dev` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/nested-design/SKILL.md) | [datasci/nested.md](../../datasci/nested.md) | Analyzes nested/repeated-measures GRCBD data (`nlme::lme` REML, BH FDR, BLUP SuperPlots) (`references/grcbd-models.md`) |
| **`r-workflow-package`** | `r-dev` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/r-workflow-package/SKILL.md) | [prompts/workflow.md](../prompts/workflow.md) | Refactors monolithic R scripts into `R/` package functions (`roxygen2`), S3 methods, entry scripts, and reproducible outputs (`references/templates.md`) |
| **`shiny-gallery`** | `r-dev` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/shiny-gallery/SKILL.md) | [prompts/gallery.md](../prompts/gallery.md), [prompts/debouncer.md](../prompts/debouncer.md) | Builds Quarto/Shinylive interactive Shiny galleries with optional Plotly legend debouncer and safe RevealJS iframes (`references/shinylive-deploy.md`, `references/debouncer.md`) |
| **`version-r-history`** | `r-dev` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/version-r-history/SKILL.md) | [prompts/github.md](../prompts/github.md) | Reconstructs clean Git commit history from legacy `*_v1.R`, `*_v2.R` files without overwriting the versioned originals (`references/git-timestamp-pattern.md`) |
| **`volcano-plot`** | `r-dev` | [`SKILL.md`](https://github.com/byandell/DocumentSkills/blob/main/skills/volcano-plot/SKILL.md) | [datasci/volcano.md](../../datasci/volcano.md), [R/visualize/volcano.md](../../R/visualize/volcano.md) | Builds interactive R volcano plots (`plotly` + optional `limma`) from CSV/TSV/XLSX with BH FDR $q$ vs. raw $p$ toggle and optional `bslib` Shiny module/app (`references/blueprints.md`) |

### Selective Presets (`presets/*.json`)

Domain presets in [`DocumentSkills/presets/`](https://github.com/byandell/DocumentSkills/tree/main/presets) map directly to the domain sections in [Triage Prompts to Skills](../prompts/triage.md) so collaborators can attach only the subset they need:

| Preset File | Triage Section / Role | Included Skills |
| :--- | :--- | :--- |
| [`core.json`](https://github.com/byandell/DocumentSkills/blob/main/presets/core.json) | Cross-domain essentials | `agents-craft`, `check-links`, `refactor-docs` |
| [`docs.json`](https://github.com/byandell/DocumentSkills/blob/main/presets/docs.json) | Documentation & Publishing | `check-links`, `quarto-slides`, `refactor-docs`, `render-rmd-pages`, `video-outline` |
| [`repo.json`](https://github.com/byandell/DocumentSkills/blob/main/presets/repo.json) | AI & Repository Architecture | `agents-craft`, `devel-guide`, `move-github-repo`, `repo-design-audit` |
| [`r-dev.json`](https://github.com/byandell/DocumentSkills/blob/main/presets/r-dev.json) | R, Shiny & Data Science | `nested-design`, `r-workflow-package`, `shiny-gallery`, `version-r-history`, `volcano-plot` |

All 7 Wave 2 candidates have now graduated into `DocumentSkills`; future candidates incubate in [Triage Prompts to Skills](../prompts/triage.md) and follow the promotion checklist in [Skills Autonomy & Portability Workflow](autonomy.md#how-to-prepare--promote-a-skill-candidate-to-documentskills).

---

## Repo Placement: Inside `DocumentTools` vs. Separate Repo

**Recommendation: Start inside `DocumentTools`** (with a clean path to split into a lightweight plugin repo later).

| Criterion | Inside `DocumentTools` (`.agents/skills/`) | Separate Repo (e.g., `DocumentTools-skills`) |
| :--- | :--- | :--- |
| **Doc-Skill Sync** | **Strong** — each `SKILL.md` evolves in the same commit as its `AI/prompts/*.md` guide | Risk of drift between prose docs and skills |
| **Maintenance Overhead** | Low — single repo, already indexed by GitHub `type=ai_resources` | Extra repo, CI, and release maintenance |
| **Jekyll / Site Impact** | Clean — Jekyll ignores dot-folders (`.agents/`) by default | Clean |
| **Sharing with Others** | Easy for you locally; collaborators clone the whole docs repo | Lightweight clone; ideal for distributing as an installable plugin |

**Completed evolution**:

1. **Phase 1 (Completed)**: Authored the first 7 skills inside `DocumentTools/.agents/skills/<skill-name>/SKILL.md` alongside their companion `AI/prompts/*.md` guides.
2. **Phases 2–3 (Completed)**: Spun off the self-contained skills and canonical helper assets into [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills) (`< 1 MB`), wired `DocumentSuite.code-workspace`, switched global `~/.agents/skills.json` to `DocumentSkills/skills`, and removed the duplicated folders from `DocumentTools/.agents/skills/`. See [Plan DocumentSuite Metarepo](documentskills.md) for the full roadmap.

---

## How to Attach and Employ These Skills in Antigravity IDE

Antigravity discovers skills automatically via **progressive disclosure** (only `name` and `description` are loaded upfront; the full `SKILL.md` loads only when triggered). First clone [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills) locally (see [Relation of Skills on Your Computer and GitHub](ecosystem.md#relation-of-skills-on-your-computer-and-github)), then attach it using one of the options below.

### Choosing Between `skills.json` and Plugin Install

`DocumentSkills` supports both models—pick **one** on your machine (not both, to avoid duplicate registrations):

| Dimension | `skills.json` Attachment (Recommended Default) | Plugin Registration / Install |
| :--- | :--- | :--- |
| **Live edits (`git pull`)** | Instant — reads directly from your local clone | Instant via `plugins.json`/symlink; requires re-install if copied |
| **UI toggle** | No UI toggle (edit JSON) | One-click **Enable / Disable** in **Settings → Plugins** |
| **Selective subsets** | Supports `include_only`, `exclude`, and [`presets/*.json`](https://github.com/byandell/DocumentSkills/tree/main/presets) | All-or-nothing toggle for the full bundle |
| **Best for** | Transparent daily use across all repos & skill authors | Teams wanting a single UI toggle or Claude Code plugin install |

### A. Global Machine-Wide Attachment via `skills.json` (Recommended for Daily Use)

Add the following entry to `~/.agents/skills.json` (`%USERPROFILE%\.agents\skills.json` on Windows) *(if the file already exists, add the `{ "path": ... }` object to its existing `"entries"` array instead of overwriting it)*:

```json
{
  "entries": [
    {
      "path": "/Users/<user-name>/Documents/GitHub/DocumentSkills/skills"
    }
  ]
}
```

**Note:** Use the full absolute path with your personal `<user-name>` instead of `~/` (e.g., `"C:/Users/<user-name>/Documents/GitHub/DocumentSkills/skills"` on Windows).
The home `~/` requires extra steps to get expanded and will interfere in the discovery of skills.

Because Antigravity IDE's global discovery root is `~/.gemini/config/` (`%USERPROFILE%\.gemini\config\` on Windows — just like your `AGENTS.md` symlink in [Agents and Workspace Rules](../context/agents.md#user-level-rules-agentsagentsmd)), symlink `skills.json` into it so Antigravity loads it across all repositories:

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

Every repository you open in Antigravity IDE (R packages, Python projects, Quarto sites, including `DocumentTools`) then has transparent access to `DocumentSkills`—no copying or symlinking of individual skills. You can optionally add `"include_only"` or `"exclude"` arrays (or inherit from [`presets/`](https://github.com/byandell/DocumentSkills/tree/main/presets)) to filter which skills are active globally, and verify discovery in another repo by asking *"Which custom skills do you have available?"*.

### B. Per-Project Opt-In (Selective Attachment)

In any specific repository, add `.agents/skills.json` pointing to your local `DocumentSkills` clone with `"include_only"`:

```json
{
  "entries": [
    {
      "path": "/Users/<user-name>/Documents/GitHub/DocumentSkills/skills",
      "include_only": ["r-workflow-package", "agents-craft"]
    }
  ]
}
```

### C. Packaged as a Multi-Agent Plugin (Team Sharing and Toggle Control)

`DocumentSkills` includes `.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, and `.cursor-plugin/plugin.json` alongside `skills/`. Registering it via `plugins.json` (or installing under `~/.gemini/config/plugins/`) provides a single on/off switch in Antigravity **Settings → Plugins** and lets collaborators install the full bundle in one step.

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

---

## Organize and Scale a Growing Skill Collection

### Why `.agents/skills/` Stays Flat (One-Level Discovery)

Antigravity scans `.agents/skills/`—and each directory listed in `skills.json` `"entries"`—**only one level deep** (`<dir>/<skill-name>/SKILL.md`). Nesting skills in subfolders such as `.agents/skills/tier1/<skill-name>/SKILL.md` breaks automatic discovery.

### Ways to Organize Skills for Selective Installation

1. **Flat `.agents/skills/` + preset `skills.json` manifests (most compatible)**: Keep all skills flat in `.agents/skills/<skill-name>/SKILL.md` so zero-config discovery works everywhere, and ship small preset manifests (e.g., `.agents/skills-tier1.json`) that filter with `"include_only"`. Users can then reference a preset via `"inherits"` in their own `~/.agents/skills.json` (`%USERPROFILE%\.agents\skills.json` on Windows) or pass `"include_only"` / `"exclude"` directly.
2. **Sibling tier folders + workspace `.agents/skills.json`**: Store skills in separate sibling directories (e.g., `.agents/skills-tier1/` and `.agents/skills-tier2/`), register both in `DocumentTools/.agents/skills.json` for local use, and let external users point their `skills.json` at just one folder. *(Trade-off: tools that only scan `.agents/skills/*/SKILL.md` without reading `skills.json` will not auto-discover sibling folders.)*
3. **Domain-based Antigravity Plugins (best for sharing and UI toggles)**: Group cohesive skills by role or domain into separate plugins (`plugins/<bundle>/plugin.json` + `skills/`), such as `document-tools-docs`, `document-tools-r`, and `document-tools-ai`. Each bundle gets its own on/off switch in **Settings → Plugins** instead of an all-or-nothing toggle.
4. **Domain naming prefixes and repo-level scoping**: Keep `.agents/skills/` flat with consistent prefixes (e.g., `docs-*`, `r-*`), and keep project-specific workflows in their own repo's `.agents/skills/` rather than attaching them globally.

### Penalty of Adding More Skills

Because Antigravity uses **progressive disclosure**, only each skill's `name`, path, and `description` (~20–50 tokens) are loaded at startup; the full `SKILL.md` and any `references/` or `scripts/` are read only when activated.

- **Up to ~15–20 skills**: Practically negligible overhead (~300–1,000 tokens total) as long as descriptions are crisp and distinct.
- **Beyond ~20–40+ active skills**: Three trade-offs emerge:
  1. **Routing ambiguity (main practical risk)**: Overlapping `description` fields across similar skills can cause the agent to pick the wrong skill, miss the right one, or read a skill unnecessarily.
  2. **Baseline context tax**: Dozens of unused skill descriptions accumulate a few thousand tokens on every turn.
  3. **Maintenance drift**: More `SKILL.md` files require ongoing synchronization with their companion `AI/prompts/*.md` guides.

Splitting into domain-based plugins or `skills.json` presets mainly pays off once a collection grows past ~20–30 skills or when collaborators only want a specific subset (e.g., R workflows without documentation tooling).
