---
title: "Add Multi-Folder Workspaces to a Metarepo"
parent: "Design a GitHub Repository"
grand_parent: "Share Projects with GitHub"
nav_order: 2
redirect_from:
  - /github/workspace.html
  - /github/workspace/
---

# Add Multi-Folder Workspaces to a Metarepo

When coordinating a suite of related repositories from a [metarepo](metarepo.md) (for example, `FounderTools` coordinating `FounderData`, `foundr`, `foundrShiny`, and study repositories), you often need to inspect or edit a sibling repository while keeping the metarepo as your primary context. VS Code and Antigravity IDE support this through **multi-root workspaces**.

- [Add a Sibling Repository to Your Workspace](#add-a-sibling-repository-to-your-workspace)
- [Find Attached Repositories in Source Control](#find-attached-repositories-in-source-control)
- [Keep the Workspace Attached vs. Re-Attaching Later](#keep-the-workspace-attached-vs-re-attaching-later)
- [AI Agent Workspace Scope (Antigravity IDE)](#ai-agent-workspace-scope-antigravity-ide)
- [Quick Terminal Check Across Sibling Repos](#quick-terminal-check-across-sibling-repos)

---

## Add a Sibling Repository to Your Workspace

1. Open your primary metarepo folder (e.g., `FounderTools`).
2. In the top menu bar, choose **File → Add Folder to Workspace...**.
3. Select the sibling repository folder (e.g., `../FounderData` or `../foundr`) and click **Add**.
4. Confirm that both folders now appear as top-level roots in the **Explorer** sidebar.

Each attached folder remains an independent Git repository—staging, committing, and pushing happen separately per repo, preserving clean repository boundaries.

---

## Find Attached Repositories in Source Control

When more than one Git repository is open in the same workspace, the **Source Control** panel (`⌃⇧G` on macOS, `Ctrl+Shift+G` on Windows/Linux, or the branch icon in the left sidebar) groups repositories so you can switch between them:

1. Open the **Source Control** panel.
2. If you do not immediately see the attached repository's uncommitted changes, look at the **Source Control** header or top section for the **Repositories** list/filter icon (or click **`...` (Views and More Actions) → Repositories**) and click it to reveal and select the attached repository.
3. Click the **Refresh** icon in the Source Control header if a newly initialized repository does not appear right away.
4. Stage, commit, and push changes in each repository independently from its own section.

---

## Keep the Workspace Attached vs. Re-Attaching Later

How the attached folders behave next time you open the IDE depends on whether you save a `.code-workspace` file:

### Option A: Temporary Attachment (Re-Attach as Needed)

If you use **File → Add Folder to Workspace...** *without* saving the workspace, the IDE creates an **untitled** multi-root workspace:

- If you later re-open your metarepo via **File → Open Folder...** (selecting `FounderTools/`), it opens **only** `FounderTools`—sibling repos are **not** attached.
- To get them back, either open the untitled workspace from **File → Open Recent** (if still listed) or repeat **File → Add Folder to Workspace...**.
- This is convenient for one-off cross-repo edits when you don't want extra repos cluttering the sidebar permanently.

### Option B: Persistent Workspace (`.code-workspace` File — Recommended for Metarepos)

To keep sibling repositories attached automatically across sessions:

1. After adding the folders you want, choose **File → Save Workspace As...**.
2. Save a workspace file (for example, `FounderSuite.code-workspace`) either in the parent organization folder (`~/Documents/GitHub/byandell-sysgen/` on macOS/Linux, `%USERPROFILE%\Documents\GitHub\byandell-sysgen\` on Windows) or inside the metarepo root.
3. Next time you return to the project, open the **workspace file** via **File → Open Workspace from File...** (or **File → Open Recent**) instead of **Open Folder...**.

A `.code-workspace` file is plain JSON. Using relative paths keeps it portable across machines:

```json
{
  "folders": [
    { "path": "." },
    { "path": "../FounderData" },
    { "path": "../foundr" }
  ],
  "settings": {}
}
```

- **Swapping repos between phases**: As work moves from one sibling repo to another, right-click a folder in Explorer and choose **Remove Folder from Workspace**, or edit the `"folders"` list directly in the `.code-workspace` file.
- **Committing to GitHub vs. keeping local**:
  - Committing a `.code-workspace` file with portable relative paths (`"."`, `"../SiblingRepo"`) is convenient for a metarepo—anyone (or you on another machine) who clones the sibling repos side-by-side can open the full suite immediately. If the metarepo publishes a Just-the-Docs Jekyll site, add `- "*.code-workspace"` to `exclude:` in `_config.yml` so GitHub Pages ignores it.
  - If you prefer to keep your workspace layout local-only, add `*.code-workspace` to `.gitignore`.
- **Missing sibling folders fail gracefully**: Opening a `.code-workspace` file looks for each listed path, but missing sibling folders do not break the workspace—present folders open normally in Explorer and Source Control, while any uncloned folder simply shows a warning icon in Explorer. Opening the metarepo via **File → Open Folder...** ignores `.code-workspace` files completely.

---

## AI Agent Workspace Scope (Antigravity IDE)

- **Start conversations from the multi-root workspace**: When you open a saved `.code-workspace` file and start a new AI conversation, all folders listed in `"folders"` are active workspaces from the beginning of the chat.
- **Attaching folders mid-conversation**: Adding a folder via **File → Add Folder to Workspace...** *after* a conversation has already started updates Explorer and Source Control immediately, but the existing conversation's workspace binding remains anchored to the original folder (see [Recover Antigravity Chats](../../AI/models/gemini.md#recover-antigravity-chats) for how conversation workspace bindings work). In that case, either approve file/terminal access to the sibling folder when prompted, or start a new conversation after opening the saved `.code-workspace` file.

---

## Quick Terminal Check Across Sibling Repos

If you ever want to inspect or commit a sibling repository without changing your IDE workspace, use `git -C <path>` from any terminal:

```bash
git -C ../FounderData status -sb
git -C ../FounderData status -u --short
```

## Related Pages

- [Design a GitHub Repository](README.md) — Repository archetypes, deployment boundaries, and `.agents` conventions.
- [Metarepos & Synthetic Monorepos](metarepo.md) — Lightweight local metarepos, Polygraph, and meta-harnesses.
- [Private Repos with Public Report](private.md) — Pairing private working repos with a public metarepo.
- [Recover Antigravity Chats](../../AI/models/gemini.md#recover-antigravity-chats) — Conversation workspace bindings and recovery.
