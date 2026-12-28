---
title: "Connect Box Drive to AI Workspaces"
parent: "AI Tools & IDEs"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 3
redirect_from:
  - /AI/gemini/box/
  - /AI/gemini/box.html
---

# Connect Box Drive to AI Workspaces

Many research teams use [Box Drive](https://box.com/drive) to store and share files.
You can connect a synced Box folder to your local AI workspace or VS Code–family IDE (such as VS Code, Antigravity IDE, Positron, Cursor, or Windsurf—see [VS Code–Family AI IDEs](IDE.md)) so that both you and your AI agent can read files directly.
However, beware that Box Drive may be slow to sync files.

- [Link Box Drive Folder to Your Workspace](#link-box-drive-folder-to-your-workspace)
- [Troubleshoot Sync Issues](#troubleshoot-sync-issues)
- [Box Web Preview Limitations (Markdown)](#box-web-preview-limitations-markdown)
- [Box References](#box-references)

## Link Box Drive Folder to Your Workspace

A Box web URL (`https://<org>.app.box.com/folder/<folder-id>`) serves an HTML page and cannot be mounted directly as a local folder. Choose the workflow below that matches how you need to access the files.

- [Option 1: Box Drive in VS Code–Family IDEs (Recommended for Local Desktop)](#option-1-box-drive-in-vs-codefamily-ides-recommended-for-local-desktop)
- [Option 2: Direct Download URL (R or GitHub Actions)](#option-2-direct-download-url-r-or-github-actions)
- [Option 3: Programmatic Access in R (`boxr`)](#option-3-programmatic-access-in-r-boxr)

### Option 1: Box Drive in VS Code–Family IDEs (Recommended for Local Desktop)

Uses the **Box Drive** desktop app:

- **macOS:** `~/Library/CloudStorage/Box-Box/`
- **Windows:** `%USERPROFILE%\Box\` (e.g., `C:\Users\<user>\Box\`)

#### Sync the Folder in Box Drive

1. Open your Box folder URL while signed in to your Box account.
2. Ensure you are a **Collaborator** on the folder (or copy it into your own Box account)—view-only shared links do not automatically sync to Box Drive.
3. Confirm it appears locally in Terminal / PowerShell:

```bash
# macOS
ls "$HOME/Library/CloudStorage/Box-Box"
```

```powershell
# Windows (PowerShell)
Get-ChildItem "$env:USERPROFILE\Box"
```

#### Add the Folder to Your IDE Workspace

1. In your IDE (VS Code, Antigravity IDE, Positron, Cursor, etc.), select **File → Add Folder to Workspace...**
2. Navigate to your Box Drive folder:
   - **macOS:** Press `Cmd + Shift + G` and enter `~/Library/CloudStorage/Box-Box`.
   - **Windows:** Enter `%USERPROFILE%\Box` in the address bar.
3. Select the synced folder (e.g., `<Box-Folder>`) and click **Add**. Your IDE and AI agent can now read files directly from Box Drive alongside your repository.

#### (Optional) Symlink `data` for Scripts

To let local scripts and reports read directly from Box Drive without changing file paths:

```bash
# macOS
mv <project>/data <project>/data_local_backup
ln -s "$HOME/Library/CloudStorage/Box-Box/<Path/To/Box-Folder>" <project>/data
ls -la <project>/data
```

```powershell
# Windows (PowerShell — requires Developer Mode enabled or Run as Administrator)
Rename-Item <project>\data data_local_backup
New-Item -ItemType SymbolicLink -Path <project>\data -Target "$env:USERPROFILE\Box\<Path\To\Box-Folder>"
Get-ChildItem <project>\data
```

If `data/` is listed in `.gitignore`, Git ignores the symlink and all files inside it.

---

### Option 2: Direct Download URL (R or GitHub Actions)

For automated downloads of a specific file (without Box Drive):

1. In the Box web UI, open the target file (e.g., `<filename>.tsv`).
2. Select **Share → Enable Shared Link → Link Settings → Direct Link** (`https://<org>.app.box.com/shared/static/<token>.tsv`).
3. Store the URL in an environment variable or GitHub Repository secret (`BOX_DATA_URL`) and access it via:
   - **R:** `readr::read_tsv(Sys.getenv("BOX_DATA_URL"))`
   - **GitHub Actions:** `curl -fsSL "$BOX_DATA_URL" -o <project>/data/<filename>.tsv`

---

### Option 3: Programmatic Access in R (`boxr`)

To access private Box folders directly from R using the folder ID (`<folder-id>`):

```r
# install.packages("boxr")
boxr::box_auth()
boxr::box_ls(dir_id = "<folder-id>")
```

To sync an entire Box folder into a local directory:

```r
boxr::box_fetch(dir_id = "<folder-id>", local_dir = "<project>/data")
```

---

## Troubleshoot Sync Issues

If recent changes on Box are not appearing locally, check the following:

### Confirm Your Local Directory Is a Symlink (Not a Static Copy)

- **macOS:** Run `ls -la <project>`. A symlink displays as `data -> /Users/<user>/Library/CloudStorage/Box-Box/...`.
- **Windows (PowerShell):** Run `Get-Item <project>\data | Select-Object Name, LinkType, Target`. A symlink reports `LinkType: SymbolicLink`.

If `data` is a regular directory rather than a symlink, it holds a static local copy and will not receive updates from Box until you symlink it (Option 1, Step 3) or re-download the files.

### Refresh a Stalled Box Drive Folder

Box Drive can stall when an SSO session expires or its local metadata cache becomes stale. Try these steps in order:

1. **Check the Box status icon** (macOS menu bar or Windows system tray): Confirm you are still signed in (institutional SSO sessions expire periodically and silently pause sync) and check for **Error Updating an Item** or a paused status.
2. **Force a folder refresh**: Open the folder in **Finder** (macOS) or **File Explorer** (Windows), right-click it, and choose **Make Available Offline** (or, if already offline, toggle **Make Available Online Only** and reopen the files) to force Box Drive to re-fetch metadata and contents.
3. **Restart Box Drive**: Click the **Box icon** in the menu bar / system tray → **Gear icon → Quit** (or **Exit**), then reopen **Box** from Applications (macOS) or the Start Menu (Windows).
4. **Reset the Box Drive cache** *(for stubborn sync issues)*: First confirm you have no unsynced local edits you need to keep, then click **Box icon → Gear icon → Log Out** (this clears the local cache without deleting cloud files) and sign back in.
5. **Verify permissions in the Box web UI**: Confirm you are still listed as a **Collaborator** on the folder and that the folder was not moved or renamed.

### Bypass Box Drive for Guaranteed Fresh Files

When you need up-to-date files immediately and Box Drive is lagging:

- **Manual download**: Download the updated files from the Box web UI directly into `<project>/data/`.
- **Programmatic sync**: Use `boxr::box_fetch()` (Option 3) or a Direct Link (Option 2), which query Box's servers directly and avoid Box Drive caching.

---

## Box Web Preview Limitations (Markdown)

Box's web Markdown preview renders each file in isolation by file ID, so it has two common limitations compared with local editors (VS Code, Antigravity, Positron) or GitHub:

- **Relative images do not render:** Links such as `![alt](figure.png)` cannot resolve sibling files in the same Box folder, and standard Box file/shared links return an HTML viewer page rather than raw image bytes.
- **LaTeX math is not rendered:** Inline and display math (`$...$`, `$$...$$`) appear as raw text.

**Workarounds for sharing on Box:** Export a **PDF** or **Word (`.docx`)** via Quarto/Pandoc (which embeds figures and rendered math), paste figures into a **Box Note**, or publish rendered HTML via GitHub Pages.

---

## Box References

- [Box Drive](https://box.com/drive)
- [Connect Box (Google Cloud)](https://cloud.google.com/gemini-enterprise/docs/connect-box) (Gemini Enterprise connector)
