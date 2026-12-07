---
name: agents-craft
description: >-
  Scaffold or refine a token-efficient project AGENTS.md file using the CRAFT
  framework (Context, Role, Action & Verification, Format, Tone) matched to the
  repository archetype. Use when the user asks to create or update AGENTS.md.
---

# Scaffold Project `AGENTS.md` (CRAFT Framework)

Companion guides: `AI/agents.md` and `prompts/agents_craft_templates.md` in `DocumentTools`.

## Steps

1. **Inspect the Repository**:
   - Identify the repo archetype: (1) Pure R package / Shiny app, (2) Pure Python / data science, (3) Dual R + Python polyglot, (4) Documentation / Quarto / Jekyll site, or (5) Technical / academic writing.
   - Note key directories, config files, and exact local verification commands (`devtools::check()`, `pytest`, `quarto render`, etc.).
2. **Draft a Concise `AGENTS.md` (20–35 Lines)**:
   - Because `AGENTS.md` loads on every turn, keep it tight, imperative, and free of boilerplate.
   - Organize into the 5 **CRAFT** sections:
     - **Context**: Repo purpose, published URL (if any), core directories, key config files.
     - **Role**: Concise domain persona (e.g., *Bioinformatics R Developer*, *Technical Documentation Architect*).
     - **Action & Verification**: Exact local build/test commands and safety boundaries (e.g., no automatic `git commit`/`git push`).
     - **Format & Conventions**: Language/doc rules (explicit `pkg::func()`, `roxygen2`, Python type hints, single H1, relative link hygiene).
     - **Tone & Collaboration**: Concise, direct, complete drop-in diffs.
3. **Check Cascading Rules**:
   - Do not duplicate universal rules already in `~/.agents/AGENTS.md`.
   - If the repo uses `.agents/AGENTS.md` alongside root `AGENTS.md`, make `.agents/AGENTS.md` a 2-line pointer to `../AGENTS.md`.
   - If the repo is a Just-the-Docs Jekyll site, add `nav_exclude: true` in YAML frontmatter.

## Verification

- Confirm `AGENTS.md` has a single `# H1` heading, stays concise (~20–35 lines), and references only real paths and commands present in the repository.
