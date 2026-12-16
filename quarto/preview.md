---
title: "Preview HTML"
parent: "Quarto Documents"
nav_order: 1
redirect_from:
  - /quarto/preview.html
---

# Preview HTML

## Ways to Preview HTML

There are three main ways to preview an HTML file `[file_name].html` in an AI IDE such as Antigravity:

1. **Antigravity Browser (Agent-driven)**
   - Ask in chat (or use `/browser`) to start a local server and open the page in the Antigravity browser window—for example: *"Serve `[file_name].html` on localhost and open it in the browser."*
   - For Quarto documents (`.qmd`), you can also run `quarto preview` in the terminal and open the resulting `localhost` URL in the browser.

2. **Side-by-side in the IDE with the Live Preview extension**
   - Open the Extensions panel (`Cmd+Shift+X` on macOS / `Ctrl+Shift+X` on Windows/Linux), search for and install **Live Preview**.
   - Right-click `[file_name].html` in the Explorer (or click the preview icon in the editor title bar) and select **Show Preview** to render it in an editor tab with auto-reload.

3. **Built-in Simple Browser (no extension needed)**
   - Start a local server in the integrated terminal (e.g., `python3 -m http.server 8000` or `quarto preview`).
   - Open the Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`), run **Simple Browser: Show**, and enter the local URL (e.g., `http://localhost:8000/[file_name].html`).

## Common Reasons Preview May Not Work

A few common reasons this happens and how to check:

1. **Try the Command Palette first**
   - With `[file_name].html` active, press `Cmd+Shift+P` / `Ctrl+Shift+P` and type `Live Preview` (or `Preview`) to see the exact commands the extension registered (e.g., **Live Preview: Show Preview** or **Live Preview: Start Server**).
   - If no commands appear, run **Developer: Reload Window** from the Command Palette so the newly installed extension activates.

2. **Check the top-right editor toolbar & which extension was installed**
   - In Extensions (`Cmd+Shift+X` / `Ctrl+Shift+X`), check the extension's publisher/README—there are several similarly named extensions on Open VSX:
     - **Live Preview** (`ms-vscode.live-server`, Microsoft) adds a **Show Preview** icon (a page with a magnifying glass) in the **top-right corner of the editor tab bar** when an `.html` file is open.
     - **Live Server** / **Five Server** instead adds a **Go Live** button in the **bottom-right status bar** (and opens in your system browser rather than an editor pane).
   - Also check the **bottom-right status bar** to make sure `[file_name].html` is recognized as `HTML` (some preview extensions only activate when the file's language mode is `HTML`).

3. **Quick built-in alternative (no extension needed)**
   - In the integrated terminal, run:

     ```bash
     python3 -m http.server 8000
     ```

   - Press `Cmd+Shift+P` / `Ctrl+Shift+P` → **Simple Browser: Show** → enter `http://localhost:8000/[file_name].html`.
