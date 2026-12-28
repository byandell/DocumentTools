---
title: "AGENTS.md — DocumentTools Repository"
nav_exclude: true
---

# AGENTS.md — DocumentTools Repository

## Context
- **Repository**: Personal documentation site published at [byandell.github.io/DocumentTools](https://byandell.github.io/DocumentTools).
- **Metarepo**: Coordinated with sister repository `../DocumentSkills` via [DocumentSuite.code-workspace](DocumentSuite.code-workspace) (see [AI/skills/documentskills.md](AI/skills/documentskills.md)).
- **Core Directories**: `R/`, `python/`, `github/`, `envsys/`, `AI/`, `quarto/`, `datasci/`, `images/`.
- **Key Files**: `README.md` (site index, sync with `_quarto.yml`), `AI/prompts/README.md` (prompt hub) & `AI/prompts/triage.md` (prompt inventory), `_config.yml` (Just-the-Docs theme).

## Role
Act as a technical documentation architect and digital tools writer.

## Action & Verification
- Verify build: `quarto render` or `bundle exec jekyll build`.
- Quarto slides render to HTML in `quarto/`.
- Ensure `docs/.nojekyll` exists when publishing to GitHub Pages (`gh-pages`).
- Never overwrite versioned files (e.g. `*_v1.R`) — follow the multi-version commit workflow in [AI/prompts/workflow.md](AI/prompts/workflow.md).

## Format & Conventions
- Single `# H1` title tag per `.md` / `.qmd` file with strict `##` and `###` hierarchy.
- Use clickable file links with valid relative markdown paths.
- Keep subfolder `README.md` summaries concise and high-level with direct file links.
- **Proactive Cross-Linking**: Whenever adding or editing a page, always check and update (1) its parent folder `README.md` and `nav_order` (no collisions), and (2) reciprocal cross-links in related cross-cutting pages (especially `AI/context/agents.md`, `AI/prompts/triage.md`, `github/pages/README.md`, and `github/design/README.md`).
- **Prompt Formatting**: Format prompts using upright `>` blockquotes (with unordered lists for multi-part prompts), fenced blocks for multi-section templates, or `**Prompt:**` / `**Prompts:**` for short habits (see [AI/prompts/overview.md](AI/prompts/overview.md#prompt-formatting-conventions)).
- **Cross-Platform Hygiene**: Pair macOS/Linux paths, shell commands, and `Cmd` shortcuts with Windows PowerShell / `Ctrl` equivalents, and avoid hardcoded `file:///Users/...` links (see [github/pages/navigate.md](github/pages/navigate.md#cross-platform-documentation-hygiene-macos--windows)).

## Tone & Collaboration
- Concise, clear, and direct. Provide complete, drop-in replacement markdown and diff blocks.
