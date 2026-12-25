---
title: "Prompt Overview & Style Guide"
parent: "Craft Prompts"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 15
---

# Prompt Overview & Style Guide

This guide documents the prompt review, formatting conventions, and cross-repository navigation architecture for `DocumentTools`. For the high-level prompt-flow diagram and quick-start examples, see [Craft Prompts](README.md); for the live inventory of standalone and topic-embedded prompts, see [Triage Prompts to Skills](triage.md).

- [Original Prompt](#original-prompt)
- [Prompt Formatting Conventions](#prompt-formatting-conventions)
- [Placement & Navigation Architecture](#placement--navigation-architecture)
- [Phased Implementation Plan](#phased-implementation-plan)
- [Related Pages](#related-pages)

---

## Original Prompt

> Prompt review: The folder `AI/prompts/` is the primary home for prompts, but prompts cut across the repo. Develop a plan addressing:
>
> - **Consistency**: How are prompts stated and highlighted? Some have bold `**Prompts:**`, some have sections `## Prompts`, some are written in italic. It makes sense for more complicated prompts to use unordered lists.
> - **Placement and navigation**: Prompts that are embedded in other folders serve a purpose to frame development of that page or section, but may be harder to discover.
> - **Overview**: Would a Mermaid diagram showing how prompts relate to `DocumentTools` organization and development be useful, and where would it sit?
>
> Follow-up: Proceed with all phases using blockquotes and placing the diagram near the top of `AI/prompts/README.md`. Keep `AI/prompts/README.md` lean by moving the triage matrix and expanded prompt inventory to `AI/prompts/triage.md`, and save the plan and its prompt in `AI/prompts/overview.md`.

---

## Prompt Formatting Conventions

An audit across `DocumentTools` identified seven competing prompt styles (varying bold colon placement, unquoted paragraphs, whole-prompt italics, blockquotes, and fenced blocks). To keep prompts readable, scannable, and copy-paste friendly, use this **3-tier convention**:

### 1. Standalone & Multi-Part Prompts — Upright Blockquotes (`>`)

- Use a `>` blockquote under a clear heading (`## Original Prompt`, `## Reusable Prompt`, or `### Prompt`), **without** wrapping the entire prompt in italics or outer quotation marks. Upright text keeps inline `` `code` ``, file paths, and **bold** terms legible.
- For **complicated prompts** with multiple requirements, constraints, or sub-tasks, use a short lead-in sentence followed by an **unordered list** (`-`)—or a numbered list (`1.`) when order matters:

```markdown
## Original Prompt

> Review prompts across `DocumentTools` and develop a plan addressing:
>
> - **Consistency**: Standardize how prompts are stated and highlighted.
> - **Placement & navigation**: Keep topic-embedded prompts in place while making them discoverable.
> - **Overview**: Add a Mermaid diagram showing how prompts relate to repo organization.
```

### 2. Multi-Section / CRAFT Templates — Fenced Code Blocks

- When exact copy-paste structure matters (e.g., `CRAFT` templates or multi-phase system prompts), use a fenced ```` ```markdown ```` or ```` ```text ```` block (as in [Refactor Docs](refactor.md#2-the-refactoring-prompt) and [Craft Prompts](README.md#prompt-crafts)).

### 3. Inline Habits & Q&A Pairs — `**Prompt:**` / `**Prompts:**`

- For a short list of atomic conversational habits (e.g., *"save the prompts used in this conversation to `prompts.md`"*), use `**Prompts:**` (or `## Prompts`) followed by a flat unordered list (`- ...`).
- For short conversational Q&A pairs, use `**Prompt:**` and `**Response:**` with the **colon inside the bold markers**, placing the prompt text in a `>` blockquote so it visually separates from the response.

### Heading Roles at a Glance

| Role | Recommended Heading | Body Format |
| :--- | :--- | :--- |
| Provenance / framing prompt that created the page | `## Original Prompt` | `>` blockquote (with `-` list if multi-part) |
| Copy-pasteable workflow template for readers | `## Reusable Prompt` / `### Reusable Prompt: <Task>` | `>` blockquote or ```` ```markdown ```` block |
| Short conversational habits or multi-turn Q&A | `## Prompts` or `**Prompt:**` / `**Response:**` | Unordered list (`-`) or `>` blockquote |

---

## Placement & Navigation Architecture

### Keep Topic-Embedded Prompts Local, Index Them Centrally

Prompts embedded inside topic folders (`github/`, `datasci/`, `guides/`, `AI/`) frame *why* a page exists and sit directly beside the code, diagrams, and domain context they govern. Moving them into `AI/prompts/` would strip context and break natural workflows. Instead:

1. **Lean Hub (`AI/prompts/README.md`)**: Holds the high-level [prompt-flow Mermaid diagram](README.md#how-prompts-connect-to-documenttools), core prompting habits (saving walkthroughs, System Instructions, CRAFT), and quick-start examples.
2. **Central Inventory (`AI/prompts/triage.md`)**: Hosts the live [Triage Prompts to Skills](triage.md) domain matrices—covering both standalone `AI/prompts/*.md` guides and all topic-embedded prompts across the repository with deep `#anchor` links.
3. **Reciprocal Back-Links**: Reusable topic-embedded prompts (`github/pages/navigate.md`, `guides/video.md`, `datasci/nested.md`, `github/design/README.md`) include a concise back-link to `AI/prompts/triage.md` so readers discovering a prompt in a topic folder can jump to the full catalog.

### Complementary Repository Diagrams

Each architectural Mermaid diagram in `DocumentTools` serves a distinct scope without duplication:

- **Build & rendering pipeline**: [`DEVELOPER.md`](../../DEVELOPER.md#architecture--rendering-pipeline) (`.md`/`.qmd` → Jekyll/Quarto → GitHub Pages).
- **Cross-repo metarepo loop**: [`AI/skills/documentskills.md`](../skills/documentskills.md#role-split--bidirectional-loop) (`DocumentTools` ↔ `DocumentSkills` ↔ local repos).
- **Internal prompt flow**: [`AI/prompts/README.md`](README.md#how-prompts-connect-to-documenttools) (topic-embedded prompts ↔ `AI/prompts/` hub ↔ site pages & `DocumentSkills`).

---

## Phased Implementation Plan

1. **Phase 1 — Structure, Diagram & Hub Index**
   - Create `AI/prompts/overview.md` (this plan & style guide) and `AI/prompts/triage.md` (expanded triage matrix + topic-embedded prompt inventory).
   - Streamline `AI/prompts/README.md` with the prompt-flow Mermaid diagram near the top and lean pointers to `triage.md` and `overview.md`.
   - Update cross-links in `AI/skills/lifecycle.md`, `AI/skills/README.md`, `AI/skills/autonomy.md`, `github/pages/mermaid.md`, `AGENTS.md`, and `AGENTS_mini.md`.
2. **Phase 2 — Formatting Cleanup in `AI/prompts/`**
   - Normalize `**Prompt**:` → `**Prompt:**`, wrap standalone prompts in upright `>` blockquotes, remove whole-prompt italics, and format multi-part prompts with unordered lists.
3. **Phase 3 — Topic-Embedded Cleanup & Back-Links**
   - Normalize prompt highlighting across topic-embedded pages (`github/`, `AI/`, `guides/`, `datasci/`) and add reciprocal links back to `AI/prompts/triage.md` on reusable prompts.
   - Run local link, frontmatter, and build verification.

---

## Related Pages

- [Craft Prompts](README.md) — Prompt-flow diagram, saving walkthroughs, CRAFT basics, and micro-prompt examples.
- [Triage Prompts to Skills](triage.md) — Live domain-grouped inventory of standalone and topic-embedded prompts.
- [Stage Prompt-to-Skills Lifecycle](../skills/lifecycle.md) — Four-stage lifecycle rules and Rule of 4 graduation criteria.
- [Draw Mermaid Diagrams](../../github/pages/mermaid.md#mermaid-diagrams-in-this-repository) — Repository-wide Mermaid diagram inventory and styling conventions.
