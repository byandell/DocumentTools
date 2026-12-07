---
name: r-workflow-package
description: >-
  Refactor a monolithic R analysis script into a modular R package structure
  with roxygen2-documented functions, S3 methods, an entry script, and an
  optional interactive Quarto/Shiny exploration document. Use when the user
  asks to package or modularize an R analysis workflow.
---

# Refactor R Workflow into a Modular R Package

Companion guide: `prompts/workflow.md` in `DocumentTools`.

## Steps

1. **Confirm Inputs**:
   - Identify `[workflow]` (analysis name) and `[basename]` (source script `[basename].R`).
   - Read `[basename].R` end-to-end to map data inputs, processing steps, shared constants, and file outputs.
2. **Extract Modular Functions (`R/[basename].R`)**:
   - Move logical units (data cleaning, analysis, plotting) into `R/[basename].R`.
   - Document every function with `roxygen2` (`@param`, `@return`, `@export`).
   - Use native R pipes (`|>`) and explicit namespacing (`dplyr::mutate()`, `ggplot2::ggplot()`).
   - Use safe vector subsetting (`!grepl(...)` or `grep(..., invert = TRUE)` — never `!grep(...)`).
   - Centralize shared constants in `R/common.R` if not already present.
3. **Return Structured S3 Objects**:
   - Return an S3 object of class `[basename]_analysis` from the main run function, with `print`, `summary`, and `plot` methods in `R/[basename].R`.
   - Keep side-effect file writes (`write.csv`, `ggsave`) out of library functions and inside the entry script.
4. **Create Entry Script & Optional Explorer**:
   - Create `inst/scripts/analyze_[basename].R` to handle paths, call `R/` functions, and save deliverables (CSV/PDF/PNG).
   - If requested, create `inst/scripts/explore_[basename].qmd` (`server: shiny`, `::: {.panel-tabset}` for Summary, Tables, Plots) reading pre-calculated outputs.

## Verification

- Run `devtools::document()` and `devtools::check()` (or `devtools::load_all()` + tests), fixing any warnings or namespace issues.
- Ask the user before running `inst/scripts/analyze_[basename].R` on real datasets.
