---
title: "Explore Skills Ecosystem"
parent: "Create and Use AI Skills"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 5
---

# Explore Skills Ecosystem

This reference covers how local skill clones relate to GitHub repositories, how to discover and audit skills across GitHub (`type=ai_resources`), what built-in platform skills ship with Antigravity, and curated external learning resources. For core Agent Skills concepts and authoring basics, see [Create and Use AI Skills](README.md).

- [Relation of Skills on Your Computer and GitHub](#relation-of-skills-on-your-computer-and-github)
- [Discovering and Auditing Skills on GitHub (`type=ai_resources`)](#discovering-and-auditing-skills-on-github-typeai_resources)
- [Built-in Platform Skills (Antigravity and Gemini)](#built-in-platform-skills-antigravity-and-gemini)
- [Curated Learning Resources](#curated-learning-resources)
- [Related Pages](#related-pages)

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
- [Agents and Workspace Rules (`AGENTS.md`)](../context/agents.md) · [Engineer Context](../context/README.md) · [What is an AI Harness?](../tools/harness.md)

---

## Related Pages

- [Create and Use AI Skills](README.md) — Core Agent Skills concepts, anatomy, progressive disclosure, and authoring basics.
- [DocumentTools Companion Skills](companion.md) — Active catalog of graduated skills and Antigravity/plugin attachment recipes.
- [Plan DocumentSuite Metarepo](documentskills.md) — Architecture of the `DocumentTools` + `DocumentSkills` sister repositories.
- [Stage Prompt-to-Skills Lifecycle](lifecycle.md) — Four-stage prompt lifecycle and Rule of 4 graduation criteria.
- [Skills Autonomy & Portability Workflow](autonomy.md) — Zero-prompt portability guardrails, `validate_skills.py`, and candidate promotion guide.
