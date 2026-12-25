---
title: "Stage Prompt-to-Skills Lifecycle"
parent: "Create and Use AI Skills"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 3
---

# Stage Prompt-to-Skills Lifecycle

This guide defines how prompts in [`DocumentTools`](../prompts/README.md) are organized, triaged, and graduated into standalone Agent Skills in [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills). For the sister-repository architecture, see [Plan DocumentSuite Metarepo](documentskills.md); for the step-by-step promotion checklist and automated validation rules, see [Skills Autonomy & Portability Workflow](autonomy.md#how-to-prepare--promote-a-skill-candidate-to-documentskills).

- [Why a Flat `AI/prompts/` Layout Hides Skill Candidates](#why-a-flat-prompts-layout-hides-skill-candidates)
- [Four-Stage Prompt-to-Skill Lifecycle](#four-stage-prompt-to-skill-lifecycle)
- [Domain + Readiness Triage Matrix in `AI/prompts/README.md`](#domain--readiness-triage-matrix-in-promptsreadmemd)
- [Lightweight Skill-Readiness Callout in Each Prompt Guide](#lightweight-skill-readiness-callout-in-each-prompt-guide)
- [Surfacing Skills Embedded Outside `AI/prompts/`](#surfacing-skills-embedded-outside-prompts)
- [Concrete Inventory: Wave 1 Graduated & Wave 2 Candidates](#concrete-inventory-wave-1-graduated--wave-2-candidates)
- [Related Pages](#related-pages)

---

## Why a Flat `AI/prompts/` Layout Hides Skill Candidates

[`AI/prompts/`](../prompts/README.md) holds 12 markdown files alongside inline micro-prompts in `AI/prompts/README.md`, while additional reusable workflows live outside `AI/prompts/` (e.g., `datasci/volcano.md`, `github/move/README.md`, and `github/design/README.md`).

A flat chronological list mixes **four distinct kinds of artifacts**:

1. **Repeatable procedural workflows** (multi-step, verifiable, cross-repo) — *prime skill candidates*.
2. **Diagnostic case studies** (deep debugging write-ups like [`AI/prompts/debouncer.md`](../prompts/debouncer.md)) — valuable as narrative guides or skill `references/`, not standalone skills on their own.
3. **One-off historical / migration logs** (like [`AI/prompts/migrate.md`](../prompts/migrate.md) or ResearchDrive folder inventories) — useful institutional memory, not reusable skills.
4. **Atomic micro-prompts** (one-line habits like *"create TOC for `README.md`"* or *"save prompts to `prompts.md`"*) — too small to justify a standalone skill.

Without explicit categorization, it is hard to tell at a glance which prompts have already graduated into skills, which are ready to spin off, and which should remain prose references.

---

## Four-Stage Prompt-to-Skill Lifecycle

Tag every prompt entry in `DocumentTools` with one of four lifecycle statuses:

| Status | Meaning | Home |
| :--- | :--- | :--- |
| **Micro-Prompt** | 1–3 line conversational habit; no multi-step verification | Inline section in [`AI/prompts/README.md`](../prompts/README.md) |
| **Case Study / Log** | Project-specific debugging story or historical migration record | Dedicated page in `AI/prompts/` (stays in `DocumentTools`) |
| **Skill Candidate** | Repeatable multi-step workflow with clear inputs, outputs, and local verification | Incubates in `DocumentTools` until tested across 2+ repos |
| **Graduated Skill** | Stable, self-contained `SKILL.md` spun off to `DocumentSkills` | `DocumentSkills/skills/<name>/SKILL.md` + link back to `DocumentTools` |

**Graduation Criterion (Rule of 4):** A prompt is ready to spin off to `DocumentSkills` when it has:

1. **Cross-repo reuse** (useful in at least 2 repositories),
2. **Clear trigger** (unambiguous *"Use when..."* description),
3. **Deterministic steps** (ordered checklist rather than open-ended brainstorming), and
4. **Concrete verification** (an empirical command or check confirming success).

Once a candidate satisfies the Rule of 4, follow [How-To: Prepare & Promote a Skill Candidate to `DocumentSkills`](autonomy.md#how-to-prepare--promote-a-skill-candidate-to-documentskills) to author an autonomous `SKILL.md`, bundle distilled `references/` or `scripts/`, run `validate_skills.py`, and sync backlinks.

---

## Domain + Readiness Triage Matrix in `AI/prompts/README.md`

Keep existing `AI/prompts/*.md` file paths stable (so no external links or bookmarks break, preserving 3-level Just-the-Docs navigation), and organize the index in [`AI/prompts/README.md`](../prompts/README.md#triage-from-prompts-to-skills) into a **Domain + Skill Readiness table**:

- **Documentation & Publishing**: `check_links.md`, `refactor.md`, `justthedocs.md`, `quarto.md`, `render_rmd.md`
- **AI & Repository Architecture**: `agents_craft_templates.md`, `devel_guide.md`, `github/design/README.md` (design audit), `github/move/README.md` (pre-transfer audit)
- **R, Shiny & Data Science**: `workflow.md`, `github.md` (versioned R history), `gallery.md`, `datasci/volcano.md`
- **Case Studies & Historical Logs**: `debouncer.md`, `migrate.md`, ResearchDrive notes

Each row shows **Prompt Guide**, **Status**, **Skill Name**, and **Canonical Assets (for `DocumentSkills`)**, making spin-off candidates immediately visible.

---

## Lightweight Skill-Readiness Callout in Each Prompt Guide

Add a compact, standardized header block at the top of reusable `AI/prompts/*.md` pages (right under the H1 intro):

```markdown
> **Skill Status:** `Candidate` (or `Graduated` → [`DocumentSkills/skills/<name>`](https://github.com/byandell/DocumentSkills/tree/main/skills/<name>))  
> **Trigger:** When the user asks to ...  
> **Verification:** `<command or concrete check>`  
> **Bundled Assets:** `<scripts or templates needed, or None>`
```

This turns every prompt page into a living specification: when a `Candidate` has a crisp trigger, verification check, and asset list, drafting its `SKILL.md` in `DocumentSkills` becomes a quick, repeatable extraction.

---

## Surfacing Skills Embedded Outside `AI/prompts/`

As `volcano-plot` (sourced from [`datasci/volcano.md`](../../datasci/volcano.md) and [`R/visualize/volcano.md`](../../R/visualize/volcano.md)) demonstrated, high-value workflows often originate in topic folders rather than `AI/prompts/`. Including topic-embedded workflows in the [`AI/prompts/README.md`](../prompts/README.md#triage-from-prompts-to-skills) triage matrix ensures prompts inside `github/design/`, `github/move/`, `datasci/`, `R/`, and `python/` are audited alongside `AI/prompts/`.

---

## Concrete Inventory: Wave 1 Graduated & Wave 2 Candidates

| Wave | Skill Name | Source in `DocumentTools` | Canonical Bundled Assets in `DocumentSkills` | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Wave 1** | `agents-craft` | [`AI/prompts/agents_craft_templates.md`](../prompts/agents_craft_templates.md), [`AI/agents.md`](../agents.md) | `references/templates.md` | Graduated — live & validated |
| **Wave 1** | `check-links` | [`AI/prompts/check_links.md`](../prompts/check_links.md) | `scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py` | Graduated — live & validated |
| **Wave 1** | `quarto-slides` | [`AI/prompts/quarto.md`](../prompts/quarto.md) | `assets/custom.scss`, `references/deck-template.qmd` | Graduated — live & validated |
| **Wave 1** | `refactor-docs` | [`AI/prompts/refactor.md`](../prompts/refactor.md), [`AI/prompts/justthedocs.md`](../prompts/justthedocs.md) | `references/just-the-docs.md` | Graduated — live & validated |
| **Wave 1** | `r-workflow-package` | [`AI/prompts/workflow.md`](../prompts/workflow.md) | `references/templates.md` | Graduated — live & validated |
| **Wave 1** | `version-r-history` | [`AI/prompts/github.md`](../prompts/github.md) | `references/git-timestamp-pattern.md` | Graduated — live & validated |
| **Wave 1** | `volcano-plot` | [`datasci/volcano.md`](../../datasci/volcano.md), [`R/visualize/volcano.md`](../../R/visualize/volcano.md) | `references/blueprints.md` | Graduated — live & validated |
| **Wave 2** | `devel-guide` | [`AI/prompts/devel_guide.md`](../prompts/devel_guide.md) | None | Candidate — clear blueprint |
| **Wave 2** | `repo-design-audit` | [`github/design/README.md`](../../github/design/README.md#reusable-prompt-for-repository-design-audits) | None | Candidate — already used across `pfGuides` |
| **Wave 2** | `move-github-repo` | [`github/move/README.md`](../../github/move/README.md) | None | Candidate — pre-transfer checklist |
| **Wave 2** | `render-rmd-pages` | [`AI/prompts/render_rmd.md`](../prompts/render_rmd.md) | `scripts/render_rmd.R` | Candidate — bundle R script |
| **Wave 2** | `shiny-gallery` | [`AI/prompts/gallery.md`](../prompts/gallery.md), [`AI/prompts/debouncer.md`](../prompts/debouncer.md) | `references/debouncer.md` (optional) | Candidate — pair gallery + debouncer gotchas |
| **Stay** | *(Not a skill)* | [`AI/prompts/migrate.md`](../prompts/migrate.md), ResearchDrive notes, 1-line micro-prompts | — | Keep in `DocumentTools` |

---

## Related Pages

- [Create and Use AI Skills](README.md) — Core Agent Skills concepts, progressive disclosure, and authoring tips.
- [DocumentTools Companion Skills](companion.md) — Active catalog of graduated skills and Antigravity attachment recipes.
- [Plan DocumentSuite Metarepo](documentskills.md) — Architecture of the `DocumentTools` + `DocumentSkills` sister repositories.
- [Skills Autonomy & Portability Workflow](autonomy.md) — Zero-prompt portability guardrails, `validate_skills.py`, and the 6-step candidate promotion guide.
- [Craft Prompts](../prompts/README.md#triage-from-prompts-to-skills) — Live prompt-to-skill triage matrix and prompt incubator.
