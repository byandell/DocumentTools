---
name: volcano-plot
description: >-
  Build an interactive R volcano plot (plotly + optional limma) from a user's
  CSV, TSV, or XLSX file with a live toggle between BH-adjusted FDR q-values
  (default) and raw p-values, as a standalone HTML widget and/or a modular
  bslib Shiny app. Use when the user asks to create or explore a volcano plot
  from differential expression or omics summary data.
---

# Interactive Volcano Plot in R (`plotly`, `limma`, `bslib`)

Companion guides in `DocumentTools`: `datasci/volcano.md` (scientist workflow & $p$/$q$ guidance) and `R/visualize/volcano.md` (R `plotly`/`limma`/`bslib` blueprints).

## Steps

1. **Inspect User Data & Confirm Inputs**:
   - Accept a local `.csv`, `.tsv`/`.txt`, or `.xlsx`/`.xls` file (read via `readr::read_csv()`, `readr::read_tsv()`, or `readxl::read_excel()`).
   - Determine input mode:
     - **Mode A (Pre-computed results table)**: Confirm column names for feature ID, `log2FC`, raw `p`-value, and optional adjusted `q`-value (compute `stats::p.adjust(p, method = "BH")` if absent).
     - **Mode B (Expression/intensity matrix + sample groups)**: Fit `limma::lmFit()` → `limma::contrasts.fit()` → `limma::eBayes()` → `limma::topTable(..., number = Inf, adjust.method = "BH")`.
   - Confirm thresholds (defaults: BH FDR `q < 0.05`, `|log2FC| >= 1.0`) and deliverable type (standalone HTML, `bslib` Shiny module/app, or both).
2. **Prepare Data Safely**:
   - Filter `NA` rows in `logFC` or `p_value`, clamp `p` and `q` at `1e-300` before `-log10()` to avoid `Inf`, and keep both raw `p_value` and BH `q_value` for hover tooltips.
   - Use explicit package namespacing (`pkg::func()`), native pipes (`|>`), and safe regex filtering (`!grepl(...)`).
3. **Build Interactive Plotly Widget (`make_volcano_plotly()`)**:
   - Default view to **BH FDR (`q`-value)** on load; include Plotly `updatemenus` buttons (`method = "update"`) to toggle to **Raw `p`-value** (updating visible traces and y-axis title).
   - Use a colorblind-safe palette (e.g., `#D55E00` Up, `#0072B2` Down, `#999999` NS) and switch to `type = "scattergl"` when `nrow(df) > 10000`.
   - Export standalone HTML with `htmlwidgets::saveWidget(..., selfcontained = TRUE)` when requested.
4. **Optionally Scaffold a `bslib` Shiny Module & App**:
   - Place reusable helpers and `volcanoUI()` / `volcanoServer()` in `R/volcano_module.R` (with `roxygen2` docs), plus `volcanoApp()` or `app.R` using `bslib::page_fluid()` / `bslib::layout_sidebar()`.
   - Include `fileInput` (`.csv`, `.tsv`, `.xlsx`), `radioButtons` for BH `q` (default) vs. raw `p`, `|log2FC|` and significance cutoff controls, `plotly::plotlyOutput()`, and a CSV download button for significant hits.

## Verification

- Check R syntax cleanly (`Rscript --vanilla -e "parse(file = 'R/volcano_module.R')"`).
- Report feature counts (Up / Down / NS) under both BH `q` and raw `p` thresholds, and confirm the standalone HTML or Shiny app launches without errors.
