---
title: "Present with Quarto"
parent: "Craft Prompts"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 3
redirect_from:
  - /prompts/quarto/
  - /prompts/quarto.html
  - /prompts/powerpoint.html
  - /prompts/presentation_prompts.html
---

# Present with Quarto

> **Skill Status:** `Graduated Skill` (Wave 1 → [`quarto-slides`](https://github.com/byandell/DocumentSkills/blob/main/skills/quarto-slides/SKILL.md) in `byandell/DocumentSkills`)  
> **Trigger:** When the user asks to build, revise, style, render, or export Quarto RevealJS or PowerPoint (`.pptx`) slide decks, or distill a source PDF into a staged slide deck with cropped figures.  
> **Verification:** Run `quarto render quarto/<deck>.qmd` (exit code `0`), confirm Slide 2 TOC anchors match rendered `section id` attributes, and visually inspect cropped figures / exported PDF pages.  
> **Canonical Assets:** `assets/custom.scss`, `references/deck-template.qmd`, `references/pdf-to-slides.md` (in `DocumentSkills/skills/quarto-slides/`).

This guide gathers prompts and workflows for automatically generating presentations from documentation, source PDFs, and R analysis pipelines—covering both web-based **Reveal.js** slide decks and Microsoft **PowerPoint** (`.pptx`) presentations.

- [1. Web-Based Reveal.js Presentations with Quarto](#1-web-based-revealjs-presentations-with-quarto)
  - [Prompts and Refinements](#prompts-and-refinements)
  - [Key Configurations & Structure](#key-configurations--structure)
- [2. Distilling a Source PDF into a Quarto RevealJS Deck](#2-distilling-a-source-pdf-into-a-quarto-revealjs-deck)
  - [Staged-Plan Prompt for a Local PDF](#staged-plan-prompt-for-a-local-pdf)
  - [Recommended Output Layout](#recommended-output-layout)
  - [6-Step PDF-to-Slides Workflow](#6-step-pdf-to-slides-workflow)
- [3. Automated PowerPoint Deck Generation from R Pipelines](#3-automated-powerpoint-deck-generation-from-r-pipelines)
  - [Case Study: Glucose Tolerance Test (GTT) Analysis Pipeline](#case-study-glucose-tolerance-test-gtt-analysis-pipeline)
  - [Consolidated Pipeline Instructions](#consolidated-pipeline-instructions)

---

## 1. Web-Based Reveal.js Presentations with Quarto

This workflow transforms existing documentation, PDF publications, or markdown notes into a styled, interactive Reveal.js presentation with a modern aesthetic, calibrated typography, and self-contained asset embedding.

This document can be a `meta-prompt` to turn a published paper into a
slide deck ready for a discussion group on that paper:

> Using
[Document Tools: Presentation Automation Prompts](https://byandell.github.io/DocumentTools/AI/prompts/quarto/)
develop a comprehensive quarto slide deck for `<document_url>` based on the main sections of that document.
Embed key figures using their external URLs from the document's web site with `iframe`
(see
[Document Tools: Embed Objects in GitHub Pages](https://byandell.github.io/DocumentTools/github/pages/embed/)).
Do not download any local images or assets.

### Prompts and Refinements

**Initial Generation Prompt:**

> Create a quarto slide deck from `<slide_deck>.md` (or article PDF in `data/`) in light mode and place it in folder `quarto/` as `<slide_deck>.qmd`.
>
> - Start by developing a staged outline based on the main sections.
> - Adjust slide styling to use a compact layout so that content fits neatly on each slide.
> - Do not use chalkboard features; instead embed all resources (`embed-resources: true`).
> - Calibrate inline backtick code elements so their font size matches the visual height of surrounding text.
> - Update `.gitignore` for quarto documents as needed.

**Production-Grade Refinement Directives:**

- **Typography & Back-Quoted Strings**: Calibrate inline monospace elements (`code:not(pre code)`) to `0.88em` with baseline alignment and inherited line height across paragraphs, list items, tables, and spans to match adjacent sans-serif font size without distorting vertical rhythm.
- **Figure Asset Sourcing**: Link directly to official CDN or publication URLs for high-resolution figures when available; Quarto dynamically base64-encodes them into the self-contained deck, avoiding large local binary files in version control.
- **Layout Architecture & Collision Prevention**: For complex conceptual overviews or multi-part hypotheses, use responsive 2×2 callout grids (`::: {.columns}`) or statistical cards (`.stat-card`) rather than tall SVG/Mermaid flowcharts to prevent browser clipping and hidden slide rendering collisions (see [Draw Mermaid Diagrams](../../github/pages/mermaid.md) for RevealJS Mermaid sizing and styling hints).
- **Slide Navigation & Overview**: Configure widescreen slides with progress bars, slide numbers, matrix overview mode (`O` key), `history: false` (so a single browser Back click returns to the parent page), and a clickable `←` back link in `footer:` (see [Quarto RevealJS Slide Navigation](../../quarto/README.md#quarto-revealjs-slide-navigation)).

### Key Configurations & Structure

1. **Quarto Slide Deck (`quarto/<slide_deck>.qmd`)**:
   - Web-based **Reveal.js** format with self-contained bundling:

     ```yaml
     format:
       revealjs:
         theme: [default, custom.scss]
         slide-number: true
         show-slide-number: all
         embed-resources: true
         history: false
         footer: "[← Section](../<section>/) | Document Tools"
         transition: slide
     ```

   - Structured into logical sections using background-colored slide breaks (`# Section Title {background-color="..."}`).
   - Utilizes advanced Quarto features such as column layouts (`::: {.columns}`), callout boxes, and incremental lists (`::: {.incremental}`).
   - Uses responsive 2×2 card or callout grids for multi-part hypotheses or methods to prevent SVG rendering collisions.
   - Adjusts all relative file links to match the subdirectory structure.

2. **Custom Presentation Styling ([quarto/custom.scss](https://github.com/byandell/DocumentTools/blob/main/quarto/custom.scss))**:
   - **Light-Mode Scientific Aesthetic**: Clean Slate-50 background (`#f8fafc`), Slate-900 headings (`#0f172a`), Sky-600 links/accents (`#0284c7`), and subtle slate borders (`#e2e8f0`).
   - **Modern Font Pairing**: Google Fonts pairing with `Outfit` for presentation and slide headings, and `Inter` for body copy, tables, and statistics.
   - **Back-Quoted String Calibration (Inline Code)**: Monospace fonts inherently have taller x-heights and cap-heights than proportional sans-serif fonts. Calibrate inline backtick code elements to match surrounding text:

     ```scss
     // Inline code styling (backticks) - calibrated to match adjacent text size
     code:not(pre code) {
       font-family: var(--r-code-font, ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace);
       font-size: 0.88em !important;
       background-color: #f1f5f9;
       padding: 0.06em 0.28em;
       border-radius: 4px;
       color: #0369a1;
       border: 1px solid #e2e8f0;
       vertical-align: baseline;
       line-height: inherit;
       font-weight: 500;
     }

     li code:not(pre code),
     p code:not(pre code),
     td code:not(pre code),
     th code:not(pre code),
     span code:not(pre code) {
       font-size: 0.88em !important;
     }
     ```

   - **Card & Compact Slide Utilities**: Includes `.stat-card` for KPI/metric highlights and `.compact-slide` class for high-density slides.

3. **Rendered Output, Verification & PDF Export**:
   - **Compile HTML**: Compile using `quarto render quarto/<slide_deck>.qmd` (verifying exit code `0` and clean asset embedding).
   - **Presentation Navigation**:
     - `F`: Toggle full screen
     - `O`: Toggle slide overview matrix
     - `Space` / `Arrow Keys`: Advance slides
   - **Export to PDF (Headless Chrome — 11" × 8.5" Landscape)**:

     ```bash
     # macOS
     "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
       --headless=new \
       --disable-gpu \
       --no-pdf-header-footer \
       --virtual-time-budget=10000 \
       --print-to-pdf="$(pwd)/quarto/<slide_deck>.pdf" \
       "file://$(pwd)/quarto/<slide_deck>.html?print-pdf"
     ```

     ```powershell
     # Windows (PowerShell)
     & "C:\Program Files\Google\Chrome\Application\chrome.exe" `
       --headless=new `
       --disable-gpu `
       --no-pdf-header-footer `
       --virtual-time-budget=10000 `
       --print-to-pdf="$($PWD.Path)\quarto\<slide_deck>.pdf" `
       "file:///$(($PWD.Path -replace '\\','/'))/quarto/<slide_deck>.html?print-pdf"
     ```

   - **Export to PDF (Browser Print Dialog)**:
     Open `quarto/<slide_deck>.html?print-pdf` in Chrome/Safari/Edge, press `Cmd + P` (macOS) or `Ctrl + P` (Windows/Linux), select *Save as PDF*, Layout: *Landscape*, Margins: *None*, and check *Background graphics*.

---

## 2. Distilling a Source PDF into a Quarto RevealJS Deck

When starting from a long-form PDF (such as a research paper, technical report, or monograph), add a **source extraction and figure-harvesting front end** ahead of the standard Reveal.js workflow above. All styling (`custom.scss`), Slide 2 TOC (`#outline`), `.compact-slide`/`.columns` layouts, `quarto render`, and headless Chrome export rules carry over unchanged.

### Staged-Plan Prompt for a Local PDF

> Using `https://byandell.github.io/DocumentTools/AI/prompts/quarto/` develop a comprehensive quarto slide deck for the PDF in folder `data/`. Start by developing a plan broken into stages based on the main sections of this PDF.

### Recommended Output Layout

Keep each generated deck self-contained in its own directory:

```text
<output-dir>/
├── custom.scss          # Bundled RevealJS theme from quarto-slides
├── <deck>.qmd           # Quarto RevealJS source
├── <deck>.html          # Standalone HTML (embed-resources: true)
├── <deck>.pdf           # Landscape PDF exported from RevealJS
└── images/              # Cropped high-DPI PNG figures extracted from the PDF
    ├── fig01_<slug>.png
    └── ...
```

### 6-Step PDF-to-Slides Workflow

1. **Extract Text, Outline & Figure Index**:
   Extract page-indexed text and PDF bookmarks into a temporary scratch file before drafting so all numbers, claims, and citations are grounded in the source PDF:
   - **Cross-platform CLI (Poppler)**: `pdfinfo data/<source>.pdf` and `pdftotext -layout data/<source>.pdf scratch/source_text.txt`.
   - **Large or OCR'd PDFs on macOS**: Use a lightweight Swift script with native `PDFKit` (`PDFDocument`) to dump page counts, PDF outlines, and per-page text with `=== PAGE N ===` markers without external dependencies (or Python `pypdf` / `pymupdf` cross-platform).
   - **Prioritize high-signal sections**: Table of Contents, List of Figures/Tables, Abstract/Summary, key quantitative tables, and Synthesis/Conclusions.
2. **Propose a Staged Outline Plan**:
   Break the work into stages matching the PDF's main sections before writing `<deck>.qmd`. Aim for a concise synthesis (**12–20 slides** across **4–5 top-level `# Section` dividers**) with a clickable Slide 2 `## Outline {#outline}` matching every `# Section` anchor, plus `.compact-slide`, `.columns`, `.stat-card`, compact tables, and Mermaid diagrams.
3. **Capture & Crop Key Figures into `images/`**:
   - Search page-indexed text for `Fig.` / `Figure` captions to map each figure to its exact PDF page index (accounting for front-matter page offset).
   - Render selected pages at **180–200 DPI** into a scratch directory (`pdftoppm -png -r 200 -f <N> -l <N> data/<source>.pdf scratch/page` cross-platform, or macOS `PDFKit`/`CoreGraphics` at `scale = 2.5`).
   - Check orientation (rotate sideways landscape figures 90° if needed) and crop tight bounding boxes excluding running headers, page numbers, wide margins, and printed book captions into `<output-dir>/images/fig<NN>_<slug>.png`:

     ```bash
     # macOS (native sips)
     sips --cropOffset <y> <x> --cropToHeightWidth <height> <width> \
       scratch/page-<N>.png --out <output-dir>/images/fig<NN>_<slug>.png
     ```

     ```powershell
     # Windows / Linux (ImageMagick)
     magick scratch/page-<N>.png -crop <width>x<height>+<x>+<y> +repage `
       <output-dir>/images/fig<NN>_<slug>.png
     ```

   - Visually inspect every cropped PNG to confirm no axis labels, legends, or borders were clipped.
4. **Embed Cropped Figures in Two-Column `.compact-slide` Layouts**:
   Constrain image height (`max-height: 360px` to `450px`) so figures and captions never collide with the slide footer; add `background: #ffffff;` for line-art diagrams with transparent or light backgrounds:

   ```markdown
   ## Section Slide Title {.compact-slide}

   ::: {.columns}
   ::: {.column width="52%"}
   - Concise key point 1
   - Concise key point 2
   :::
   ::: {.column width="48%"}
   ![Concise figure caption (Author Year, Fig. N).](images/fig01_example.png){style="max-height: 430px; width: 100%; object-fit: contain; border-radius: 6px; border: 1px solid #cbd5e1;"}
   :::
   :::
   ```

5. **Render Standalone HTML & Verify Anchors**:
   Copy `custom.scss` into `<output-dir>/`, run `quarto render <output-dir>/<deck>.qmd` (exit code `0`), and confirm `<deck>.html` embeds all cropped PNGs and every Slide 2 `#anchor` matches a rendered `<section id="...">`.
6. **Export to Landscape PDF & Visually Inspect**:
   Run the headless Chrome export command from Section 1 (`--headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000` so RevealJS layouts and Mermaid diagrams finish rendering before print capture), then visually inspect every PDF page for footer overlap, clipped figures/legends, or table/diagram overflow.

---

## 3. Automated PowerPoint Deck Generation from R Pipelines

This workflow automates the assembly of a Microsoft PowerPoint presentation (`.pptx`) directly from an R data analysis pipeline, embedding generated PNG figures, titles, tables of contents, and biological narrative slides.

### Case Study: Glucose Tolerance Test (GTT) Analysis Pipeline

*Date: 2026-03-19* (Updated: 2026-03-25)

**Execution Prompt Used:**

> Run the prompt and do all the steps listed in `promptsAlan.md`. Make sure all software needed is installed.

### Consolidated Pipeline Instructions

1. **Data Initialization**:
   > Analyze Glucose Tolerance Test (GTT) data from the master spreadsheet `'NDNB-25 B6 and NZO Masterdate sheet v2 R.xlsx'`.

2. **Time-Course Line Graphs (Glucose, Insulin, & Log Ratio)**:
   > Generate time-course line graphs for GTT data at 0, 15, 30, and 120 minutes vs. time. Create separate plots for:
   > - **Glucose levels**
   > - **Insulin levels**
   > - **log(Insulin / Glucose) ratio**
   >
   > Output individual figures for both the **NZO** and **B6** strains across each of the three metrics (6 plots total). Map Vehicle-treated to black dots and lines, and Compound-treated to blue dots and lines. Include standard error bars.

3. **Cross-Sectional Scatter Plot**:
   > Create a cross-sectional scatter plot mapping **change in fasting glucose** (Y-axis) against **change in body weight** (X-axis) across all mice.
   > - Color NZO strain blue and B6 strain black.
   > - Drug-treated mice as circles, vehicle-treated as squares.
   > - Add linear regression lines for each of the 4 subgroups.
   > - Calculate and display Pearson correlation coefficients (`r`) and `p-values` on the plot.

4. **File Management**:
   > Format spaces to underscores (`Hsp90_GTT.R`), and explicitly add the `.R` extension.

5. **Presentation Generation via Quarto**:
   > Use Quarto to automatically generate a PowerPoint deck (`.pptx`) embedding all of the outputted PNG figures. Ensure the presentation includes:
   > - A two-column Table of Contents slide with functional intra-document hyperlinks.
   > - A background section on Gluconeogenesis, split across multiple clean slides with academic references.

6. **Insulin Baseline Normalization**:
   > Remove time 0 insulin baseline measurements and calculate two new subgroup metrics: the `Insulin / Insulin_0` ratio and log-regression residuals (`log(Insulin) ~ log(Insulin_0)`). Plot both over time, splitting NZO and B6 strains side-by-side using `facet_wrap`. Add these plots to the PowerPoint deck.
