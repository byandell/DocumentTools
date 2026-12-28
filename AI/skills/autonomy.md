---
title: "Skills Autonomy & Portability Workflow"
parent: "Launch Skills"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 4
---

# Skills Autonomy & Portability Workflow

This guide documents how graduated skills in [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills) are kept self-contained, portable for external developers, and traceable back to [`https://byandell.github.io/DocumentTools`](https://byandell.github.io/DocumentTools) without triggering cross-repo permission prompts—and provides the step-by-step **How-To** workflow for promoting new skill candidates from `DocumentTools` into `DocumentSkills`.

- [Original Prompt](#original-prompt)
- [Design Principles](#design-principles)
- [Documented Changes to Wave 1 Graduated Skills](#documented-changes-to-wave-1-graduated-skills)
  - [Phase 1 — Generalize Scripts & Guardrails](#phase-1--generalize-scripts--guardrails)
  - [Phase 2 — Bundle Distilled `references/`](#phase-2--bundle-distilled-references)
  - [Phase 3 — Automated Autonomy Validator](#phase-3--automated-autonomy-validator)
  - [Phase 4 — Updated `DocumentSkills/AGENTS.md`](#phase-4--updated-documentskillsagentsmd)
- [Wave 2 Graduation & Preset Mapping](#wave-2-graduation--preset-mapping)
- [How-To: Prepare & Promote a Skill Candidate to `DocumentSkills`](#how-to-prepare--promote-a-skill-candidate-to-documentskills)
  - [Step 1 — Check Graduation Readiness (Rule of 4)](#step-1--check-graduation-readiness-rule-of-4)
  - [Step 2 — Author an Autonomous `SKILL.md`](#step-2--author-an-autonomous-skillmd)
  - [Step 3 — Bundle Canonical Assets](#step-3--bundle-canonical-assets)
  - [Step 4 — Register in `DocumentSkills`](#step-4--register-in-documentskills)
  - [Step 5 — Validate Locally](#step-5--validate-locally)
  - [Step 6 — Sync `DocumentTools` Backlinks](#step-6--sync-documenttools-backlinks)
  - [Reusable Promotion Prompt](#reusable-promotion-prompt)
- [Related Pages](#related-pages)

---

## Original Prompt

> Skills autonomy: Please advise how to make skills in this repo autonomous so that they do not rely on `../DocumentTools` or `https://byandell.github.io/DocumentTools` to function. Think of other developers using this repo on their own local instance. Important for tools to cite `https://byandell.github.io/DocumentTools` (not `../DocumentTools`) for human readers to trace back to source material. But when skills are invoked, they should be able to function as much as possible without asking permission to read `DocumentTools` or other repos. Develop and plan, which might include modifications to `./AGENTS.md`.

---

## Design Principles

1. **Strict Execution vs. Provenance Boundary**:
   - **Agent execution** reads only `<skill-dir>/{SKILL.md, references/, assets/, scripts/}` and files inside the active workspace.
   - **Human provenance** cites `https://byandell.github.io/DocumentTools/...` (never `../DocumentTools`) **only** in:
     - the bottom `## Further Reading (Human Reference — Do Not Fetch)` footer of `SKILL.md`,
     - `DocumentSkills/README.md`, and
     - plugin manifest `homepage` fields (`.antigravity-plugin/`, `.claude-plugin/`, `.cursor-plugin/`).
   - Never cite `DocumentTools` inside `## Steps`, `## Verification`, or bundled Python/R scripts.
2. **Zero Unprompted Cross-Repo Reads**:
   - Every `SKILL.md` resolves `<skill-dir>` as the directory containing that `SKILL.md` and forbids searching parent directories (`..`) or probing user home paths (`~/.agents/`) outside the workspace.
   - Cross-repo tools (such as `check_inbound_links.py`) require explicit `--scan-dir` and auto-detect `--base-url` from `_config.yml` (falling back to requiring `--base-url`) rather than defaulting to `..` or `DocumentTools`.
3. **Single-Skill Copy Independence**:
   - Every `skills/<name>/` folder must work if copied standalone into any project's `.agents/skills/` directory.
   - Optional references to sibling skills (e.g., `refactor-docs` mentioning `check-links`) degrade gracefully if the sibling skill is not installed.
4. **Progressive Disclosure (0 Baseline Token Bloat)**:
   - Keep `SKILL.md` concise (~35–55 lines, hard cap ≤ 60 lines; procedural checklist only).
   - Bundle distilled templates, schemas, and code skeletons in `skills/<name>/references/*` (≤ 150 lines each), loaded on demand so skills never need to fetch `DocumentTools` for boilerplate.

---

## Documented Changes to Wave 1 Graduated Skills

All 7 Wave 1 graduated skills in [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills) were hardened in four phases to satisfy the principles above.

### Phase 1 — Generalize Scripts & Guardrails

- Refactored `skills/check-links/scripts/check_inbound_links.py` to remove hardcoded `DocumentTools` defaults: `--scan-dir` is now required (no default `..`), and `--base-url` is auto-detected from `_config.yml` (`url` + `baseurl`) or required via CLI.
- Tightened `## Execution Scope` and steps across all 7 `SKILL.md` files (`agents-craft`, `check-links`, `quarto-slides`, `r-workflow-package`, `refactor-docs`, `version-r-history`, `volcano-plot`) to resolve `<skill-dir>` explicitly, remove author-specific repo layout assumptions, and degrade gracefully on single-skill installs.
- Aligned all prompt companion links in `DocumentSkills/README.md` and `SKILL.md` footers to `https://byandell.github.io/DocumentTools/...`.

### Phase 2 — Bundle Distilled `references/`

Added concise (≤ 150 line) local reference blueprints so every graduated skill is operationally complete without consulting `DocumentTools`:

| Graduated Skill | Canonical Bundled Assets in `DocumentSkills/skills/<name>/` | What Was Bundled |
| :--- | :--- | :--- |
| **`agents-craft`** | `references/templates.md` | Distilled CRAFT `AGENTS.md` archetype templates |
| **`check-links`** | `scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py` | Generalized link & inbound-reference audit scripts (no hardcoded `DocumentTools` defaults) |
| **`quarto-slides`** | `assets/custom.scss`, `references/deck-template.qmd` | RevealJS + Slide 2 TOC + `.compact-slide` skeleton and `.pptx` header alternative |
| **`refactor-docs`** | `references/just-the-docs.md` | `_config.yml` `defaults:`, 3-level frontmatter, and retired stub redirect template |
| **`r-workflow-package`** | `references/templates.md` | `R/<basename>.R` with S3 methods, `inst/scripts/analyze_<basename>.R`, and `inst/scripts/explore_<basename>.qmd` |
| **`version-r-history`** | `references/git-timestamp-pattern.md` | macOS/Linux/PowerShell timestamp extraction and `GIT_AUTHOR_DATE` / `GIT_COMMITTER_DATE` commit syntax |
| **`volcano-plot`** | `references/blueprints.md` | `prep_volcano_data()`, `make_volcano_plotly()` (`updatemenus` BH `q` ↔ raw `p` toggle), and `bslib` Shiny module skeleton |

### Phase 3 — Automated Autonomy Validator

Added `scripts/validate_skills.py` (Python stdlib-only) to `DocumentSkills` to verify on every change:

- Zero `../DocumentTools` or hardcoded `/Users/...` paths in `skills/` and `presets/`.
- Zero `byandell.github.io/DocumentTools` occurrences above `## Further Reading` in `SKILL.md`, and zero `"DocumentTools"` strings in `skills/*/scripts/*.py`.
- Valid YAML frontmatter (`name` matching folder name, non-empty `description`), single `# H1`, `## Execution Scope`, `<skill-dir>` resolution, and `## Further Reading` footer.
- Bloat budgets (`SKILL.md` ≤ 60 lines; `references/*` ≤ 150 lines) and existence of all referenced `references/`, `scripts/`, and `assets/` files.
- Valid JSON in plugin manifests and `presets/*.json` (with valid skill names), plus `py_compile` checks across all Python scripts.

### Phase 4 — Updated `DocumentSkills/AGENTS.md`

Codified zero-prompt portability, the provenance citation boundary, single-skill copy independence, bloat budgets, and `python3 scripts/validate_skills.py` as the local pre-handoff verification command in `DocumentSkills/AGENTS.md`.

---

## Wave 2 Graduation & Preset Mapping

All 7 Wave 2 candidates from [`AI/prompts/triage.md`](../prompts/triage.md) were graduated into `byandell/DocumentSkills` using the 6-step promotion checklist below, expanding the catalog to 14 autonomous skills mapped to 4 selective presets in `DocumentSkills/presets/`:

| Preset (`presets/*.json`) | Triage Section | Wave 2 Graduated Skills & Key Portability Hardening |
| :--- | :--- | :--- |
| **`docs.json`** | Documentation & Publishing | **`render-rmd-pages`** (generalized `scripts/render_rmd.R` with `--file`/`--dir`/`--manifest` flags, removing hardcoded `DocumentTools` manifest; `references/frontmatter-pattern.md`), **`video-outline`** (`scripts/normalize_vtt.py`, `assets/head_custom.html`, `references/outline-template.md`, CLI preflight & `.gitignore` copyright guardrails) |
| **`repo.json`** | AI & Repository Architecture | **`devel-guide`** (`references/archetypes.md`), **`move-github-repo`** (`references/move-checklist.md`), **`repo-design-audit`** (`references/archetypes-checklist.md`, defaults to active workspace rather than `..` scan) — with disjoint trigger descriptions alongside `agents-craft` |
| **`r-dev.json`** | R, Shiny & Data Science | **`shiny-gallery`** (`references/shinylive-deploy.md`, `references/debouncer.md`), **`nested-design`** (`references/grcbd-models.md`, renamed from `grcbd-nested` for readability) |
| **`core.json`** | Cross-domain essentials | `agents-craft`, `check-links`, `refactor-docs` |

As part of Wave 2 hardening, `DocumentSkills/scripts/validate_skills.py` was also extended to scan `.R` scripts (in addition to `.py`) for hardcoded `"DocumentTools"` references.

---

## How-To: Prepare & Promote a Skill Candidate to `DocumentSkills`

Follow these six steps whenever graduating a `Skill Candidate` from [`AI/prompts/triage.md`](../prompts/triage.md) (or a topic guide) into [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills).

### Step 1 — Check Graduation Readiness (Rule of 4)

Confirm the candidate prompt meets all four graduation criteria from [Stage Prompt-to-Skills Lifecycle](lifecycle.md#four-stage-prompt-to-skill-lifecycle):

1. **Cross-repo reuse**: Useful in at least 2 repositories (not a one-off case study or migration log).
2. **Clear trigger**: Unambiguous third-person `description` stating *what* the skill does and *when* to activate it.
3. **Deterministic steps**: Ordered procedural checklist rather than open-ended brainstorming.
4. **Concrete verification**: An empirical command or check confirming success (e.g., `quarto render`, `pytest`, `devtools::check()`, `python3 ...`).

### Step 2 — Author an Autonomous `SKILL.md`

Create `DocumentSkills/skills/<skill-name>/SKILL.md` (flat one-level directory, ≤ 60 lines, target 35–55 lines) using this structure:

```markdown
---
name: <skill-name>
description: >-
  <Concise third-person summary of what it does>. Use when the user asks to
  <clear trigger conditions>.
---

# <Skill Title>

## Execution Scope

- Resolve `<skill-dir>` as the directory containing this `SKILL.md`.
- Operate strictly on `<skill-dir>/{SKILL.md, references/, assets/, scripts/}` and files inside the active workspace.
- Do not scan parent directories (`..`), probe `~/.agents/`, or fetch external URLs during execution.

## Steps

1. <Inspect workspace metadata / inputs cleanly.>
2. <Read `<skill-dir>/references/<file>.md` or run `<skill-dir>/scripts/<script>` as needed.>
3. <Apply edits conservatively and handle optional sibling skills gracefully if absent.>

## Verification

- Run `<concrete local command>` and confirm exit code `0` before reporting completion.

## Further Reading (Human Reference — Do Not Fetch)

- Companion guide: <https://byandell.github.io/DocumentTools/...>
```

**Checklist for `SKILL.md`:**
- `name` matches the folder name exactly (`<skill-name>`).
- Single `# H1` heading; no `../DocumentTools` or `/Users/...` paths anywhere.
- `https://byandell.github.io/DocumentTools/...` appears **only** under `## Further Reading (Human Reference — Do Not Fetch)`.

### Step 3 — Bundle Canonical Assets

Make `skills/<skill-name>/` work even if copied standalone into an unrelated repo's `.agents/skills/`:

- **`references/`**: Distill reusable templates, schemas, or code skeletons from `DocumentTools` into `skills/<skill-name>/references/<name>.md` (≤ 150 lines per file; 0 baseline tokens until loaded).
- **`scripts/`**: Bundle canonical Python/R/shell helper scripts. Remove any hardcoded `DocumentTools` paths, default `..` scans, or author-specific directory assumptions; accept explicit CLI flags or auto-detect from the active workspace (e.g., `_config.yml`).
- **`assets/`**: Bundle required styling or config assets (e.g., `.scss`, templates).

### Step 4 — Register in `DocumentSkills`

1. Add a row to the **Skills Catalog** table in `DocumentSkills/README.md` (listing bundled assets and the published `https://byandell.github.io/DocumentTools/...` companion guide URL).
2. Add `<skill-name>` to the appropriate selective bundle(s) in `DocumentSkills/presets/` (`core.json`, `docs.json`, `repo.json`, `r-dev.json`).
3. Confirm total repository size stays lightweight (`< 1 MB`; no rendered HTML, `site_libs/`, or screenshots).

### Step 5 — Validate Locally

Run the automated autonomy validator in `DocumentSkills`:

```bash
# macOS / Linux
cd ~/Documents/GitHub/DocumentSkills
python3 scripts/validate_skills.py
```

```powershell
# Windows (PowerShell)
Set-Location "$env:USERPROFILE\Documents\GitHub\DocumentSkills"
python scripts/validate_skills.py
```

Then run a quick smoke test in an unrelated repository:
- Ask the agent *"Which custom skills do you have available?"* to confirm `<skill-name>` is discovered automatically via `~/.agents/skills.json` (or plugin install).
- Invoke `<skill-name>` on a small test target and verify it completes with **zero permission prompts** to read `DocumentTools` or parent directories.

### Step 6 — Sync `DocumentTools` Backlinks

Once validated in `DocumentSkills`, update the companion records in `DocumentTools`:

1. **Source prompt page** (e.g., `AI/prompts/<guide>.md`): Update the `Skill Status` callout from `Candidate` to `Graduated` with a link to `https://github.com/byandell/DocumentSkills/tree/main/skills/<skill-name>`.
2. **Triage matrix** ([`AI/prompts/triage.md`](../prompts/triage.md)): Change Status to **Graduated Skill**, link the skill name, and list its canonical bundled assets.
3. **Companion catalog** ([`AI/skills/companion.md`](companion.md)): Move the skill from Wave 2 candidates into the active graduated catalog with its bundled assets.

### Reusable Promotion Prompt

Use this prompt when asking an AI agent to graduate a candidate (open `DocumentSkills` directly, or reference both repo paths explicitly):

```text
Promote the skill candidate `<skill-name>` from `DocumentTools` (<source-guide-path>) into `DocumentSkills/skills/<skill-name>/`:
1. Follow `DocumentSkills/AGENTS.md` and the autonomy rules in `AI/skills/autonomy.md`:
   - Keep `SKILL.md` <= 60 lines (target 35-55) with `## Execution Scope` (`<skill-dir>` resolution, no `..` scans, no `DocumentTools` reads), `## Steps`, `## Verification`, and `## Further Reading (Human Reference — Do Not Fetch)` citing `https://byandell.github.io/DocumentTools/...`.
   - Bundle distilled templates/schemas in `references/` (<= 150 lines each) and generalize any `scripts/` or `assets/` so single-skill copy works in any repo.
2. Update `DocumentSkills/README.md` and the matching `DocumentSkills/presets/*.json`.
3. Run `python3 scripts/validate_skills.py` in `DocumentSkills` and confirm all checks pass.
4. Update the `Skill Status` callout and the two live tables in `DocumentTools` (`AI/prompts/triage.md` triage matrix and `AI/skills/companion.md` active catalog).
Do not run `git commit` or `git push`.
```

---

## Related Pages

- [Launch Skills](README.md) — Core Agent Skills concepts, progressive disclosure, and authoring guidelines.
- [DocumentTools Companion Skills](companion.md) — Active catalog of graduated skills, Wave 2 candidates, and Antigravity attachment recipes.
- [Plan DocumentSuite Metarepo](documentskills.md) — Sister-repository architecture, `DocumentSuite.code-workspace`, and phased roadmap.
- [Stage Prompt-to-Skills Lifecycle](lifecycle.md) — Four-stage prompt lifecycle, Rule of 4 graduation criteria, and `Skill Status` callout spec.
- [Triage Prompts to Skills](../prompts/triage.md) — Prompt-to-skill triage matrix and candidate incubator.
- [Agents and Workspace Rules (`AGENTS.md`)](../context/agents.md) — How repository rules complement portable Agent Skills.
