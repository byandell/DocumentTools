---
title: "Draw Mermaid Diagrams"
parent: "Publish GitHub Pages"
grand_parent: "Share Projects with GitHub"
nav_order: 6
---  

# Draw Mermaid Diagrams

Mermaid diagrams are an easy way to embed diagrams in markdown,
Quarto presentations and web pages.

## Preview Mermaid

The three easiest ways to preview Mermaid diagrams locally:

1. **Right in your editor (fastest for `.md` files)**
   - Install the **Markdown Preview Mermaid Support** extension (`bierner.markdown-mermaid`) in VS Code / Antigravity.
   - Open [github/serverless.md](file:///Users/brianyandell/Documents/GitHub/DocumentTools/github/serverless.md) and press `Cmd + K V` (side-by-side preview) or `Cmd + Shift + V` — Mermaid blocks render live as you edit.

2. **Exact GitHub Pages / Quarto preview (best for checking final width & styling)**
   - **Jekyll `.md` pages** (uses Mermaid v10.9.1 from [_config.yml](file:///Users/brianyandell/Documents/GitHub/DocumentTools/_config.yml)):

     ```bash
     bundle exec jekyll serve
     ```

     Open `http://localhost:4000/DocumentTools/github/serverless.html` in your browser.
   - **Quarto `.qmd` slides**:

     ```bash
     quarto preview quarto/serverless.qmd
     ```

     Opens a live-reloading browser tab with the exact RevealJS layout.

3. **Zero-install web sandbox**
   - Paste any Mermaid block into [mermaid.live](https://mermaid.live) for instant rendering, zoom/pan, and SVG/PNG export.

## References

- [Mermaid Diagrams](https://mermaid.ai/)
- [Mermaid Live Editor](https://mermaid.live/)
- [Mermaid Viewer](https://mermaidviewer.com/)
- [MermaidJS Documentation](https://mermaid.js.org/)
- [VS Code Markdown Preview Mermaid Support](https://marketplace.visualstudio.com/items?itemName=bierner.markdown-mermaid)
