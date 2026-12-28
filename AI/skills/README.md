---
title: "Launch Skills"
parent: "AI (Artificial Intelligence)"
nav_order: 5
has_children: true
permalink: /AI/skills/
redirect_from:
  - /AI/skills.html
---

# Launch Skills

An **Agent Skill** is a reusable, modular package of procedural knowledge and helper scripts that teaches an AI agent *how* to execute a specific multi-step workflow reliably. Instead of repeating long instructions in every chat, you save the procedure once in a `SKILL.md` file and let the agent load it on demand.

- [How Skills Documentation Is Organized](#how-skills-documentation-is-organized)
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
- Additional Pages *(narrative progression from active catalog to ecosystem)*
  - [DocumentTools Companion Skills](companion.md) — What skills exist and how to attach them
  - [Plan DocumentSuite Metarepo](documentskills.md) — How `DocumentTools` and `DocumentSkills` fit together
  - [Stage Prompt-to-Skills Lifecycle](lifecycle.md) — How prompts incubate and qualify as skill candidates
  - [Skills Autonomy & Portability Workflow](autonomy.md) — How candidates are hardened, validated, and promoted
  - [Explore Skills Ecosystem](ecosystem.md) — Local vs. GitHub sync, GitHub `type=ai_resources`, Antigravity built-ins, and learning resources
  - [Share a Skill by Email](email.md) — Ready-to-send email template and URL reference for sharing skills with colleagues

---

## How Skills Documentation Is Organized

Skills documentation is split by single responsibility across `AI/skills/` and `AI/prompts/` so no inventory or rule set is duplicated:

| Page | Single Responsibility |
| :--- | :--- |
| **[Launch Skills](README.md)** *(this page)* | Core Agent Skills concepts, anatomy, progressive disclosure, and authoring basics |
| **[DocumentTools Companion Skills](companion.md)** | **Skill-centric catalog**: active graduated skills in `DocumentSkills` and Antigravity/plugin attachment recipes |
| **[Plan DocumentSuite Metarepo](documentskills.md)** | **Architecture**: how `DocumentTools` and `DocumentSkills` coordinate via `DocumentSuite.code-workspace` |
| **[Stage Prompt-to-Skills Lifecycle](lifecycle.md)** | **Process & criteria**: 4-stage lifecycle, Rule of 4 graduation gate, and `Skill Status` callout spec |
| **[Skills Autonomy & Portability Workflow](autonomy.md)** | **Engineering & promotion runbook**: zero-prompt portability, `validate_skills.py`, and 6-step promotion checklist |
| **[Explore Skills Ecosystem](ecosystem.md)** | **Platform & ecosystem reference**: local vs. GitHub mechanics, `type=ai_resources` discovery, Antigravity built-ins, and learning links |
| **[Share a Skill by Email](email.md)** | **Colleague outreach**: ready-to-send email template and URL reference for sharing a skill (`video-outline` example) |
| **[Triage Prompts to Skills](../prompts/triage.md)** | **Prompt-centric triage**: domain-grouped index of standalone and topic-embedded prompts, Wave 2 candidates, and non-skill logs |

---

## Skills in Context: Rules, Skills, Tools, and Harnesses

AI coding assistants (such as Antigravity, Claude Code, Cursor, GitHub Copilot, and Codex) separate project customization into four complementary layers:

| Layer | Config / Pattern | Role | When Loaded |
| :--- | :--- | :--- | :--- |
| **Rules** | [`AGENTS.md`](../context/agents.md), `GEMINI.md` | Static repository context, coding standards, and safety boundaries | Always loaded automatically |
| **Skills** | `skills/<name>/SKILL.md` | Portable, multi-step procedural runbooks and workflow recipes | On demand (progressive disclosure) |
| **Tools / MCP** | `mcp_config.json`, CLIs | Executable instruments and APIs the agent can call | Registered with the environment |
| **Harnesses** | Execution & assurance layers ([harness.md](../tools/harness.md)) | Governs preflight, deterministic execution, verification, and recovery | Enforced around agent runs |

Think of **Rules** as *where* and *how carefully* the agent works, **Skills** as *what repeatable workflows* it knows how to run, **Tools/MCP** as the *instruments* it invokes, and **Harnesses** as the *guardrails and test infrastructure* keeping results reliable.

### Comparison of `AGENTS.md` and Agent Skills

| Feature | [`AGENTS.md`](../context/agents.md) | Agent Skills ([`SKILL.md`](https://agentskills.io/home)) |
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

A common concern is whether adding many skills will bloat the agent's [context window](../context/README.md). Agent Skills solve this using **progressive disclosure**:

1. **Always visible (tiny footprint)**: Only each skill's `name` and `description` from the YAML frontmatter are injected into the agent's prompt so it knows what skills exist.
2. **Loaded on demand**: The body of `SKILL.md` is read *only* when the agent (or user) activates that skill for a matching task.
3. **Deep references on demand**: Bulky manuals or templates placed in `references/` or `examples/` are read only if the active workflow actually needs them.

Because of this design, **`description` is the single most important field**—it tells the agent *what* the skill does and *when* to activate it.

### Where Skills Live and Precedence

- **Workspace / Project-level (`.agents/skills/`)**: Checked into Git at the repository root (or a subdirectory) so collaborators and agents share the same workflow recipes. Highest priority.
- **User / Machine-level (`~/.agents/skills/` or `~/.gemini/config/`)**: Applies across all repositories on your machine for personal workflows.
- **Built-in / Platform skills**: Bundled read-only inside the IDE/agent platform (see [Built-in Platform Skills](ecosystem.md#built-in-platform-skills-antigravity-and-gemini)).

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

For local-vs-GitHub sync mechanics, GitHub `type=ai_resources` discovery, Antigravity built-in skills, and curated learning resources, see [Explore Skills Ecosystem](ecosystem.md).
