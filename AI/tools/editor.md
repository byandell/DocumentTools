---
title: "Modify Editor AI Behavior"
parent: "AI Tools & IDEs"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 2
redirect_from:
  - /AI/editor/
  - /AI/editor.html
---

# Modify Editor AI Behavior

To tone down unsolicited AI edits across all projects and regain full control in VS Code–family IDEs (such as VS Code, Antigravity IDE, Positron, Cursor, or Windsurf—see [VS Code–Family AI IDEs](IDE.md)), adjust behavior at three levels: **disabling passive in-editor autocomplete**, **enforcing global guardrails in `~/.agents/AGENTS.md`**, and **(optionally) requiring explicit review for agent actions**.

- [1. Disable or Restrict In-Editor Autocomplete](#1-disable-or-restrict-in-editor-autocomplete)
- [2. Add Guardrails to Your Global Rules (`~/.agents/AGENTS.md`)](#2-add-guardrails-to-your-global-rules-agentsagentsmd)
- [3. Require Explicit Review for Agent Changes](#3-require-explicit-review-for-agent-changes)
  - [Example: Antigravity Agent UI Permissions](#example-antigravity-agent-ui-permissions)

## Original Prompts

- How do I tone down AI in the file editing mode? Suggestions are too often not vetted (hallucinated URLs, text off base). I would rather be more in charge. Tell me how to change it so that it affects all projects.
- Clarify location of `settings.json`.
- Clarify how to modify settings in Antigravity IDE.

---

## 1. Disable or Restrict In-Editor Autocomplete

By default, AI-enabled editors proactively suggest ghost-text completions and multi-line replacements as you type, which can hallucinate URLs or insert unvetted text.

### Option A: Toggle via the Status Bar (Fastest)

1. In the **bottom-right status bar** of your editor window, click the **AI / Tab / Copilot** status indicator.
2. Toggle **Suggestions in Editor** (or inline completions) to **Off**.

### Option B: Global User Settings (`settings.json`)

Open global User Settings (<kbd>⌘</kbd>+<kbd>,</kbd> on macOS / <kbd>Ctrl</kbd>+<kbd>,</kbd> on Windows/Linux) or open the JSON file directly via the Command Palette (<kbd>⌘</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd> → *Preferences: Open User Settings (JSON)*):

```json
{
  // Universal VS Code-family setting: disable automatic ghost-text suggestions while typing
  "editor.inlineSuggest.enabled": false,

  // Antigravity-specific: tone down speculative multi-line replacements (Supercomplete)
  "antigravity.tab.supercomplete": false
}
```

> [!NOTE]
> **Where `settings.json` lives on disk**:
> - **VS Code**: `~/Library/Application Support/Code/User/settings.json` (macOS) or `%APPDATA%\Code\User\settings.json` (Windows)
> - **Antigravity IDE**: `~/Library/Application Support/Antigravity/User/settings.json` (macOS) or `%APPDATA%\Antigravity\User\settings.json` (Windows)
> - Other VS Code forks (Positron, Cursor, Windsurf) follow the same `<AppName>/User/settings.json` pattern, and `"editor.inlineSuggest.enabled": false` applies to all of them.

### Shift to On-Demand Editing

With passive autocomplete turned off, you remain in charge. When you *do* want AI assistance on a specific snippet:

- Highlight the exact text block and press <kbd>⌘</kbd>+<kbd>I</kbd> (macOS) or <kbd>Ctrl</kbd>+<kbd>I</kbd> (Windows/Linux) (*Inline Edit*).
- Enter a specific prompt (e.g., *"clean up markdown formatting"* or *"document this function"*). The AI modifies **only** what you highlighted.

---

## 2. Add Guardrails to Your Global Rules (`~/.agents/AGENTS.md`)

Because your global instructions file at `~/.agents/AGENTS.md` (macOS/Linux) or `%USERPROFILE%\.agents\AGENTS.md` (Windows) applies across **all repositories and workspaces** (see [Agents and Workspace Rules](../context/agents.md)), you can enforce strict verification rules for any agent-generated file edits regardless of which model or IDE you use.

Add a section like the following to your global `AGENTS.md`:

```markdown
## Strict File Editing & Verification Rules

- **Zero Hallucinated URLs**: NEVER invent, infer, or speculate external URLs, DOI links, or documentation URLs. Only use URLs explicitly provided in the prompt, existing in the repository, or empirically verified via tool searches. If a URL is unknown, use a clear placeholder (e.g., `<URL>`) or ask.
- **Conservative & Targeted Edits**: Touch only the specific lines or functions requested. Do not add unsolicited boilerplate, stylistic rewrites, or speculative content beyond the prompt.
- **Ask Before Speculating**: If context, links, or facts are ambiguous or unverified, state the ambiguity and ask for clarification rather than generating plausible-sounding text.
```

---

## 3. Require Explicit Review for Agent Changes

Most agentic IDEs expose three permission levers in their agent settings (separate from VS Code's text-editor `settings.json`):

1. **File Modifications**: Choose between automatic workspace edits and an explicit **Approve / Deny** prompt before any file is written.
2. **Terminal / Command Execution**: Choose between sandboxed auto-execution for safe commands and manual approval before running commands.
3. **Plan / Artifact Review**: Require the agent to present a proposed plan or diff and wait for your approval before applying changes.

### Example: Antigravity Agent UI Permissions

In the Antigravity window:

1. Look at the **far left-hand sidebar** (icons for Conversations, Projects, etc.) and click **Settings** (the gear icon ⚙️) at the bottom.
2. Open **Global Permissions** → **Tool Permissions**, where you will see:
   - **File Modifications (`write_file`, `edit_file`) / File Access**: **`Allow in workspace`** *(default)* vs. **`Ask` / `Request Review`**.
   - **Terminal / Command Execution**: **`Proceed in sandbox`** *(default)* vs. **`Request review` / `Strict`**.
   - **Artifact Review Mode**: **`Asks for review`** (displays a **Proceed** button on plans/artifacts before continuing).

#### Which Setting Should You Choose?

- **If you want full veto power over every file touch**: Set file modifications / tools to **`Ask`** (or **`Request Review`**). The agent will never touch a file on disk without your explicit click.
- **If you just wanted to stop unwanted, hallucinated text while typing**: Leave these permissions on their **defaults**. Turning off autocomplete in `settings.json` (**Step 1**) and adding anti-hallucination rules to `~/.agents/AGENTS.md` (**Step 2**) solves unvetted edits without forcing an approval dialog on every chat action.
