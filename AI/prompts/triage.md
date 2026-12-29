---
title: "Triage Prompts to Skills"
parent: "Craft Prompts"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 14
---

# Triage Prompts to Skills

This page maintains the live prompt-centric inventory for `DocumentTools`—tracking standalone guides in [`AI/prompts/`](README.md) alongside prompts embedded in topic folders (`github/`, `guides/`, `datasci/`, `AI/`).

Prompts follow a four-stage lifecycle (see [Stage Prompt-to-Skills Lifecycle](../skills/lifecycle.md)): **Micro-Prompt** (short inline habits in [Craft Prompts](README.md)), **Case Study / Log** (project-specific debugging or migration history that stays in `DocumentTools`), **Skill Candidate** (repeatable multi-step workflow ready to spin off), and **Graduated Skill** (active `SKILL.md` hosted canonically in [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills)). When graduating a `Skill Candidate`, follow the 6-step promotion checklist in [Skills Autonomy & Portability Workflow](../skills/autonomy.md#how-to-prepare--promote-a-skill-candidate-to-documentskills).

- [Documentation & Publishing](#documentation--publishing)
- [AI & Repository Architecture](#ai--repository-architecture)
- [R, Shiny & Data Science](#r-shiny--data-science)
- [Topic-Embedded Framing & Q&A Prompts](#topic-embedded-framing--qa-prompts)
- [Case Studies & Historical Logs](#case-studies--historical-logs)
- [Related Pages](#related-pages)

---

## Documentation & Publishing

*Selective preset: [`presets/docs.json`](https://github.com/byandell/DocumentSkills/blob/main/presets/docs.json)*

| Prompt Guide | Status | Skill Name | Canonical Assets (for `DocumentSkills`) |
| :--- | :--- | :--- | :--- |
| [Check External Links & Audit Broken References](./check_links.md) | **Graduated Skill** (Wave 1) | [`check-links`](https://github.com/byandell/DocumentSkills/blob/main/skills/check-links/SKILL.md) | `scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py` |
| [Quarto & Presentation Prompts](./quarto.md) | **Graduated Skill** (Wave 1) | [`quarto-slides`](https://github.com/byandell/DocumentSkills/blob/main/skills/quarto-slides/SKILL.md) | `assets/custom.scss`, `references/deck-template.qmd`, `references/pdf-to-slides.md` |
| [Refactor Documentation & Navigation](./refactor.md) & [Configure Just-the-Docs](./justthedocs.md) | **Graduated Skill** (Wave 1) | [`refactor-docs`](https://github.com/byandell/DocumentSkills/blob/main/skills/refactor-docs/SKILL.md) | `references/just-the-docs.md` |
| [Periodic AI Navigation Audits](../../github/pages/navigate.md#prompt-for-periodic-ai-navigation-audits) *(topic-embedded)* | **Reusable Prompt** (`refactor-docs` companion) | `refactor-docs` | Audit script in `github/pages/navigate.md` |
| [Render R Markdown to GitHub Pages](./render_rmd.md) | **Graduated Skill** (Wave 2) | [`render-rmd-pages`](https://github.com/byandell/DocumentSkills/blob/main/skills/render-rmd-pages/SKILL.md) | `scripts/render_rmd.R` (generalized), `references/frontmatter-pattern.md` |
| [Outline YouTube Videos & Embedded Timestamps](../../guides/video.md#reusable-prompt-template) *(topic-embedded)* | **Graduated Skill** (Wave 2) | [`video-outline`](https://github.com/byandell/DocumentSkills/blob/main/skills/video-outline/SKILL.md) | `scripts/normalize_vtt.py`, `assets/head_custom.html`, `references/outline-template.md` |

---

## AI & Repository Architecture

*Selective preset: [`presets/repo.json`](https://github.com/byandell/DocumentSkills/blob/main/presets/repo.json)*

| Prompt Guide | Status | Skill Name | Canonical Assets (for `DocumentSkills`) |
| :--- | :--- | :--- | :--- |
| [AI Agent Rules & CRAFT Templates](./agents_craft_templates.md) | **Graduated Skill** (Wave 1) | [`agents-craft`](https://github.com/byandell/DocumentSkills/blob/main/skills/agents-craft/SKILL.md) | `references/templates.md` |
| [Create Developer Guides (Blueprint & Case Study)](./devel_guide.md) | **Graduated Skill** (Wave 2) | [`devel-guide`](https://github.com/byandell/DocumentSkills/blob/main/skills/devel-guide/SKILL.md) | `references/archetypes.md` |
| [Repository Design Audit](../../github/design/README.md#reusable-prompt-for-repository-design-audits) *(topic-embedded)* | **Graduated Skill** (Wave 2) | [`repo-design-audit`](https://github.com/byandell/DocumentSkills/blob/main/skills/repo-design-audit/SKILL.md) | `references/archetypes-checklist.md` |
| [Move a Repo](../../github/move/README.md) *(topic-embedded)* | **Graduated Skill** (Wave 2) | [`move-github-repo`](https://github.com/byandell/DocumentSkills/blob/main/skills/move-github-repo/SKILL.md) | `references/move-checklist.md` |
| [Promote a Skill Candidate to `DocumentSkills`](../skills/autonomy.md#reusable-promotion-prompt) *(topic-embedded)* | **Reusable Prompt** | — | Uses `DocumentSkills/scripts/validate_skills.py` |

---

## R, Shiny & Data Science

*Selective preset: [`presets/r-dev.json`](https://github.com/byandell/DocumentSkills/blob/main/presets/r-dev.json)*

| Prompt Guide | Status | Skill Name | Canonical Assets (for `DocumentSkills`) |
| :--- | :--- | :--- | :--- |
| [Refactor Workflows](./workflow.md) | **Graduated Skill** (Wave 1) | [`r-workflow-package`](https://github.com/byandell/DocumentSkills/blob/main/skills/r-workflow-package/SKILL.md) | `references/templates.md` |
| [Version GitHub Docs](./github.md) | **Graduated Skill** (Wave 1) | [`version-r-history`](https://github.com/byandell/DocumentSkills/blob/main/skills/version-r-history/SKILL.md) | `references/git-timestamp-pattern.md` |
| [Volcano Plot Guide](../../datasci/volcano.md#original-prompt) & [R Visualization](../../R/visualize/volcano.md) *(topic-embedded)* | **Graduated Skill** (Wave 1) | [`volcano-plot`](https://github.com/byandell/DocumentSkills/blob/main/skills/volcano-plot/SKILL.md) | `references/blueprints.md` |
| [Create Shiny App Gallery](./gallery.md) | **Graduated Skill** (Wave 2) | [`shiny-gallery`](https://github.com/byandell/DocumentSkills/blob/main/skills/shiny-gallery/SKILL.md) | `references/shinylive-deploy.md`, `references/debouncer.md` |
| [GRCBD & Repeated-Measures Analysis Templates](../../datasci/nested.md#7-reusable-ai-prompt-templates) *(topic-embedded)* | **Graduated Skill** (Wave 2) | [`nested-design`](https://github.com/byandell/DocumentSkills/blob/main/skills/nested-design/SKILL.md) | `references/grcbd-models.md` |

---

## Topic-Embedded Framing & Q&A Prompts

These prompts live directly inside topic pages to document how each guide was conceived or to capture targeted troubleshooting conversations (all stay in `DocumentTools`):

| Folder | Page & Prompt Anchor | Focus |
| :--- | :--- | :--- |
| **`AI/tools/`** | [Modify Editor AI Behavior](../tools/editor.md#original-prompts) | Taming inline autocomplete & Antigravity permissions |
| **`AI/tools/`** | [What is an AI Harness?](../tools/harness.md#prompt) | Framing a local-first OCR assurance harness |
| **`AI/models/`** | [Recover Antigravity Chats](../models/gemini.md#recover-antigravity-chats) | Recovering lost conversations via CLI |
| **`AI/skills/`** | [Plan DocumentSuite Metarepo](../skills/documentskills.md#original-prompt) | Designing the `DocumentTools` + `DocumentSkills` split |
| **`AI/skills/`** | [Skills Autonomy & Portability Workflow](../skills/autonomy.md#original-prompt) | Zero-prompt autonomy for standalone skills |
| **`AI/skills/`** | [DocumentTools Companion Skills](../skills/companion.md#original-prompt) | Companion skills inventory & IDE attachment |
| **`AI/skills/`** | [Explore Skills Ecosystem](../skills/ecosystem.md#built-in-platform-skills-antigravity-and-gemini) | Inspecting built-in platform `SKILL.md` files |
| **`github/`** | [Team with Orgs](../../github/org.md#organization-authorization-oauth) | Resolving GitHub organization OAuth push permissions |
| **`github/pages/`** | [Deploy a Serverless Interactive Website](../../github/pages/serverless.md#1-high-level-architecture-how-it-works-without-a-backend) | Explaining `npm`/Vite GitHub Pages deployments |
| **`github/pages/`** | [Publish Quarto Dashboard](../../github/pages/quartolive.md#publish-quarto-dashboard) | Using Shinylive with Quarto dashboards |
| **`github/pages/`** | [GitHub Pages Profile Link (`serve.md`)](../../github/pages/serve.md) | Publishing an org repo under a user profile path |

---

## Case Studies & Historical Logs

These entries stay in `DocumentTools` as narrative references rather than standalone skills:

| Prompt Guide | Status | Notes |
| :--- | :--- | :--- |
| [Prompt Overview & Style Guide](./overview.md) | **Architecture Plan** | Prompt formatting conventions and cross-repo organization |
| [Plotly Debouncer & Iframe Embedding](./debouncer.md) | **Case Study** | Diagnostic deep dive; optional reference companion for `shiny-gallery` |
| [Migrate Documentation from DSHub](./migrate.md) | **Historical Log** | One-off repository migration record |
| [Explore Prompt Examples](./README.md#explore-prompt-examples) & [ResearchDrive](./README.md#document-folders-in-researchdrive) | **Micro-Prompts / Log** | Atomic conversational habits and folder inventory notes |

---

## Related Pages

- [Craft Prompts](README.md) — Prompt-flow diagram, saving walkthroughs, CRAFT basics, and micro-prompt examples.
- [Prompt Overview & Style Guide](overview.md) — Formatting conventions and placement architecture.
- [Stage Prompt-to-Skills Lifecycle](../skills/lifecycle.md) — Four-stage lifecycle rules and Rule of 4 graduation criteria.
- [DocumentTools Companion Skills](../skills/companion.md#inventory-of-companion-skills) — Skill-centric active catalog of graduated skills in `DocumentSkills`.
