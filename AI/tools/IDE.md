---
title: "VS Code–Family AI IDEs"
parent: "AI Tools & IDEs"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 1
---

# VS Code–Family AI IDEs

- [Why the VS Code Family Matters](#why-the-vs-code-family-matters)
- [Local VS Code–Family IDEs & Companion Agents](#local-vs-codefamily-ides--companion-agents)
- [Cloud-Based Research Environments](#cloud-based-research-environments)
- Additional Pages
  - [Modify Editor AI Behavior](editor.md)
  - [Connect Box Drive to AI Workspaces](box.md)
  - [What is an AI Harness?](harness.md)
  - [Google Gemini & Antigravity](../models/gemini.md)

## Why the VS Code Family Matters

Initially, it seemed important to understand
[Model Context Protocol (MCP)](https://modelcontextprotocol.io/),
the concept and protocol developed by Anthropic (and first available in `Claude Code`).
The revolutionary idea is that a large language model (LLM) is not just a text generator,
but can interact with your other tools and data to get information and take actions.

However, this was quickly integrated into
[integrated development environments (IDEs)](https://www.geeksforgeeks.org/blogs/what-is-ide/)
building on
[Visual Studio Code (VS Code)](https://code.visualstudio.com/)
so that one can edit code manually and/or interact with an LLM via an AI agent in a side panel.
This AI agent uses MCP and built-in workspace tools to connect with your data and code under your guidance.
We need not be concerned about the low-level MCP mechanics; instead, we carry on conversations with an AI agent who, with explicit permission from us, changes local code or documents and creates reports.

Because so many modern AI editors share VS Code's open-source foundation (Code-OSS), core workflows transfer directly across tools:

- **Shared settings (`settings.json`)**: Editor preferences such as `"editor.inlineSuggest.enabled": false` work identically across VS Code–family IDEs (see [Modify Editor AI Behavior](editor.md)).
- **Shared shortcuts & Command Palette**: Opening settings (`Cmd+,` on macOS / `Ctrl+,` on Windows/Linux), the Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`), and inline AI edit (`Cmd+I` / `Ctrl+I`) follow the same conventions.
- **Multi-root workspaces**: Attaching external synced folders via **File → Add Folder to Workspace...** works the same way in every VS Code–family editor (see [Connect Box Drive to AI Workspaces](box.md)).
- **Extensions & integrated terminals**: Language extensions (R, Python, Quarto, Git) and terminal shells behave consistently across the family.

## Local VS Code–Family IDEs & Companion Agents

Many AI coding tools began as forks of [VS Code](https://code.visualstudio.com/) that integrate LLMs with local files and tools; some have evolved into standalone desktop apps or terminal companions while keeping VS Code compatibility.

| Tool | Relationship to VS Code | Primary Focus |
| :--- | :--- | :--- |
| [**Visual Studio Code**](https://code.visualstudio.com/) + [**GitHub Copilot**](https://github.com/features/copilot) | Upstream base editor | General-purpose IDE with Copilot inline suggestions, chat, and agent mode. |
| [**Google Antigravity**](https://antigravity.google/) | VS Code–based IDE (`Antigravity IDE`) + standalone app/CLI/SDK | Multi-agent coding and research powered by Gemini (see [Google Gemini & Antigravity](../models/gemini.md)). |
| [**Posit Positron**](https://positron.posit.co/) ([GitHub](https://github.com/posit-dev/positron)) | Open-source VS Code fork by Posit | Data science IDE tailored for R and Python (successor to RStudio for polyglot workflows). |
| [**Cursor**](https://cursor.com) | AI-first VS Code fork | Multi-file agent edits, tab completion, and MCP tool integration. |
| [**Windsurf**](https://windsurf.dev) | AI-first VS Code fork | Agentic IDE ("Cascade") for repository-scale edits and workflows. |
| [**Claude Code**](https://github.com/anthropics/claude-code) ([claude.ai](https://claude.ai)) | Terminal CLI & IDE extension | Anthropic's agentic coding tool usable inside VS Code's terminal or standalone. |
| [**OpenAI Codex**](https://openai.com/index/openai-codex/) | Cloud & CLI coding agent | OpenAI's software engineering agent for parallel repository tasks. |

See also the caution in [Using R in VS Code with Radian](../../R/radian.md) about `radian` and AI environments.

## Cloud-Based Research Environments

Cloud-based research environments enable researchers,
including students and instructors,
to develop code, optionally with AI agent interactions,
without having to set up systems on their own devices.

- [**GitHub Codespaces**](https://github.com/features/codespaces): A cloud-based VS Code IDE optionally integrated with any [GitHub](../../github/) repository, pairing naturally with [GitHub Copilot](https://github.com/features/copilot) and [GitHub Pages](../../github/pages/README.md) for publishing portfolios and documentation.
- [**Google Colab**](https://colab.research.google.com/): A free, browser-based notebook environment for R and Python, with optional AI support via [Google Gemini](https://gemini.google/about/).
- [**CyVerse Discovery Environment**](https://de.cyverse.org/): A cloud-based environment for data science and bioinformatics used in conjunction with the [Environmental Science and Innovation & Impact Laboratory (ESIIL)](https://esiil.org/) to catalyze instruction, research, and tool development. CyVerse DE integrates VS Code with AI extensions ([Roo and Cline](https://www.openxcell.com/blog/roo-code-vs-cline/), which work best in Chrome) and can tunnel open-source LLMs via [AI Verde](https://chat.cyverse.ai/) ([Manual](https://aiverde-docs.cyverse.ai/), [API](https://aiverde-docs.cyverse.ai/api/)).
- **NSF Compute Infrastructure**: CyVerse and AI Verde use [Jetstream2](https://jetstream-2.iu.edu) ⚠️ to host computing tools at scale as part of NSF-funded [ACCESS](https://access-ci.org) ⚠️, alongside [HTCondor](https://htcondor.org) and [PATh](https://path-cc.io). ACCESS resources typically require an educational account and benefit from technical guidance.
