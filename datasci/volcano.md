---
title: "Volcano Plots"
parent: "Data Sciences"
nav_order: 8
math: mathjax
---

# Volcano Plots

A concise, scientist-focused guide to interpreting volcano plots and generating interactive ones from local `CSV`, `TSV`, or `XLSX` files—with live switching between **Benjamini–Hochberg (BH) FDR $q$-values** and **raw $p$-values**.

- **Executable AI skill**: [`.agents/skills/volcano-plot/SKILL.md`](https://github.com/byandell/DocumentTools/blob/main/.agents/skills/volcano-plot/SKILL.md) (see [DocumentTools Companion Skills](../AI/skills/companion.md))
- **R implementation (`plotly`, `limma`, `bslib` Shiny)**: [Interactive Volcano Plots in R](../R/visualize/volcano.md)

- [How Scientists Use This (Skill Workflow)](#how-scientists-use-this-skill-workflow)
- [Data Expectations (CSV, TSV, XLSX)](#data-expectations-csv-tsv-xlsx)
- [Raw p-Values vs. BH-Adjusted (FDR) q-Values](#raw-p-values-vs-bh-adjusted-fdr-q-values)
- [Design Defaults for Readable Volcano Plots](#design-defaults-for-readable-volcano-plots)
- [Original Prompt](#original-prompt)
- [Volcano References](#volcano-references)

---

## How Scientists Use This (Skill Workflow)

With the `volcano-plot` skill attached in Antigravity IDE (see [How to Attach Companion Skills](../AI/skills/companion.md#how-to-attach-and-employ-these-skills-in-antigravity-ide)), point your AI assistant at your data file and describe the contrast and outputs you want:

> "Use the `volcano-plot` skill on `data/de_results.xlsx` (sheet `Treatment_vs_Control`). Columns are `gene_symbol`, `log2FoldChange`, and `pvalue`. Default to BH FDR $q < 0.05$ with $|\log_2\text{FC}| \ge 1$, include a toggle to raw $p$-values, and save both a standalone HTML plot and a `bslib` Shiny module app."

What the skill produces (using the R blueprints in [Interactive Volcano Plots in R](../R/visualize/volcano.md)):

1. **Standalone interactive HTML plot** (`plotly` + `htmlwidgets::saveWidget()`), shareable by email or GitHub Pages with no server needed, with a built-in button to switch between BH $q$-values and raw $p$-values.
2. **Optional `bslib` Shiny module & app** (`volcanoUI()` / `volcanoServer()` / `volcanoApp()`) for uploading `CSV`/`TSV`/`XLSX` files, adjusting $|\log_2\text{FC}|$ and significance cutoffs live, and downloading significant hits.
3. **Summary hit counts** (Up / Down / Not Significant) under both BH $q$-value and raw $p$-value thresholds.

---

## Data Expectations (CSV, TSV, XLSX)

The workflow accepts `.csv`, `.tsv`/`.txt`, or `.xlsx`/`.xls` files in two modes:

- **Mode A — Pre-computed results table**: One row per feature (gene, protein, metabolite) with a feature identifier, effect size (`log2FC`), and raw $p$-value. If an adjusted $q$-value column is not present, the skill computes Benjamini–Hochberg FDR automatically (`stats::p.adjust(..., method = "BH")`).
- **Mode B — Raw expression / intensity matrix + sample groups**: A numeric feature-by-sample table plus group labels and a contrast (e.g., `Treatment - Control`), analyzed with `limma` empirical Bayes moderation (`lmFit()` → `contrasts.fit()` → `eBayes()` → `topTable(..., adjust.method = "BH")`).

See [Interactive Volcano Plots in R](../R/visualize/volcano.md#input-data-formats-csv-tsv-xlsx) for the R reader and `limma` functions.

---

## Raw p-Values vs. BH-Adjusted (FDR) q-Values

Volcano plots pair **effect magnitude** ($\log_2\text{FC}$ on the x-axis) with **statistical evidence** ($-\log_{10}(\text{metric})$ on the y-axis). For broader statistical context on multiple testing, see [Significance and Importance — Multiple Testing](signif.md#multiple-testing).

| Metric | What It Controls | When Scientists Use It | Trade-Off in a Volcano Plot |
| :--- | :--- | :--- | :--- |
| **BH-adjusted $q$-value (FDR)** *(Default)* | Expected proportion of false positives among called features (`adj.P.Val` in `limma`, `p.adjust(..., "BH")`) | Primary reporting of significant hits across hundreds or thousands of features | Step-function ties can flatten vertical spread in the top tail |
| **Raw $p$-value** | Per-feature Type I error rate (unadjusted) | Diagnostics, hypothesis generation, or inspecting full vertical separation | At $\alpha = 0.05$ across 10,000 tests, ~500 null features appear "significant" by chance |

**Recommended practice**: Open the interactive plot on **BH FDR $q$-values** by default so highlighted hits reflect multiple-testing control, and provide a one-click switch to **Raw $p$-values** to inspect dispersion and borderline candidates. Always display **both** raw $p$ and BH $q$ in the hover tooltip.

---

## Design Defaults for Readable Volcano Plots

- **Colorblind-safe palette**: Use vermilion/blue/grey (`#D55E00` Up, `#0072B2` Down, `#999999` NS) rather than red/green (see [Color Blind Safe Palettes](README.md#color-blind-safe-palettes)).
- **Zero-value clamping**: Clamp $p = 0$ or $q = 0$ to a finite floor (e.g., `1e-300`) before taking $-\log_{10}$ so extreme hits are not silently dropped as `Inf`.
- **Large feature sets**: Switch Plotly traces from `scatter` to WebGL (`scattergl`) above ~10,000 features to keep pan/zoom responsive.
- **Static publication alternative**: When you need print-ready static figures with repelled text labels rather than HTML interactivity, Bioconductor's `EnhancedVolcano` is a strong complement.

---

## Original Prompt

> "I want to create a markdown file `datasci/volcano.md` that will serve multiple purposes: 1) it can be turned into a skill to craft an interactive volcano plot in R (probably using plotyly and limma packages); 2) it is well documented and concise, not repeating what is found on other websites easily found in a web search; 3) has those web references in a section at end "Volcano References"; 4) is written for scientists who want to use such a skill. It should pay some attention to individual p-values vs BH-adjusted (FDR) q-values (maybe with an option to switch between). It should also be able to take user's data file (CSV,TSV,XLSX). Develop a plan and make sure to incorporate this prompt into the markdown file."

---

## Volcano References

- **Interactive R Plotting (`plotly`)**
  - [Plotly for R Documentation](https://plotly.com/r/)
  - [Interactive Web-Based Data Visualization with R, plotly, and shiny (Carson Sievert)](https://plotly-r.com/)
  - [R package `plotly` on CRAN](https://cran.r-project.org/package=plotly)
- **Differential Analysis & Bioconductor Volcano Tools**
  - [Bioconductor `limma` Package (`lmFit`, `eBayes`, `topTable`, `volcanoplot`)](https://bioconductor.org/packages/limma/)
  - [Bioconductor `EnhancedVolcano` Package](https://bioconductor.org/packages/EnhancedVolcano/) *(static publication-ready alternative)*
- **False Discovery Rate & Multiple Testing**
  - Benjamini Y, Hochberg Y (1995). Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. [DOI:10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
- **Related `DocumentTools` Pages**
  - [Interactive Volcano Plots in R (R/Plotly/`limma`/`bslib` Blueprints)](../R/visualize/volcano.md)
  - [Significance and Importance — Multiple Testing](signif.md#multiple-testing)
  - [Color Blind Safe Palettes](README.md#color-blind-safe-palettes)
  - [Create and Use AI Skills](../AI/skills/README.md) & [DocumentTools Companion Skills](../AI/skills/companion.md)
  - [Shiny Apps](../shiny/README.md)
