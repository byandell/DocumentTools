---
title: "Plan AI Folder Reorganization"
parent: "AI (Artificial Intelligence)"
nav_exclude: true
---

# Plan AI Folder Reorganization

This plan reorganizes `DocumentTools/AI/` from a mixed layout (3 subfolders + 7 loose root `.md` files) into **5 uniform, vendor-neutral Just-the-Docs 3-level folders** (`Site` → `AI (Artificial Intelligence)` → `Subfolder` → `Page`), while recasting Antigravity-specific guides into model- and IDE-neutral references and condensing legacy chat-recovery notes.

- [Design Decisions](#design-decisions)
- [Target Directory & Navigation Structure](#target-directory--navigation-structure)
- [Phase 1 — Create Folders, Move Files & Recast Content](#phase-1--create-folders-move-files--recast-content)
- [Phase 2 — Standardize Frontmatter, Redirects & Folder Indexes](#phase-2--standardize-frontmatter-redirects--folder-indexes)
- [Phase 3 — Update Cross-Links & Verify Build](#phase-3--update-cross-links--verify-build)
- [Phase 4 — Consolidate Research & NSF AI Platforms (`platforms.md` & MESA)](#phase-4--consolidate-research--nsf-ai-platforms-platformsmd--mesa)

---

## Design Decisions

1. **Five vendor-neutral top-level folders**: `AI/tools/`, `AI/models/`, `AI/prompts/`, `AI/context/`, and `AI/skills/`. Replacing `AI/gemini/` with `AI/models/` removes the only vendor-named folder at the top level, and naming the workspace/IDE folder `AI/tools/` (*AI Tools & IDEs*) avoids both the classical-RL meaning of "AI environment" and overlap with top-level `envsys/`.
2. **New `AI/tools/IDE.md` rather than expanding `AI/tools/README.md`**: Over half of the current `AI/env.md` (183 lines) is already about IDEs and cloud research environments. Moving the IDE material into a dedicated `AI/tools/IDE.md` (*VS Code–Family AI IDEs*):
   - Keeps `AI/tools/README.md` concise and high-level per `AGENTS.md` conventions (*What is an AI Environment?*, *Agentic AI* / `SOUL.md`, and subpage index).
   - Explains what VS Code–family IDEs share (`settings.json`, Command Palette, workspaces, extensions, MCP) before readers dive into `AI/tools/editor.md` and `AI/tools/box.md`.
   - Replaces broken/404 IDE links currently flagged in `link_check_report.md` with verified official URLs.
3. **Model-neutral recasts for `editor.md` and `box.md`**: Both move to `AI/tools/` and are framed for VS Code–family AI IDEs, keeping Antigravity as a worked example rather than the sole tool.
4. **Condense & fold `AI/gemini/recover.md` into `AI/models/gemini.md`**: Because Antigravity 1.0 → 2.0 `.pb` recovery is now legacy material (302 lines), condense it into a ~45-line `## Recover Antigravity Chats` section in `AI/models/gemini.md` (workspace-move immutability note + why 1.0→2.0 chats disappeared + `antigravity-history` CLI steps + link to `antigravity-chat-recovery`), preserving `redirect_from:` entries for old URLs and removing the hardcoded local `file:///Users/...` path.
5. **Placement of this plan (`AI/reorg.md`)**: Kept at `AI/reorg.md` with `nav_exclude: true` because it spans all five subfolders of `AI/` without cluttering the sidebar or `AI/prompts/triage.md`. After execution, it can remain as a hidden architectural record (optionally linked from `AI/prompts/refactor.md` as a worked example) or be removed.
6. **Three-way split for tools, research platforms, and team platforms (Option A)**: Keep `AI/tools/IDE.md` focused on personal coding IDEs and lightweight browser workspaces (GitHub Codespaces, Google Colab); add a dedicated `AI/tools/platforms.md` (*Research & NSF AI Platforms*) to unify NSF compute infrastructure (ACCESS, Jetstream2, HTCondor/PATh, NAIRR), CyVerse/AI Verde, **MESA**, and PegasusAI; and keep `AI/tools/team.md` focused on multi-agent team collaboration frameworks (agentic repositories, OpenClaw/Hermes/OASIS ScienceClaw, and commercial science platforms).

---

## Target Directory & Navigation Structure

```text
AI/
├── README.md              # AI (Artificial Intelligence) [parent: Document Tools, nav_order: 6]
├── reorg.md               # This plan [nav_exclude: true]
├── tools/                 # AI Tools & IDEs [nav_order: 1, permalink: /AI/tools/]
│   ├── README.md          #   What is an AI Environment?, Agentic AI, subpage index
│   ├── IDE.md             #   nav_order: 1 — VS Code–Family AI IDEs & personal cloud workspaces
│   ├── editor.md          #   nav_order: 2 — Modify Editor AI Behavior (recast model-neutral)
│   ├── box.md             #   nav_order: 3 — Connect Box Drive to AI Workspaces (recast)
│   ├── harness.md         #   nav_order: 4 — What is an AI Harness?
│   ├── platforms.md       #   nav_order: 5 — Research & NSF AI Platforms (ACCESS, CyVerse, MESA, PegasusAI) (NEW)
│   └── team.md            #   nav_order: 6 — Team Science Platforms
├── models/                # AI Models [nav_order: 2, permalink: /AI/models/]
│   ├── README.md          #   Large Language Models (LLMs), tokens/embeddings, MoE, open-source catalog
│   └── gemini.md          #   nav_order: 1 — Google Gemini & Antigravity (+ condensed chat recovery)
├── prompts/               # Craft Prompts [nav_order: 3, permalink: /AI/prompts/] (unchanged)
├── context/               # Engineer Context [nav_order: 4, permalink: /AI/context/]
│   ├── README.md          #   Context Engineering & In-Context Learning
│   └── agents.md          #   nav_order: 1 — Agents and Workspace Rules
└── skills/                # Create and Use AI Skills [nav_order: 5, permalink: /AI/skills/] (unchanged)
```

---

## Phase 1 — Create Folders, Move Files & Recast Content

### File Mapping

| Current Path | Target Path | Action |
| :--- | :--- | :--- |
| `AI/env.md` | `AI/tools/README.md` | Move; trim IDE sections into `AI/tools/IDE.md`; keep *What is an AI Environment?*, *Agentic AI* (`SOUL.md`), and subpage index. |
| *(new)* | `AI/tools/IDE.md` | Create from IDE & Cloud Research Environment sections of `AI/env.md`; add **VS Code–Family AI IDEs** overview & comparison table with verified links (below). |
| `AI/editor.md` | `AI/tools/editor.md` | Move & recast as VS Code–family model-neutral guide (`editor.inlineSuggest.enabled`, `~/.agents/AGENTS.md`, universal agent-review controls with Antigravity as worked example). |
| `AI/gemini/box.md` | `AI/tools/box.md` | Move & recast title to *"Connect Box Drive to AI Workspaces"*; generalize ~4 Antigravity references to VS Code–family IDEs; retain Google Cloud Gemini Enterprise Box link in References. |
| `AI/harness.md` | `AI/tools/harness.md` | Move; update relative links if any. |
| `AI/team.md` | `AI/tools/team.md` | Move; update link to `../models/README.md` (was `LLM.md`). |
| `AI/LLM.md` | `AI/models/README.md` | Move; update link to `../tools/team.md` (was `team.md`). |
| `AI/gemini/README.md` | `AI/models/gemini.md` | Move; fold condensed `## Recover Antigravity Chats` section from `AI/gemini/recover.md`; update link to `../tools/box.md`. |
| `AI/gemini/recover.md` | *(retired)* | Condense into `AI/models/gemini.md` and remove file (URLs preserved via `redirect_from:` on `AI/models/gemini.md`). |
| `AI/context.md` | `AI/context/README.md` | Move; update link to `../skills/README.md` and `agents.md`. |
| `AI/agents.md` | `AI/context/agents.md` | Move; update links to `../prompts/agents_craft_templates.md`, `../prompts/engineer.md`, `README.md`, and `../../datasci/mathjax.md`. |

### Verified Links for `AI/tools/IDE.md` (VS Code–Family & Companion AI IDEs)

- [Visual Studio Code (VS Code)](https://code.visualstudio.com/) — base open-source editor (`settings.json`, Command Palette, workspaces, extensions) with [GitHub Copilot](https://github.com/features/copilot)
- [Google Antigravity](https://antigravity.google/) — Google's agentic IDE/CLI/SDK built on Gemini (see [Google Gemini & Antigravity](models/gemini.md))
- [Posit Positron](https://positron.posit.co/) ([GitHub](https://github.com/posit-dev/positron)) — VS Code–based data science IDE for R and Python *(replaces 404 link)*
- [Cursor](https://cursor.com) — AI-first VS Code fork with inline edits, multi-file agent chat, and MCP support *(replaces expired-SSL link)*
- [Windsurf](https://windsurf.dev) — agentic VS Code–based IDE *(replaces 404 review link)*
- Terminal / multi-IDE companions: [Claude Code](https://github.com/anthropics/claude-code) ([claude.ai](https://claude.ai)) and [OpenAI Codex](https://openai.com/index/openai-codex/)
- Cloud VS Code & research environments: [GitHub Codespaces](https://github.com/features/codespaces), [Google Colab](https://colab.research.google.com/), [CyVerse Discovery Environment](https://de.cyverse.org/) (with Roo/Cline & [AI Verde](https://chat.cyverse.ai/))

---

## Phase 2 — Standardize Frontmatter, Redirects & Folder Indexes

- **Folder `README.md` frontmatter**:
  - `AI/tools/README.md`: `title: "AI Tools & IDEs"`, `parent: "AI (Artificial Intelligence)"`, `nav_order: 1`, `has_children: true`, `permalink: /AI/tools/`, `redirect_from: [/AI/env/, /AI/env.html]`
  - `AI/models/README.md`: `title: "AI Models"`, `parent: "AI (Artificial Intelligence)"`, `nav_order: 2`, `has_children: true`, `permalink: /AI/models/`, `redirect_from: [/AI/LLM.html, /AI/LLM/]`
  - `AI/prompts/README.md`: update `nav_order: 3` (was `4`)
  - `AI/context/README.md`: `title: "Engineer Context"`, `parent: "AI (Artificial Intelligence)"`, `nav_order: 4`, `has_children: true`, `permalink: /AI/context/`, `redirect_from: [/AI/context.html]`
  - `AI/skills/README.md`: update `nav_order: 5` (was `6`)
- **Level-3 child frontmatter**: Every child page sets exact `parent:` matching its folder `README.md` title, `grand_parent: "AI (Artificial Intelligence)"`, sequential `nav_order`, and `redirect_from:` covering legacy `/AI/<name>.html` and `/AI/<name>/` paths (including `/AI/gemini/`, `/AI/gemini.html`, `/AI/gemini_recover.html`, and `/AI/gemini/recover.html` on `AI/models/gemini.md`, and `/AI/gemini/box.html` and `/AI/gemini/box/` on `AI/tools/box.md`).
- **Update `AI/README.md`**: Refresh the *Additional Pages* index to reflect the 5 folders and `AI/tools/IDE.md`.

---

## Phase 3 — Update Cross-Links & Verify Build

### Inbound Cross-Links to Update Across `DocumentTools`

- `AGENTS.md` (reference to `AI/agents.md` → `AI/context/agents.md`)
- `DEVELOPER.md` (`AI/agents.md`, `AI/LLM.md`)
- `R/radian.md` (`../AI/env.md` → `../AI/tools/IDE.md`)
- `datasci/README.md` (`/AI/LLM.md#open-source-llms` → `../AI/models/README.md#open-source-llms`)
- `datasci/mathjax.md` (`../AI/agents.md` → `../AI/context/agents.md`)
- `github/design/README.md` & `github/design/metarepo.md` (`../../AI/agents.md`, `../../AI/harness.md`)
- `github/pages/gates.md` & `github/pages/navigate.md` (`../../AI/agents.md`, `../../AI/harness.md`)
- `AI/skills/companion.md` (`../agents.md` → `../context/agents.md`)
- `AI/prompts/check_links.md` (`../env.md` → `../tools/README.md`)
- `quarto/AI.qmd` (`../AI/harness/#...` → `../AI/tools/harness/#...`, `../AI/context/` remains valid)

### Verification Checklist

1. Confirm every modified/new `.md` file has a single `# H1` title, valid 3-level frontmatter, and no `nav_order` collisions.
2. Audit all internal relative Markdown links across the repository for zero broken paths.
3. Run `quarto render quarto/AI.qmd` (and `bundle exec jekyll build` if Ruby/Bundler is installed) to verify clean builds.
4. Remove empty `AI/gemini/` directory once all files are migrated.

---

## Phase 4 — Consolidate Research & NSF AI Platforms (`platforms.md` & MESA)

Following the initial `AI/` reorganization, national cyberinfrastructure and cloud research platforms remain split between `AI/tools/IDE.md` (CyVerse DE, AI Verde, and a single bullet for NSF ACCESS/Jetstream2/HTCondor/PATh) and `AI/tools/team.md` (PegasusAI + HTCondor/PATh), without coverage of **MESA**. This phase implements **Option A**: a dedicated `AI/tools/platforms.md` page that organizes national compute, research data fabrics, and agentic research platforms into one coherent stack.

### File-by-File Plan

| Path | `nav_order` | Action |
| :--- | :--- | :--- |
| `AI/tools/IDE.md` | `1` | Keep local VS Code–family IDEs & companion agents; narrow *Cloud-Based Research Environments* to lightweight personal/teaching workspaces (**GitHub Codespaces**, **Google Colab**) and link to `platforms.md` for CyVerse, MESA, and NSF compute. |
| `AI/tools/platforms.md` | `5` *(new)* | Create *Research & NSF AI Platforms* (`parent: "AI Tools & IDEs"`, `grand_parent: "AI (Artificial Intelligence)"`) organized by layer: (1) **Layer Stack Overview** table (Compute → Data & Workspaces → Agentic & Workflow Layer), (2) **NSF Compute & Allocation Infrastructure** (NSF ACCESS, Jetstream2, HTCondor/PATh, NAIRR — clarifying educational account/allocation requirements and resolving `⚠️` link warnings), (3) **Cloud Research Workspaces & Open LLM Gateways** (CyVerse Discovery Environment with VS Code + Roo/Cline, AI Verde open-source LLM tunneling & API), and (4) **Agentic Data & Workflow Platforms** (**MESA** and **PegasusAI** moved from `team.md`). |
| `AI/tools/team.md` | `6` *(was `5`)* | Focus strictly on multi-agent team collaboration (*Go Big vs. Go Small*, *Digital Twins* for ESIIL Working Groups): *Agentic Repositories* (CU-ESIIL), *Open-Source Multi-Agent Frameworks* (OpenClaw, Hermes, ESIIL OASIS ScienceClaw, ScienceClaw), and *Commercial Science Platforms* (DeepMind Co-Scientist, Anthropic Claude Science, OpenAI Prism). Move PegasusAI/HTCondor/PATh to `platforms.md` and add a cross-link to `platforms.md` for underlying infrastructure. |
| `AI/tools/README.md` | *(parent)* | Update the intro sentence and *Additional Pages* index to include `Research & NSF AI Platforms` (`platforms.md`) and mention MESA alongside CyVerse and Codespaces. |
| `AI/models/README.md` & `quarto/AI.qmd` | — | Check and update cross-references to AI Verde, CyVerse, MESA, and `AI/tools/platforms.md` as appropriate. |

### Key Content & Verified Links for `AI/tools/platforms.md`

- **MESA (*Multidisciplinary Environment for Scientific Advancement*)** — NSF IDSS Category II Award `#OAC-2632685` (UNM, RENCI/UNC, University of Arizona): open-source, agentic AI research platform unifying CyVerse Data Store / federated iRODS data mesh, DuckLake/Iceberg/Parquet time-travel lakehouse, MCP servers (`mesa-mcp`), self-hosted LLMs (AI Verde / vLLM), and national compute (ACCESS, Jetstream2, TACC, NAIRR).
  - [MESA Portal (`idss-mesa.github.io`)](https://idss-mesa.github.io/)
  - [MESA AI Workshop (01-27)](https://idss-mesa.github.io/AI-Workshop-01-27/)
  - [MESA on CyVerse (`mesa.cyverse.org`)](https://mesa.cyverse.org)
  - [MESA GitHub Organization (`idss-mesa`)](https://github.com/idss-mesa)
- **NSF Compute & Allocation Layer**:
  - [NSF ACCESS](https://access-ci.org), [Jetstream2](https://jetstream-2.iu.edu), [HTCondor](https://htcondor.org/), [PATh](https://path-cc.io/), and NAIRR (National Artificial Intelligence Research Resource) — verify live URLs and clear `⚠️` markers during implementation.
- **CyVerse & Workflow Platforms**:
  - [CyVerse Discovery Environment](https://de.cyverse.org/), [AI Verde](https://chat.cyverse.ai/) ([Manual](https://aiverde-docs.cyverse.ai/), [API](https://aiverde-docs.cyverse.ai/api/)), and [PegasusAI](https://pegasus-ai.org/) ([Specification.md](https://specification.md/)).

### Phase 4 Verification

1. Verify `AI/tools/` child `nav_order` runs `1`–`6` with zero collisions and valid 3-level frontmatter (`parent: "AI Tools & IDEs"`, `grand_parent: "AI (Artificial Intelligence)"`).
2. Confirm all links in `AI/tools/IDE.md`, `AI/tools/platforms.md`, `AI/tools/team.md`, and `AI/tools/README.md` resolve cleanly (no leftover `⚠️` markers on Jetstream2/ACCESS).
3. Run `quarto render quarto/AI.qmd` if slides are updated.
