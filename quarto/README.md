---
title: "Quarto Documents"
parent: "Document Tools"
has_children: true
nav_order: 9
permalink: /quarto/
---

# Quarto Documents

[Markdown](https://quarto.org/docs/authoring/markdown-basics.html)
is a simple-to-learn way to format documents with sections, tables,
hot links and more.
[Quarto](https://quarto.org/) extends Markdown
as a scientific and technical publishing system.
It accomodates blocks of code in multiple languages as well
as math and citations.
([Rmarkdown](https://rmarkdown.rstudio.com/), a predecessor to Quarto,
is still widely used.)
Markdown and Quarto documents can be rendered as HTML, PDF, Word
and other formats.
Quarto is used for reports, slides (see below), books, and websites.
See [Quarto Guide](https://quarto.org/docs/guide/)
and [Quarto Gallery](https://quarto.org/docs/gallery/)
for a range of examples and demos.

- [Slides using Quarto](#slides-using-quarto)
- [Quarto RevealJS Slide Navigation](#quarto-revealjs-slide-navigation)
- [Quarto References](#quarto-references)
- Additional Pages
  - [Quarto & Presentation Prompts](../AI/prompts/quarto.md)
  - [Preview HTML](preview.md)
  - [Draw Mermaid Diagrams](../github/pages/mermaid.md)

## Slides using Quarto

- [R Language](./R.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/R.qmd))
- [Python Language](./python.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/python.qmd))
- [Share Projects with GitHub](./github.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/github.qmd))
  - [Deploy a Serverless Interactive Website](./serverless.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/serverless.qmd))
- [Environmental Systems](./envsys.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/envsys.qmd))
- [Data Sciences](./datasci.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/datasci.qmd))
- [Modular Shiny Applications](./ShinyApps.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/ShinyApps.qmd))
- [AI (Artificial Intelligence)](./AI.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/AI.qmd))
  - [Craft Prompts](./prompts.html) ([source](https://github.com/byandell/DocumentTools/blob/main/quarto/prompts.qmd))
- [Geyser Shiny Examples](https://byandell.github.io/geyser)

## Quarto RevealJS Slide Navigation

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
- **Returning to the parent page**: Click the `←` back link in the slide footer, or press the browser's Back button once (`history: false` keeps slide changes from piling up in browser history).
- **On-screen arrows**: Hidden by default on desktop (`controlsAuto: true`), and shown automatically on touch devices or when embedded in an `<iframe>`.

## Quarto References

- [Quarto](https://quarto.org/)
  - [Quarto Guide](https://quarto.org/docs/guide/)
  - [Get Started](https://quarto.org/docs/get-started/)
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
  - [Reveal Themes](https://quarto.org/docs/presentations/revealjs/themes.html) — built-in themes and customizing slides with SCSS variables (like [`custom.scss`](custom.scss)).
  - [Advanced Reveal](https://quarto.org/docs/presentations/revealjs/advanced.html) — auto-animate, transitions, fragments, layout helpers (`.r-stretch`, `.r-fit-text`), and sizing.
  - [RevealJS YAML Options Reference](https://quarto.org/docs/reference/formats/revealjs.html) — complete list of `format: revealjs:` configuration keys (`controls`, `scrollable`, `margin`, `width`, `height`, `embed-resources`, etc.).
  - [Slidecrafting (Emil Hvitfeldt)](https://slidecrafting-book.com/) — practical book on designing functional, readable Quarto RevealJS decks (theming, SCSS, layout, interactivity, and extensions), with companion [workshop materials on GitHub](https://github.com/EmilHvitfeldt/workshop-slidecrafting).
- [my quarto repo](https://github.com/byandell/quarto)
- [quarto examples in geyser repo](https://github.com/byandell/geyser/tree/main/inst/connect_modules/quarto)
- [Plotly Legend Debouncer & Iframe Embedding](../AI/prompts/debouncer.md) (Cross-repo case study)
