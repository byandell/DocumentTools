---
title: "Plan DocumentSuite Metarepo"
parent: "Launch Skills"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 2
---

# Plan DocumentSuite Metarepo

This plan documents turning `DocumentTools` and its lightweight sister repository, **`DocumentSkills`**, into a coordinated [metarepo](../../github/design/metarepo.md) (`DocumentSuite`). For how prompts in [`AI/prompts/`](../prompts/README.md) incubate and qualify as skill candidates, see [Stage Prompt-to-Skills Lifecycle](lifecycle.md); for zero-prompt portability and candidate promotion rules, see [Skills Autonomy & Portability Workflow](autonomy.md).

- [Original Prompt](#original-prompt)
- [1. Metarepo Architecture: `DocumentTools` + `DocumentSkills`](#1-metarepo-architecture-documenttools--documentskills)
  - [Role Split & Bidirectional Loop](#role-split--bidirectional-loop)
  - [Coordinating Locally as a Lightweight Metarepo](#coordinating-locally-as-a-lightweight-metarepo)
  - [Handling `DocumentTools/.agents/skills/` After Spin-Off](#handling-documenttoolsagentsskills-after-spin-off)
- [2. Designing `DocumentSkills` for Lightweight Adoption](#2-designing-documentskills-for-lightweight-adoption)
  - [Proposed Repository Layout](#proposed-repository-layout)
  - [Self-Contained Skills Rule (Canonical Assets in `DocumentSkills`)](#self-contained-skills-rule-canonical-assets-in-documentskills)
  - [How Others Clone, Attach, or Link to `DocumentSkills`](#how-others-clone-attach-or-link-to-documentskills)
  - [Choosing an Attachment Method: `skills.json` vs. Plugin](#choosing-an-attachment-method-skillsjson-vs-plugin)
  - [Limited Documentation Policy](#limited-documentation-policy)
- [3. Phased Implementation Plan](#3-phased-implementation-plan)
- [4. Confirmed Design Decisions](#4-confirmed-design-decisions)
- [Related Pages](#related-pages)

---

## Original Prompt

> DocumentSkills: explore turning DocumentTools into a metarepo with sister repo DocumentSkills as a standalone lightweight skills-only repo with limited documentation. Idea is that others could clone DocumentSkills to get local copy of skills and/or link to it. Other important aspect is thinking how prompts in DocumentTools can be better organized to reveal useful skills to spin off to DocumentSkills. Develop a plan and put this prompt and the plan in `AI/skills/___.md` (need a good name).

---

## 1. Metarepo Architecture: `DocumentTools` + `DocumentSkills`

`DocumentTools` has grown into a rich documentation site (Jekyll pages, rendered Quarto RevealJS HTML slides, images, `site_libs/`, and `search.json`). That makes it great for reading and teaching, but heavier than necessary for collaborators who only want a clean local copy of reusable `SKILL.md` runbooks.

Splitting the executable skills into a lightweight sister repository (`DocumentSkills`) implements the **Phase 2** evolution outlined in [DocumentTools Companion Skills](companion.md#repo-placement-inside-documenttools-vs-separate-repo) while following the [lightweight local metarepo](../../github/design/metarepo.md#lightweight-local-metarepo-prompts--agents) pattern already documented in this repository.

### Role Split & Bidirectional Loop

| Repository | Archetype | Primary Purpose | Size & Audience |
| :--- | :--- | :--- | :--- |
| **`DocumentTools`** | Documentation & Prompt Incubator | Narrative guides, conceptual background, Quarto slides, case studies, and exploratory prompts (`AI/prompts/`) | Full website (`byandell.github.io/DocumentTools`) for learners and maintainers |
| **`DocumentSkills`** | Lightweight Skills-Only Sister Repo | Self-contained `SKILL.md` runbooks, bundled helper scripts/templates, `plugin.json` manifests, and `skills.json` presets | Tiny, fast clone (`< 1 MB`) for AI agents, collaborators, and cross-repo attachment |

```mermaid
%%{init: {'theme': 'default'}}%%
flowchart LR
  subgraph TOOLS["DocumentTools (Narrative Hub & Incubator)"]
    PROMPTS["prompts/ & topic guides<br/>(case studies, patterns, blueprints)"]
    SITE["Published Docs<br/>byandell.github.io/DocumentTools"]
  end

  subgraph SKILLS["DocumentSkills (Lightweight Sister Repo)"]
    RUNBOOKS["skills/<name>/SKILL.md<br/>(+ bundled scripts/ & assets/)"]
    MANIFEST["plugin.json & presets/*.json"]
  end

  subgraph USERS["Local Repos & Collaborators"]
    ATTACH["~/.agents/skills.json<br/>or Plugin / Project opt-in"]
  end

  PROMPTS -->|"graduate repeatable<br/>verifiable workflows"| RUNBOOKS
  RUNBOOKS -.->|"Companion guide links"| SITE
  MANIFEST --> ATTACH
  RUNBOOKS --> ATTACH
  ATTACH -.->|"refinements & new patterns"| PROMPTS
```

### Coordinating Locally as a Lightweight Metarepo

Keep `DocumentTools` and `DocumentSkills` as independent sibling Git repositories under the same parent folder—preserving separate histories, clean diffs, and zero submodule friction:

```text
~/Documents/GitHub/                 # %USERPROFILE%\Documents\GitHub\ on Windows
├── DocumentTools/                  # Narrative docs, slides, prompt incubator
│   └── DocumentSuite.code-workspace # Portable multi-root IDE workspace
└── DocumentSkills/                 # Standalone lightweight skills repo
```

To edit both repositories side-by-side in Antigravity IDE or VS Code (see [Add Multi-Folder Workspaces to a Metarepo](../../github/design/workspace.md)), open `DocumentTools/DocumentSuite.code-workspace` via **File → Open Workspace from File...**:

```json
{
  "folders": [
    { "path": "." },
    { "path": "../DocumentSkills" }
  ],
  "settings": {}
}
```

> **Known Antigravity IDE Limitation (Multi-Root Workspaces):** While the Antigravity IDE editor window recognizes the multi-root `.code-workspace` structure, the Antigravity Agent window currently only registers the primary folder (`DocumentTools`) as an active workspace root rather than all folders listed in `DocumentSuite.code-workspace`. See the Google AI Developers Forum reports: [Multi-root workspace is not recognized by agent](https://discuss.ai.google.dev/t/multi-root-workspace-is-not-recognized-by-agent-in-antigravity-visual-studio-code-extension/186701) and [Spurious multi-root workspace `.code-workspace` mismatch warning](https://discuss.ai.google.dev/t/bug-report-spurious-multi-root-workspace-code-workspace-mismatch-warning-folders-0-git-root-catch-22/191479). Because skills are attached globally via `~/.agents/skills.json` (`%USERPROFILE%\.agents\skills.json` on Windows), agent skill discovery still works across repos; when an agent needs to inspect or edit files in `DocumentSkills` directly, either open `DocumentSkills` in its own window or reference its path explicitly.

### Handling `DocumentTools/.agents/skills/` After Spin-Off

Once `DocumentSkills` is live, `DocumentSkills/skills/` becomes the **single source of truth** (zero duplication):

- **Adopted Approach — Single Source of Truth in `DocumentSkills`**: Move all portable skills to `DocumentSkills/skills/`, remove the duplicated copies from `DocumentTools/.agents/skills/`, and attach `DocumentSkills/skills` via `~/.agents/skills.json` (or plugin install).
- **Alternatives Considered & Rejected**:
  - *Git Submodule at `DocumentTools/.agents/skills/`*: Adds checkout/update friction (`git submodule update --init`) that contradicts the lightweight metarepo approach in [Design a Metarepo](../../github/design/metarepo.md#forms-and-trade-offs).
  - *Permanent Mirror*: Risks drift between copies and doubles maintenance.

---

## 2. Designing `DocumentSkills` for Lightweight Adoption

### Proposed Repository Layout

Keep the repository minimal, flat at the skill-discovery layer (required for one-level auto-discovery; see [Why `.agents/skills/` Stays Flat](companion.md#why-agentsskills-stays-flat-one-level-discovery)), and compatible with both Antigravity and Claude Code:

```text
DocumentSkills/
├── README.md                       # Concise catalog table, quick-start install, links to DocumentTools
├── LICENSE                         # Matching open-source license (GPL-3.0)
├── AGENTS.md                       # Short rules for authoring & validating skills
├── .antigravity-plugin/
│   └── plugin.json                 # Antigravity plugin manifest (one-toggle install)
├── .claude-plugin/
│   └── plugin.json                 # Claude Code plugin manifest
├── .cursor-plugin/
│   └── plugin.json                 # Cursor plugin manifest (where supported)
├── presets/                        # Selective skills.json manifests
│   ├── core.json                   # Everyday cross-repo skills (agents-craft, check-links, refactor-docs)
│   ├── docs.json                   # Documentation & Publishing bundle
│   ├── repo.json                   # AI & Repository Architecture bundle
│   └── r-dev.json                  # R, Shiny & Data Science bundle
├── scripts/
│   └── validate_skills.py          # Automated autonomy, portability, bloat-budget, & manifest validator
└── skills/                         # Flat one-level directory (AgentSkills.io standard: Antigravity, Claude, Codex, Copilot, Gemini CLI, Cursor)
    ├── agents-craft/
    │   ├── SKILL.md
    │   └── references/             # Distilled CRAFT templates (templates.md)
    ├── check-links/
    │   ├── SKILL.md
    │   └── scripts/                # Canonical check_links.py, check_inbound_links.py, add_glyphs.py
    ├── quarto-slides/
    │   ├── SKILL.md
    │   ├── assets/                 # Canonical custom.scss template
    │   └── references/             # RevealJS & .pptx skeleton (deck-template.qmd)
    ├── refactor-docs/
    │   ├── SKILL.md
    │   └── references/             # Just-the-Docs config & frontmatter (just-the-docs.md)
    ├── r-workflow-package/
    │   ├── SKILL.md
    │   └── references/             # R package & S3 templates (templates.md)
    ├── version-r-history/
    │   ├── SKILL.md
    │   └── references/             # Timestamp extraction & Git syntax (git-timestamp-pattern.md)
    └── volcano-plot/
        ├── SKILL.md
        └── references/             # Plotly + limma + bslib blueprints (blueprints.md)
```

### Self-Contained Skills Rule (Canonical Assets in `DocumentSkills`)

Auditing the 7 existing skills in `DocumentTools/.agents/skills/` reveals a critical requirement for standalone cloning:

- **`agents-craft`** bundles distilled archetype templates in `skills/agents-craft/references/templates.md` (0 baseline tokens) so the agent never asks permission to inspect `DocumentTools` when run in another repo.
- **`check-links`** bundles `scripts/check_links.py`, `scripts/check_inbound_links.py`, and `scripts/add_glyphs.py` inside `skills/check-links/scripts/`.
- **`quarto-slides`** bundles `assets/custom.scss` inside `skills/quarto-slides/assets/`.
- Candidate **`render-rmd-pages`** relies on `scripts/render_rmd.R`.

In `DocumentSkills`, every skill is **self-contained and canonical**: helper scripts (`skills/<name>/scripts/`), styling templates (`skills/<name>/assets/`), and distilled templates/schemas (`skills/<name>/references/`) live **canonically in `DocumentSkills`**, and every `SKILL.md` includes an `## Execution Scope` guardrail plus a bottom `## Further Reading (Human Reference — Do Not Fetch)` footer so running a skill in any external repo never triggers sibling-repo permission prompts or unnecessary `git log` scans.

### How Others Clone, Attach, or Link to `DocumentSkills`

1. **Clone + Global `skills.json` Attachment (Recommended for individuals)**
   Clone once and update anytime with `git pull`:

   ```bash
   # macOS / Linux
   git clone https://github.com/byandell/DocumentSkills.git ~/Documents/GitHub/DocumentSkills
   ```

   ```powershell
   # Windows (PowerShell)
   git clone https://github.com/byandell/DocumentSkills.git "$env:USERPROFILE\Documents\GitHub\DocumentSkills"
   ```

   Then point `~/.agents/skills.json` (`%USERPROFILE%\.agents\skills.json` on Windows, symlinked to `~/.gemini/config/skills.json` as shown in [companion.md](companion.md#b-global-machine-wide-attachment-recommended-for-daily-use)) at the full absolute path to `DocumentSkills/skills`:

   ```json
   {
     "entries": [
       {
         "path": "/Users/<user-name>/Documents/GitHub/DocumentSkills/skills"
       }
     ]
   }
   ```

   *(On Windows, use `"C:/Users/<user-name>/Documents/GitHub/DocumentSkills/skills"`.)*

2. **Selective Adoption via `include_only` or `presets/*.json`**
   Collaborators who only want R skills or documentation skills can add `"include_only": ["r-workflow-package", "volcano-plot"]` (or inherit a preset from `presets/r-dev.json`) in their global or project-level `.agents/skills.json`.

3. **Plugin & Multi-Agent Compatibility (Antigravity, Claude Code, Codex, Cursor, Copilot, Gemini CLI)**
   Shipping `.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, and standard [AgentSkills.io](https://agentskills.io/home) `skills/<name>/SKILL.md` directories (plus `.cursor-plugin/plugin.json` where supported) lets teams enable or disable `DocumentSkills` with a single toggle in Antigravity (**Settings → Plugins**) or Claude Code, while remaining directly discoverable by Codex, Gemini CLI, Cursor, and GitHub Copilot.

4. **Direct Web Link or Single-Skill Copy**
   Because each skill folder is self-contained and clean, collaborators can link directly to `https://github.com/byandell/DocumentSkills/tree/main/skills/<skill-name>` in their own `README.md`/`AGENTS.md`, or copy a single `skills/<skill-name>/` directory into their project's `.agents/skills/` if they prefer zero external setup.

### Choosing an Attachment Method: `skills.json` vs. Plugin

Because `DocumentSkills` ships both `skills/<name>/SKILL.md` (with `presets/*.json`) **and** plugin manifests (`.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`), users can choose either mode—just avoid enabling both simultaneously on the same machine to prevent duplicate registrations:

| Dimension | `skills.json` Attachment (Recommended Default) | Plugin Registration / Install |
| :--- | :--- | :--- |
| **Setup** | Point `~/.agents/skills.json` (symlinked to `~/.gemini/config/skills.json`) at `.../DocumentSkills/skills` | Register via `~/.gemini/config/plugins.json` or install under `~/.gemini/config/plugins/` |
| **Live Edits (`git pull`)** | Instant — reads directly from the local Git clone | Instant via `plugins.json`/symlink; requires re-install if copied |
| **UI Toggle** | No UI toggle (edit JSON) | One-click **Enable / Disable** switch in **Settings → Plugins** |
| **Selective Subsets** | Supports `include_only`, `exclude`, and `presets/*.json` (`core`, `docs`, `repo`, `r-dev`) | All-or-nothing toggle for the full bundle |
| **Best For** | Skill authors (zero cache friction, transparent across all repos) & selective preset users | Teams wanting a single UI toggle or future bundled rules/hooks/MCP servers |

### Limited Documentation Policy

To keep `DocumentSkills` fast and easy to maintain:

- **No Jekyll site, no Quarto slides, no screenshots or rendered HTML** inside `DocumentSkills`.
- **`README.md`** stays concise (~80–120 lines): a one-paragraph overview, a quick-start clone/attach snippet (macOS/Linux + Windows), and a summary table of skills with links to each `SKILL.md` and its companion narrative guide on `https://byandell.github.io/DocumentTools/...`.
- **Each `SKILL.md`** includes a single `Companion guide:` line pointing to the published `DocumentTools` URL so deeper rationale, examples, and teaching slides live in one place.

---

## 3. Phased Implementation Plan

*(For the prompt-reorganization lifecycle, Rule of 4 graduation criteria, and the Wave 1/Wave 2 candidate inventory, see [Stage Prompt-to-Skills Lifecycle](lifecycle.md).)*

1. **Phase 1 — Reorganize & Tag `AI/prompts/` in `DocumentTools`** *(Completed)*
   - Updated [`AI/prompts/README.md`](../prompts/README.md) with the Domain + Skill Readiness triage matrix (including topic-embedded workflows from `github/design/`, `github/move/`, and `datasci/`).
   - Added the lightweight `Skill Status` callout block to all 12 prompt guides in `AI/prompts/`.
   - Verified canonical helper script/asset dependencies (`scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py`, `quarto/custom.scss`, `scripts/render_rmd.R`).

2. **Phase 2 — Bootstrap the `DocumentSkills` Sister Repository** *(Completed)*
   - **Metarepo setup**: Created `byandell/DocumentSkills` on GitHub, cloned beside `DocumentTools`, added portable `DocumentSuite.code-workspace` (`"."` and `"../DocumentSkills"`), and excluded `*.code-workspace` in `_config.yml`.
   - **Root scaffolding**: Copy `LICENSE` (GNU GPL-3.0) from `DocumentTools`, add minimal `.gitignore`, write concise CRAFT `AGENTS.md` (authoring & validation rules), and write `README.md` (~80–110 lines: quick-start clone/attach for macOS/Linux & Windows + 7-skill catalog table).
   - **Multi-agent manifests & presets**: Add `.antigravity-plugin/plugin.json` (strictly supported schema fields), `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, and `presets/` (`core.json`, `docs.json`, `r-dev.json`).
   - **Wave 1 skills & canonical assets**: Populate all 7 Wave 1 skills into `DocumentSkills/skills/<name>/SKILL.md`, bundle canonical helper scripts (`skills/check-links/scripts/{check_links.py,check_inbound_links.py,add_glyphs.py}`) and theme (`skills/quarto-slides/assets/custom.scss`), and update each `SKILL.md` to resolve scripts/assets locally and link `Companion guide:` to `https://byandell.github.io/DocumentTools/...`.
   - **Phase 2 verification**: Validate JSON syntax for all manifests/presets, run `py_compile` on bundled Python scripts, confirm valid YAML frontmatter and single `# H1` on every `SKILL.md`, and verify total repo footprint is `< 1 MB` (leaving `DocumentTools/.agents/skills/` intact until Phase 3 cutover).

3. **Phase 3 — Wire Local Attachments, Cut Over & Harden Autonomy** *(Completed)*
   - Updated `~/.agents/skills.json` (symlinked from `~/.gemini/config/skills.json`) to point to `DocumentSkills/skills`.
   - Removed duplicate skill folders from `DocumentTools/.agents/skills/` so `DocumentSkills` is the single source of truth.
   - Updated [DocumentTools Companion Skills](companion.md) and `AI/prompts/*.md` status callouts to link to `byandell/DocumentSkills`.
   - Hardened all 7 Wave 1 skills for zero-prompt portability: generalized `check_inbound_links.py`, bundled distilled `references/` across skills, added `scripts/validate_skills.py`, and codified the rules in `DocumentSkills/AGENTS.md` (see [Skills Autonomy & Portability Workflow](autonomy.md)).

4. **Phase 4 — Verify Standalone Adoption & Graduate Wave 2** *(Completed)*
   - Graduated all 7 Wave 2 candidates (`render-rmd-pages`, `video-outline`, `devel-guide`, `move-github-repo`, `repo-design-audit`, `shiny-gallery`, `nested-design`) into `DocumentSkills` (14 total skills), added `presets/repo.json`, generalized `render_rmd.R`, extended `validate_skills.py` to `.R` scripts, and synced backlinks across `DocumentTools` (see [Wave 2 Graduation & Preset Mapping](autonomy.md#wave-2-graduation--preset-mapping)).
   - Verified all 14 skills, manifests, presets, and Python/R scripts cleanly via `python3 scripts/validate_skills.py`.

---

## 4. Confirmed Design Decisions

The following decisions are locked in for execution:

1. **Repo owner & name**: `byandell/DocumentSkills` (personal account matching `byandell/DocumentTools`).
2. **No duplication**: Once `DocumentSkills` is live and verified, remove duplicated skill folders from `DocumentTools/.agents/skills/` so `DocumentSkills` is the single source of truth.
3. **Canonical assets in `DocumentSkills`**: Move helper scripts and templates (`check_links.py`, `check_inbound_links.py`, `add_glyphs.py`, `custom.scss`, `render_rmd.R`) to live canonically inside `DocumentSkills/skills/<name>/` rather than maintaining snapshots across both repos.
4. **Unified plugin + presets + multi-agent support**: Ship one unified `DocumentSkills` package with `presets/*.json` (`core.json`, `docs.json`, `repo.json`, `r-dev.json`) for selective `skills.json` adoption, along with plugin manifests for Antigravity, Claude Code, and other popular agent ecosystems (following the open `SKILL.md` standard).
5. **Global attachment mode**: Use `~/.agents/skills.json` globally on the author's machine for transparent, zero-friction live editing across all repos, while keeping plugin manifests ready for collaborators who prefer a one-toggle UI install.

---

## Related Pages

- [Launch Skills](README.md) — Core Agent Skills concepts, progressive disclosure, and authoring tips.
- [DocumentTools Companion Skills](companion.md) — Active inventory of the 7 graduated skills and Antigravity attachment recipes.
- [Stage Prompt-to-Skills Lifecycle](lifecycle.md) — Four-stage prompt lifecycle, Rule of 4 graduation criteria, and Wave 1/Wave 2 candidate inventory.
- [Skills Autonomy & Portability Workflow](autonomy.md) — Zero-prompt portability guardrails, `validate_skills.py`, and candidate promotion guide.
- [Craft Prompts](../prompts/README.md) — Prompt catalog and incubation hub for future skills.
- [Design a Metarepo](../../github/design/metarepo.md) — Lightweight local metarepos and synthetic monorepo patterns.
- [Add Multi-Folder Workspaces to a Metarepo](../../github/design/workspace.md) — Using `.code-workspace` to coordinate sibling repositories.
