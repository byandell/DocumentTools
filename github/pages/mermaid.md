---
title: "Draw Mermaid Diagrams"
parent: "Publish GitHub Pages"
grand_parent: "Share via GitHub"
nav_order: 6
redirect_from:
  - /github/mermaid.html
  - /github/mermaid/
---

# Draw Mermaid Diagrams

Mermaid diagrams let you embed flowcharts, sequence diagrams, and architecture trees directly in Markdown, Quarto presentations, and R `pkgdown` websites as text that versions cleanly in Git.

- [Enabling Mermaid by Platform](#enabling-mermaid-by-platform)
- [Layout, Styling & Troubleshooting Hints](#layout-styling--troubleshooting-hints)
- [Preview Mermaid](#preview-mermaid)
- [Mermaid Diagrams in This Repository](#mermaid-diagrams-in-this-repository)
- [References](#references)

---

## Enabling Mermaid by Platform

### Jekyll / Just-the-Docs (GitHub Pages)

Enable Mermaid in the root [`_config.yml`](https://github.com/byandell/DocumentTools/blob/main/_config.yml) (see [Configure Just-the-Docs](../../AI/prompts/justthedocs.md#4-enabling-mermaid-diagrams)):

```yaml
mermaid:
  version: "11.4.1"
```

Once enabled, standard Markdown ```` ```mermaid ```` code blocks render automatically as responsive SVG diagrams. To match GitHub.com's `default` Mermaid palette instead of Just-the-Docs' light-scheme overrides, add `_includes/mermaid_config.js` containing `{ "theme": "default" }` (and optionally `%%{init: {'theme': 'default'}}%%` at the top of individual diagrams for local preview parity).

### Quarto & RevealJS Presentations

Quarto supports Mermaid natively via `{mermaid}` executable chunks (```` ```{mermaid} ````) and frontmatter theme control (e.g., `mermaid: theme: default` in [quarto/serverless.qmd](https://github.com/byandell/DocumentTools/blob/main/quarto/serverless.qmd)).

When using a custom RevealJS SCSS theme like [`quarto/custom.scss`](https://github.com/byandell/DocumentTools/blob/main/quarto/custom.scss), add four targeted rules so RevealJS code-block styles do not shrink or clip Mermaid diagrams:

1. **Exclude Mermaid from `<pre>` code-block styling**: Scope code-block borders/backgrounds to `pre:not(.mermaid)` and reset `pre.mermaid` to `width: 100%; background: transparent; border: none; box-shadow: none; padding: 0;`.
2. **Scale SVGs to the slide canvas**: Set `.mermaid svg { width: 100% !important; max-width: 100% !important; height: auto !important; max-height: 610px !important; }`.
3. **Prevent vertical text clipping**: Set `line-height: 1.25 !important; text-align: left !important;` on `.mermaid .node foreignObject div` so RevealJS's taller default line height does not push multi-line text out of Mermaid boxes.
4. **Keep subgraph titles visible**: Set `overflow: visible !important;` on `.mermaid .cluster foreignObject` and `.cluster-label foreignObject`.

### `pkgdown` R Package Sites

Because `pkgdown` builds static HTML into `docs/` and disables Jekyll (`docs/.nojekyll`), Jekyll `_config.yml` Mermaid settings have **no effect**. `pkgdown` compiles ```` ```mermaid ```` blocks in `.Rmd` vignettes into `<pre class="mermaid"><code>...</code></pre>`, which appear as plain text unless Mermaid.js is injected via `_pkgdown.yml` (see [Use `pkgdown` to Auto-Build GitHub Website](pkgdown.md#c-mermaid-diagram-rendering-in-vignettes--articles)):

```yaml
template:
  bootstrap: 5
  includes:
    in_header: |
      <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
      <style>
        pre.mermaid {
          background: transparent !important;
          border: none !important;
          box-shadow: none !important;
          text-align: center;
        }
      </style>
      <script>
        document.addEventListener("DOMContentLoaded", function() {
          document.querySelectorAll("pre.mermaid").forEach(function(el) {
            var code = el.querySelector("code");
            if (code) {
              el.textContent = code.textContent;
            }
          });
          mermaid.initialize({ startOnLoad: true });
        });
      </script>
```

---

## Layout, Styling & Troubleshooting Hints

- **Horizontal subblocks inside vertical flows**: To stack horizontal stages vertically in a `flowchart TD`, put `direction LR` inside each `subgraph` and connect **subgraph-to-subgraph** (`Dev ==> Hosting ==> Client`) rather than inner-node-to-inner-node (direct inner-node edges can cause Mermaid's dagre layout engine to collapse horizontal subgraphs back to vertical).
- **Tight bullet lists & zero line wrapping**: Browser defaults give `<ul>` a 40px left indent and tall margins. Use compact inline styling and a `%%{init}%%` block:

  ```text
  %%{init: {'themeVariables': {'fontSize': '13px'}, 'flowchart': {'nodeSpacing': 18, 'rankSpacing': 26, 'padding': 8}}}%%
  ```

  and on lists inside nodes:
  `<ul style='margin:3px 0 0;padding-left:14px;text-align:left;white-space:nowrap;'><li>...</li></ul>`
- **Match diagram shape to 16:9 slides**: Use `flowchart LR` for linear pipelines on widescreen RevealJS slides, or `flowchart TD` with wide stadium-pill decision nodes (`(["..."])`) and staggered `-->` / `--->` leaf ranks so wide decision trees do not crowd a single row.
- **When not to use Mermaid on slides**: For complex conceptual overviews or multi-part hypotheses in RevealJS, prefer responsive 2×2 callout grids (`::: {.columns}`) or `.stat-card` layouts over tall Mermaid flowcharts to prevent browser clipping and hidden-slide SVG rendering collisions (see [Quarto & Presentation Prompts](../../AI/prompts/quarto.md#prompts-and-refinements)).
- **Light-mode palette & syntax safety**: Use soft pastel fills (e.g., `#e0f2fe`, `#eef2ff`, `#fef3c7`, `#d1fae5`) with matching strokes and dark slate text (`#0f172a`). Always quote node labels containing parentheses, brackets, or colons (e.g., `id["Label (Extra Info)"]`).

---

## Preview Mermaid

The three easiest ways to preview Mermaid diagrams locally:

1. **Right in your editor (fastest for `.md` files)**
   - Install the **Markdown Preview Mermaid Support** extension (`bierner.markdown-mermaid`) in VS Code / Antigravity.
   - Open a Markdown file (such as [github/pages/serverless.md](serverless.md)) and press `Cmd + K V` / `Ctrl + K V` (side-by-side preview) or `Cmd + Shift + V` / `Ctrl + Shift + V` — Mermaid blocks render live as you edit.

2. **Exact GitHub Pages / Quarto preview (best for checking final width & styling)**
   - **Jekyll `.md` pages** (uses Mermaid v11.4.1 from [`_config.yml`](https://github.com/byandell/DocumentTools/blob/main/_config.yml)):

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

---

## Mermaid Diagrams in This Repository

All 23 Mermaid diagrams currently in this repository, organized by main folder:

| Section | Document | Diagram / Section |
| :--- | :--- | :--- |
| **Root** | [`DEVELOPER.md`](../../DEVELOPER.md) | [Architecture & Rendering Pipeline](../../DEVELOPER.md#architecture--rendering-pipeline) |
| **`datasci/`** | [`datasci/access.md`](../../datasci/access.md) | [Five-Pattern Data Access Spectrum](../../datasci/access.md#access-data) |
| **`datasci/`** | [`datasci/sovereign.md`](../../datasci/sovereign.md) | [The Tiered Sovereign Data Framework (TSDF)](../../datasci/sovereign.md#the-tiered-sovereign-data-framework-tsdf) |
| **`github/`** | [`github/pages/actions.md`](actions.md) | [Workflow Architecture](actions.md#workflow-architecture) |
| **`github/`** | [`github/pages/pkgdown.md`](pkgdown.md) | [Usage in R Markdown Vignettes (`vignettes/*.Rmd`)](pkgdown.md#usage-in-r-markdown-vignettes-vignettesrmd) |
| **`github/`** | [`github/pages/serverless.md`](serverless.md) | [Simplified Serverless Architecture Overview](serverless.md#deploy-a-serverless-interactive-website) |
| **`github/`** | [`github/pages/serverless.md`](serverless.md) | [1. High-Level Architecture: How It Works Without a Backend](serverless.md#1-high-level-architecture-how-it-works-without-a-backend) |
| **`github/`** | [`github/pages/serverless.md`](serverless.md) | [4. How the GitHub Actions Pipeline Deploys to GitHub Pages](serverless.md#4-how-the-github-actions-pipeline-deploys-to-github-pages) |
| **`github/`** | [`github/pages/serverless.md`](serverless.md) | [7. Architectural Variations Across Projects](serverless.md#7-architectural-variations-across-projects) |
| **`AI/prompts/`** | [`AI/prompts/README.md`](../../AI/prompts/README.md) | [How Prompts Connect to DocumentTools](../../AI/prompts/README.md#how-prompts-connect-to-documenttools) |
| **`AI/prompts/`** | [`AI/prompts/debouncer.md`](../../AI/prompts/debouncer.md) | [The Problem: Anatomy of the Plotly Legend Race Condition](../../AI/prompts/debouncer.md#the-problem-anatomy-of-the-plotly-legend-race-condition) |
| **`AI/prompts/`** | [`AI/prompts/debouncer.md`](../../AI/prompts/debouncer.md) | [What Actually Happened (Plotly Event Stream)](../../AI/prompts/debouncer.md#what-actually-happened-plotly-event-stream) |
| **`AI/prompts/`** | [`AI/prompts/debouncer.md`](../../AI/prompts/debouncer.md) | [The Complete Solution Architecture](../../AI/prompts/debouncer.md#the-complete-solution-architecture) |
| **`AI/prompts/`** | [`AI/prompts/justthedocs.md`](../../AI/prompts/justthedocs.md) | [4. Enabling Mermaid Diagrams](../../AI/prompts/justthedocs.md#4-enabling-mermaid-diagrams) |
| **`github/move/`** | [`github/move/links_redirects.md`](../move/links_redirects.md) | [Core Architecture: The Single Source of Truth](../move/links_redirects.md#core-architecture-the-single-source-of-truth) |
| **`github/move/`** | [`github/move/links_redirects.md`](../move/links_redirects.md) | [Preserving Legacy URLs: The Redirect Stub Repository Pattern](../move/links_redirects.md#preserving-legacy-urls-the-redirect-stub-repository-pattern) |
| **`AI/prompts/`** | [`AI/prompts/refactor.md`](../../AI/prompts/refactor.md) | [3. Phased Implementation Architecture](../../AI/prompts/refactor.md#3-phased-implementation-architecture) |
| **`quarto/`** | [`quarto/serverless.qmd`](https://github.com/byandell/DocumentTools/blob/main/quarto/serverless.qmd) | [High-Level System Architecture](https://byandell.github.io/DocumentTools/quarto/serverless.html#/high-level-system-architecture) |
| **`quarto/`** | [`quarto/serverless.qmd`](https://github.com/byandell/DocumentTools/blob/main/quarto/serverless.qmd) | [GitHub Actions Deployment Pipeline](https://byandell.github.io/DocumentTools/quarto/serverless.html#/github-actions-deployment-pipeline) |
| **`quarto/`** | [`quarto/serverless.qmd`](https://github.com/byandell/DocumentTools/blob/main/quarto/serverless.qmd) | [Choosing a Serverless Deployment Pattern](https://byandell.github.io/DocumentTools/quarto/serverless.html#/choosing-a-serverless-deployment-pattern) |
| **`shiny/`** | [`shiny/foundrShiny.md`](../../shiny/foundrShiny.md) | [High-Level Architecture & Reactivity Flow](../../shiny/foundrShiny.md#high-level-architecture--reactivity-flow) |
| **`shiny/`** | [`shiny/geyser.md`](../../shiny/geyser.md) | [Progressive Modularization Flow](../../shiny/geyser.md#progressive-modularization-flow) |
| **`shiny/`** | [`shiny/qtl2shiny.md`](../../shiny/qtl2shiny.md) | [Module Communication & Data Flow](../../shiny/qtl2shiny.md#module-communication--data-flow) |

---

## References

- [Mermaid Diagrams](https://mermaid.ai/)
- [Mermaid Live Editor](https://mermaid.live/)
- [Mermaid Viewer](https://mermaidviewer.com/)
- [MermaidJS Documentation](https://mermaid.js.org/)
- [VS Code Markdown Preview Mermaid Support](https://marketplace.visualstudio.com/items?itemName=bierner.markdown-mermaid)
