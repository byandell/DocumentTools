---
title: "Quarto"
parent: "Document Tools"
has_children: true
nav_order: 9
permalink: /quarto/
---

# Quarto Slides & References

- [Slides](#slides)
- [Quarto RealJS Slide Navigation](#quarto-realjs-slide-navigation)
- [Quarto References](#quarto-references)
- Additional Pages
  - [Preview HTML in AI IDE](previewHTML.md)
  - [Draw Mermaid Diagrams](../github/mermaid.md)

## Slides

- [R Language](./R.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/R.qmd))
- [Python Language](./python.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/python.qmd))
- [Share Projects with GitHub](./github.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/github.qmd))
  - [Deploy a Serverless Interactive Website](./serverless.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/serverless.qmd))
- [Environmental Systems](./envsys.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/envsys.qmd))
- [Data Sciences](./datasci.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/datasci.qmd))
- [Modular Shiny Applications](./ShinyApps.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/ShinyApps.qmd))
- [AI (Artificial Intelligence)](./AI.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/AI.qmd))
  - [AI Prompt Examples](./prompts.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/prompts.qmd))
- [Geyser Shiny Examples](https://byandell.github.io/geyser)
- [Quarto Narrative](./narrative.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/narrative.md))

## Quarto RealJS Slide Navigation

These slide decks use Quarto's [RevealJS](https://revealjs.com/)
linear presentation mode with slide menu enabled.
See navigation summary below and in references.

### Keyboard Navigation

| Key(s) | Action |
| :--- | :--- |
| `→` / `↓` / `Space` / `PageDown` / `N` | Next slide (or next incremental bullet) |
| `←` / `↑` / `Shift + Space` / `PageUp` / `P` | Previous slide |
| `Home` / `Shift + ←` | Jump to first slide |
| `End` / `Shift + →` | Jump to last slide |
| `G` | **Jump to slide** by number (type slide number + `Enter`) |
| `O` or `Esc` | Toggle **Slide Overview** (thumbnail grid of all slides) |
| `M` | Open/close the **Slide Menu** (table of contents & tools) |
| `F` | Toggle **Fullscreen** (`Esc` exits) |
| `S` | Open **Speaker View** (notes, timer, next-slide preview) |
| `R` | Toggle **Scroll View** (vertical scrolling through all slides) |
| `E` | Toggle **PDF Export** layout (then use browser Print → Save as PDF) |
| `B` or `.` | **Pause / blackout** screen |
| `?` | Show the built-in **Keyboard Help** overlay |

### Mouse, Touch & On-Screen Controls

- **Slide Menu button (`☰`, bottom-left)**: Opens the slide outline to jump directly to any section/slide, plus a **Tools** tab with clickable buttons for Fullscreen, Speaker View, Overview, PDF Export, Scroll View, and Keyboard Help.
- **Progress bar (bottom edge)**: Click anywhere along the bar to jump proportionally through the deck.
- **Swipe (touch/trackpad)**: Swipe left/right to move between slides (`touch: true`).
- **Scroll (`serverless.html`)**: Slides with tall content can be scrolled vertically (`scrollable: true`).
- **On-screen arrows**: Hidden by default on desktop (`controlsAuto: true`), and shown automatically on touch devices or when embedded in an `<iframe>`.

## Quarto References

- [Quarto](https://quarto.org/)
  - [Get Started](https://quarto.org/docs/get-started/)
  - [Quarto offers a range of features and project organization tools](https://quarto.org/docs/get-started/)
  - [Quarto presentations (including PowerPoint)](https://quarto.org/docs/presentations/)
  - Quarto [books](https://quarto.org/docs/books/) &
[websites](https://quarto.org/docs/websites/) &
[reference](https://quarto.org/docs/reference/)
  - [Quarto guide](https://quarto.org/docs/guide/)
    - Computations: [Python](https://quarto.org/docs/computations/python) & [R](https://quarto.org/docs/computations/r/)
    - Tools: [JupyterLab](https://quarto.org/docs/tools/jupyter-lab.html) & [RStudio](https://quarto.org/docs/tools/rstudio.html) & [VS Code](https://quarto.org/docs/tools/vscode)
- [RevealJS](https://revealjs.com/)
  - [Quarto RevealJS Overview](https://quarto.org/docs/presentations/revealjs/) — core syntax, columns, incremental lists, footers, and speaker notes.
  - [Presenting Slides](https://quarto.org/docs/presentations/revealjs/presenting.html) — navigation menu, keyboard shortcuts, jump-to-slide, speaker view, scroll view, overview mode, and PDF export.
  - [Reveal Themes](https://quarto.org/docs/presentations/revealjs/themes.html) — built-in themes and customizing slides with SCSS variables (like [quarto/custom.scss](file:///Users/brianyandell/Documents/GitHub/DocumentTools/quarto/custom.scss)).
  - [Advanced Reveal](https://quarto.org/docs/presentations/revealjs/advanced.html) — auto-animate, transitions, fragments, layout helpers (`.r-stretch`, `.r-fit-text`), and sizing.
  - [RevealJS YAML Options Reference](https://quarto.org/docs/reference/formats/revealjs.html) — complete list of `format: revealjs:` configuration keys (`controls`, `scrollable`, `margin`, `width`, `height`, `embed-resources`, etc.).
  - [Slidecrafting (Emil Hvitfeldt)](https://slidecrafting-book.com/) — practical book on designing functional, readable Quarto RevealJS decks (theming, SCSS, layout, interactivity, and extensions), with companion [workshop materials on GitHub](https://github.com/EmilHvitfeldt/workshop-slidecrafting).
- [my quarto repo](https://github.com/byandell/quarto)
- [quarto examples in geyser repo](https://github.com/byandell/geyser/tree/main/inst/connect_modules/quarto)
- [Plotly Legend Debouncer & Iframe Embedding](../prompts/debouncer.md) (Cross-repo case study)
