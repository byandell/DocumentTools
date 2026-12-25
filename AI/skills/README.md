---
title: "Create and Use AI Skills"
parent: "AI (Artificial Intelligence)"
nav_order: 6
has_children: true
permalink: /AI/skills/
redirect_from:
  - /AI/skills.html
---

# Create and Use AI Skills

An **Agent Skill** is a reusable, modular package of procedural knowledge and helper scripts that teaches an AI agent *how* to execute a specific multi-step workflow reliably. Instead of repeating long instructions in every chat, you save the procedure once in a `SKILL.md` file and let the agent load it on demand.

- [Skills in Context: Rules, Skills, Tools, and Harnesses](#skills-in-context-rules-skills-tools-and-harnesses)
  - [Comparison of `AGENTS.md` and Agent Skills](#comparison-of-agentsmd-and-agent-skills)
- [Anatomy of a Skill and Progressive Disclosure](#anatomy-of-a-skill-and-progressive-disclosure)
  - [Directory Layout](#directory-layout)
  - [Progressive Disclosure and the Context Window](#progressive-disclosure-and-the-context-window)
  - [Where Skills Live and Precedence](#where-skills-live-and-precedence)
- [Hands-On: Creating and Using a Skill](#hands-on-creating-and-using-a-skill)
  - [Example: `quarto-slide-check` Skill](#example-quarto-slide-check-skill)
  - [Invoking a Skill](#invoking-a-skill)
  - [Best Practices for Writing Skills](#best-practices-for-writing-skills)
  - [Starter Prompts to Draft a Skill](#starter-prompts-to-draft-a-skill)
- [Relation of Skills on Your Computer and GitHub](#relation-of-skills-on-your-computer-and-github)
- [Discovering and Auditing Skills on GitHub (`type=ai_resources`)](#discovering-and-auditing-skills-on-github-typeai_resources)
- [Built-in Platform Skills (Antigravity and Gemini)](#built-in-platform-skills-antigravity-and-gemini)
- [Curated Learning Resources](#curated-learning-resources)
- Additional Pages *(narrative progression from active catalog to promotion)*
  - [DocumentTools Companion Skills](companion.md) — What skills exist and how to attach them
  - [Plan DocumentSuite Metarepo](documentskills.md) — How `DocumentTools` and `DocumentSkills` fit together
  - [Stage Prompt-to-Skills Lifecycle](lifecycle.md) — How prompts incubate and qualify as skill candidates
  - [Skills Autonomy & Portability Workflow](autonomy.md) — How candidates are hardened, validated, and promoted

---

## Skills in Context: Rules, Skills, Tools, and Harnesses

AI coding assistants (such as Antigravity, Claude Code, Cursor, GitHub Copilot, and Codex) separate project customization into four complementary layers:

| Layer | Config / Pattern | Role | When Loaded |
| :--- | :--- | :--- | :--- |
| **Rules** | [`AGENTS.md`](../agents.md), `GEMINI.md` | Static repository context, coding standards, and safety boundaries | Always loaded automatically |
| **Skills** | `skills/<name>/SKILL.md` | Portable, multi-step procedural runbooks and workflow recipes | On demand (progressive disclosure) |
| **Tools / MCP** | `mcp_config.json`, CLIs | Executable instruments and APIs the agent can call | Registered with the environment |
| **Harnesses** | Execution & assurance layers ([harness.md](../harness.md)) | Governs preflight, deterministic execution, verification, and recovery | Enforced around agent runs |

Think of **Rules** as *where* and *how carefully* the agent works, **Skills** as *what repeatable workflows* it knows how to run, **Tools/MCP** as the *instruments* it invokes, and **Harnesses** as the *guardrails and test infrastructure* keeping results reliable.

### Comparison of `AGENTS.md` and Agent Skills

| Feature | [`AGENTS.md`](../agents.md) | Agent Skills ([`SKILL.md`](https://agentskills.io/home)) |
| :--- | :--- | :--- |
| **Primary Purpose** | Defines **repository-specific context** (tech stack, coding standards, project layout, architecture rules). | Packages **procedural knowledge** or actionable automation capabilities (how to render, audit, deploy, or test). |
| **Scope** | Bound to a specific codebase/repository (static local context). | Portable across different repositories and platforms (reusable "recipes"). |
| **Core Components** | A single Markdown file matching the [agents.md specification](https://agents.md). | A folder containing `SKILL.md` (YAML frontmatter + steps) and optional `scripts/`, `references/`, and `examples/`. |
| **Trigger Mechanism** | Loaded automatically when an agent begins working inside that repository. | Activated dynamically on demand when the agent recognizes a matching task or trigger. |

For example, your `AGENTS.md` might state that R packages use `roxygen2` and `devtools::check()`, while an Agent Skill teaches the agent the exact multi-step checklist for cutting a release, auditing links, or rendering Quarto slides.

---

## Anatomy of a Skill and Progressive Disclosure

### Directory Layout

Each skill lives in its own named subdirectory inside a `skills/` folder:

```text
.agents/skills/<skill-name>/
├── SKILL.md          # Required: YAML frontmatter (name, description) + instructions
├── scripts/          # Optional: helper scripts (Bash, Python, R)
├── references/       # Optional: bulky docs or specs read only when needed
└── examples/         # Optional: sample inputs, outputs, or templates
```

### Progressive Disclosure and the Context Window

A common concern is whether adding many skills will bloat the agent's [context window](../context.md). Agent Skills solve this using **progressive disclosure**:

1. **Always visible (tiny footprint)**: Only each skill's `name` and `description` from the YAML frontmatter are injected into the agent's prompt so it knows what skills exist.
2. **Loaded on demand**: The body of `SKILL.md` is read *only* when the agent (or user) activates that skill for a matching task.
3. **Deep references on demand**: Bulky manuals or templates placed in `references/` or `examples/` are read only if the active workflow actually needs them.

Because of this design, **`description` is the single most important field**—it tells the agent *what* the skill does and *when* to activate it.

### Where Skills Live and Precedence

- **Workspace / Project-level (`.agents/skills/`)**: Checked into Git at the repository root (or a subdirectory) so collaborators and agents share the same workflow recipes. Highest priority.
- **User / Machine-level (`~/.agents/skills/` or `~/.gemini/config/`)**: Applies across all repositories on your machine for personal workflows.
- **Built-in / Platform skills**: Bundled read-only inside the IDE/agent platform (see [Built-in Platform Skills](#built-in-platform-skills-antigravity-and-gemini)).

---

## Hands-On: Creating and Using a Skill

### Example: `quarto-slide-check` Skill

Below is a minimal, self-contained `SKILL.md` tailored to a Quarto documentation repository (stored at `.agents/skills/quarto-slide-check/SKILL.md`):

```markdown
---
name: quarto-slide-check
description: >-
  Render and validate Quarto RevealJS slide decks in quarto/. Use when the user
  asks to update, audit, or verify a Quarto presentation before publishing.
---

# Quarto Slide Check

Follow these steps whenever updating a `.qmd` slide deck in `quarto/`:

## Steps

1. Confirm the YAML header includes `embed-resources: true`, `history: false`,
   and a valid `footer` link back to the parent section.
2. Verify all Slide 2 Table of Contents anchor links match the `#` section
   headings in the deck.
3. Render the deck locally:
   `quarto render quarto/<deck>.qmd`
4. Verify rendered section IDs and confirm exit code `0` with no broken
   relative links before reporting completion.
```

### Invoking a Skill

Skills can be triggered in two ways:

- **Automatic (default — description matching)**: At startup, the agent sees the `name` and `description` of every discovered skill. When your prompt matches a skill's description (e.g., *"audit broken links in this repo"* or *"scaffold an `AGENTS.md`"*), the agent loads that `SKILL.md` automatically.
- **Explicit (by name)**: To guarantee a specific skill is used, name it directly in your prompt (e.g., *"Use the `check-links` skill on `README.md`"* or *"Run the `agents-craft` skill"*).
- **Verify discovery**: Open any repository and ask *"Which custom skills do you have available?"* to confirm your configured skills are visible.

### Best Practices for Writing Skills

1. **Write clear trigger descriptions**: Use third-person in `description` to state both *what* the skill does and *when* the agent should activate it.
2. **Control bloat with 3-tier progressive disclosure**: Keep `SKILL.md` to a crisp procedural checklist (~35–55 lines). Put distilled templates, schemas, or helper scripts in sibling subfolders (`references/`, `examples/`, `scripts/`, `assets/`) capped at ~150 lines per reference file—they cost **0 baseline tokens** until the active skill explicitly reads them—while keeping long narrative guides and slides in your documentation repo.
3. **Add an `## Execution Scope` guardrail to prevent permission prompts**: State explicitly that the skill is self-contained (use only `SKILL.md`, its bundled subfolders, and files in the active repo), bound repository inspection to fast top-level metadata checks (avoiding unnecessary `git log` or sibling-repo scans), and place external documentation links in a bottom `## Further Reading (Human Reference — Do Not Fetch)` footer so the agent never tries to open sibling repos outside the sandbox or fetch URLs mid-run. See [Skills Autonomy & Portability Workflow](autonomy.md) for the full candidate promotion checklist and automated `validate_skills.py` checks.
4. **Include explicit verification steps**: Always tell the agent how to confirm success (e.g., `quarto render`, `pytest`, `devtools::check()`).
5. **Add anti-rationalization rules where needed**: For critical workflows (like TDD or link verification), state explicitly that steps must not be skipped.
6. **Avoid duplicating general knowledge**: Focus on *your* project's conventions and edge cases rather than explaining standard R, Python, or Markdown syntax.

### Starter Prompts to Draft a Skill

You can ask your AI agent to scaffold a skill directly from an existing workflow or repository rationale:

- *"Create a skill in `.agents/skills/<name>/SKILL.md` that captures the workflow we just ran, including verification steps."*
- *"Create a skill as described in the project rationale."*
- *"Where are the files for this skill stored, and when will it trigger?"*

For a real-world scientific example created this way, see [Heureka/Projects/Skill4AttieData](https://github.com/AttieLab-Systems-Genetics/Heureka/tree/main/Projects/Skill4AttieData).

---

## Relation of Skills on Your Computer and GitHub

**Skills must be on your computer.**
Skills at the user level reside locally in folder `~/.agents/`,
possibly alongside `~/.agents/AGENTS.md` and other files.
AI coding assistants such as Antigravity read an optional global config file at
`~/.agents/skills.json` or `~/.gemini/config/skills.json` (or similar address),
which is read once at startup.
The file `skills.json` only accepts **local filesystem paths**
(absolute `/...`, home-relative `~/...`, or workspace-relative `./...`)
and does not fetch `SKILL.md` files directly from a symbolic link or URL (such as GitHub) at runtime.
Suppose your local copy of a repo containing skills is `~/Documents/GitHub/<repo-name>`,
with `<repo-name>` standing in for your repository name (for example, [`DocumentSkills`](https://github.com/byandell/DocumentSkills)).
Think of the two systems working together:

- **GitHub**
([`https://github.com/byandell/DocumentSkills/tree/main/skills`](https://github.com/byandell/DocumentSkills/tree/main/skills))
is the canonical, versioned source of truth (`git pull` updates your skills on any machine, and lets collaborators copy or clone them).
- **Your local clone**
(`~/Documents/GitHub/DocumentSkills/skills` or `<repo-name>/.agents/skills`)
is what Antigravity reads locally, instantly, and offline.

If you copy [`DocumentSkills/skills/`](https://github.com/byandell/DocumentSkills/tree/main/skills) from your repo or GitHub to your computer folder `~/.agents/skills/`,
it will not be updated when `DocumentSkills` changes in the future.

For the active inventory of companion skills in `DocumentSkills` and step-by-step global, per-project, and plugin attachment recipes, see [DocumentTools Companion Skills](companion.md#how-to-attach-and-employ-these-skills-in-antigravity-ide).

---

## Discovering and Auditing Skills on GitHub (`type=ai_resources`)

GitHub supports a dedicated `type=ai_resources` search filter that indexes AI customization files across repositories (such as `SKILL.md`, `AGENTS.md`, and instruction files).

For example, this search finds all other `byandell` repositories whose AI resource files reference `DocumentTools` (including its earlier names `Documentation` and `Documention`):

- [AI Resources for Document Tools](https://github.com/search?q=owner%3Abyandell+-repo%3Abyandell%2FDocumentTools+%28%22byandell.github.io%2FDocumentTools%22+OR+%22byandell.github.io%2FDocumentation%22+OR+%22byandell.github.io%2FDocumention%22%29&type=ai_resources)

You can adapt this pattern to audit your own ecosystem or discover community skills:

- **Audit all your AI resource files**: `owner:byandell` with `type=ai_resources` on GitHub Search.
- **Find skills in a collaborating organization**: `owner:CU-ESIIL path:SKILL.md` or `owner:CU-ESIIL` with `type=ai_resources`.
- **Browse open-source skill collections**: [GitHub Topics: agent-skills](https://github.com/topics/agent-skills).

---

## Built-in Platform Skills (Antigravity and Gemini)

**Prompts:**

- Where is `SKILL.md` that you used for this last response?
- You also used `ide.md`, `app.md`, `rules.md` and `cli.md`. Do I need to know about them?

### Built-in Skills

Antigravity bundles read-only built-in skills under `~/.gemini/antigravity/builtin/skills/`, for example:

1. **Antigravity Guide**:
   - `antigravity_guide/SKILL.md`
   - Accompanying editor reference: `antigravity_guide/references/ide.md` (*covers editor modalities: Tab Autocomplete vs. Inline Command* <kbd>⌘</kbd>+<kbd>I</kbd> / <kbd>Ctrl</kbd>+<kbd>I</kbd>)
2. **Antigravity Customizations**:
   - `agy-customizations/SKILL.md`
   - Accompanying rules reference: `agy-customizations/docs/rules.md` (*covers discovery and hierarchy of global `AGENTS.md` rules*)

### Other System Markdowns

**No, you don't need to read, edit, or manage these files.**

They are read-only reference manuals bundled internally inside Antigravity's built-in skills directory (`~/.gemini/antigravity/builtin/skills/`). The agent consults them as "user manuals" to look up how the platform works:

| Reference File | What It Covers | Do You Need to Care? |
| :--- | :--- | :--- |
| `agy-customizations/docs/rules.md` | How the system discovers and prioritizes `AGENTS.md` and `GEMINI.md` files. | **Useful concept only**: Knowing that `~/.agents/AGENTS.md` governs all projects lets you set system-wide preferences. |
| `antigravity_guide/references/ide.md` | The editor's three AI modes: Tab autocomplete, Inline Command (<kbd>⌘</kbd>+<kbd>I</kbd> / <kbd>Ctrl</kbd>+<kbd>I</kbd>), and Sidebar Chat. | **Optional**: Helpful if you want to know what editor shortcuts exist. |
| `antigravity_guide/references/app.md` | The desktop app UI (sidebar, chat canvas, permissions, and settings). | **No**: Just platform documentation. |
| `antigravity_guide/references/cli.md` | Terminal CLI flags and slash commands for `agy`. | **No** (unless you work from the terminal using the `agy` CLI). |

In short: the only files you ever need to create or edit are your own `~/.agents/AGENTS.md` and project-level `.agents/` folders (rules and skills).

---

## Curated Learning Resources

### Standards, Courses & Platform Docs

- [AgentSkills.io](https://agentskills.io/home) — Open Agent Skills specification
- [Introduction to Agent Skills (Anthropic Courses)](https://anthropic.skilljar.com/introduction-to-agent-skills)
- [Antigravity Agent Skills](https://antigravity.google/docs/skills) & [Antigravity Skills (CodeLabs)](https://codelabs.developers.google.com/getting-started-google-antigravity#8)

### Skill Libraries & Real-World Examples

- [Anthropic Skills (GitHub)](https://github.com/anthropics/skills) & [Claude Skills](https://claude.com/skills)
- [Agent Skills for Context Engineering (Murat Cankoylan)](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering)
- [GitHub Topics: agent-skills](https://github.com/topics/agent-skills)
- [Heureka/Projects/Skill4AttieData](https://github.com/AttieLab-Systems-Genetics/Heureka/tree/main/Projects/Skill4AttieData)

### Scientific Skills & Benchmarks

- [Skills for Scientific Discovery (Heureka Skills)](https://heurekaskills.com/)
- [lab-bench — Heureka Skills](https://heurekaskills.com/lab-bench/)
- [Inside Scientific Benchmarks (Heureka Labs)](https://www.heurekalabs.co/blog/inside-scientific-benchmarks/)

### Conceptual Comparisons

- [Skills vs. Tools](https://thisvsthat.io/skills-vs-tools)
- [Skill vs. Tool, MCP vs. API](https://taoproductleader.substack.com/p/skill-vs-tool-vs-mcp-vs-api)
- [Agents and Workspace Rules (`AGENTS.md`)](../agents.md) · [Engineer Context](../context.md) · [What is an AI Harness?](../harness.md)
