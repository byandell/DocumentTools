---
title: "Nested and Repeated-Measures Designs"
parent: "Data Sciences"
nav_order: 2
---

# Nested and Repeated-Measures Designs

A concise training guide for researchers using linear mixed-effects models (LMMs)—also called multilevel models (MLMs) or hierarchical linear models—with AI coding assistants (such as Gemini) to design, implement, visualize, and report nested and repeated-measures biological experiments.

- [1. Experimental Design Primer](#1-experimental-design-primer)
- [2. Core Modeling Approaches & Blueprint](#2-core-modeling-approaches--blueprint)
- [3. Visualizing Nested Data with Block Variation Removed (BLUP SuperPlots)](#3-visualizing-nested-data-with-block-variation-removed-blup-superplots)
- [4. Generic Manuscript Methods Template](#4-generic-manuscript-methods-template)
- [5. Using AI Assistants (Gemini) for Nested Designs](#5-using-ai-assistants-gemini-for-nested-designs)
- [6. Reusable AI Prompt Templates](#6-reusable-ai-prompt-templates)
- [7. References](#7-references)

---

## 1. Experimental Design Primer

### Why Standard Regression and Basic ANOVA Struggle

Standard linear regression and one-way ANOVA assume independent errors, which fails when observations are clustered or repeated—producing misleading standard errors and $p$-values:

- **Repeated measures:** Multiple observations come from the same unit (animal, person, islet, or plot), creating within-unit correlation. Traditional repeated-measures ANOVA also requires strict sphericity / compound symmetry and struggles with unbalanced or missing time points.
- **Nested designs:** Subgroups belong strictly to one level of a higher factor rather than crossing all levels (e.g., students nested in classrooms, islets nested in mice, leaves on branches on trees).
- **Combined designs:** Many experiments combine both—units nested within random blocks or treatments and measured repeatedly across conditions or time (split-plot / mixed-factor designs).

### Experimental Unit of Replication vs. Subsampling

- **Experimental unit of replication:** The smallest physical entity to which treatment is independently randomized. When units (e.g., isolated cells or islets) from each `<block>` (e.g., animal or donor) are independently randomized to `<treatment>`, **`<unit>` is the experimental unit** (not subsampling) and `<block>` is a random blocking factor.
- **Subsampling (pseudoreplication):** Multiple technical readings taken on the *same* treated unit without independent randomization; treating subsamples as independent experimental units inflates degrees of freedom and yields anti-conservative $p$-values.

### Two Common Nested Designs

| Design Type | Structure | Typical Fixed Effects | Typical Random Effects (`nlme`) |
| :--- | :--- | :--- | :--- |
| **Simple GRCBD** (Generalized Randomized Complete Block Design) | Multiple `<unit>`s per `<block>` randomly assigned to `<treatment>`; **one** measurement per `<unit>`. | `y ~ treatment` | `random = ~ 1 \| block` |
| **Split-Plot / Repeated-Measures GRCBD** | Same `<unit>`-within-`<block>` randomization, with **multiple sequential `<condition>`s** (doses, timepoints, drugs) measured on every `<unit>`. | `y ~ treatment * condition` | `random = ~ 1 \| block / unit` |

---

## 2. Core Modeling Approaches & Blueprint

### Choosing an Analytical Framework

- **Linear Mixed-Effects / Multilevel Models (LMMs / MLMs):** Primary choice for continuous nested/repeated-measures outcomes. Combine fixed effects with random intercepts (and optional random slopes when supported) while handling unbalanced data, missing observations, and time-varying covariates naturally.
- **Mixed / Repeated-Measures ANOVA (with Proper Error Terms):** Viable for balanced, complete designs when sphericity holds and error terms are specified properly (between-unit treatment tested against unit-within-treatment; within-unit condition and interactions tested against unit-by-condition).
- **GLMMs & Generalized Estimating Equations (GEE):** Use **GLMMs** for non-normal outcomes (binary, counts) when unit-specific trajectories matter, or **GEE** when population-averaged effects with a working correlation structure are the primary target.

### Key Modeling Steps (`nlme::lme` via REML)

1. **Map hierarchy and factor roles:** Identify fixed vs. random factors, nested vs. crossed terms, and repeated-measures structure. Use `nlme::lmeControl(opt = "optim", maxIter = 200, msMaxIter = 200)` for reliable REML convergence.
2. **Select random effects and covariance structure:** Start with random intercepts for grouping/unit levels, add random slopes only when justified by the design and data, and select heteroscedasticity (`weights = nlme::varIdent(...)`) and within-unit autocorrelation (`correlation = nlme::corAR1(...)`) via REML likelihood-ratio tests and AIC/BIC.
3. **Pure interaction testing:** In Step 1 (`log(y) ~ treatment * condition`), `stats::anova(fit, type = "marginal")` provides Type III marginal F-tests. For the highest-order `treatment:condition` term, Type III marginal and Type I sequential F-tests are **mathematically identical**, ensuring a pure interaction test.
4. **Multiple-testing control (Benjamini–Hochberg, 1995):** When testing `<treatment>` separately across $K$ conditions within a panel, adjust raw $p$-values via `stats::p.adjust(p, method = "BH")` to control the **False Discovery Rate (FDR)**—the expected proportion of false positives among significant calls—preserving power better than Bonferroni when multiple real effects exist.
5. **Diagnostics, missingness, and sensitivity checks:** Inspect normalized residuals vs. fitted values and Normal Q-Q plots; verify denominator degrees of freedom; check for non-random missingness/dropout; and run targeted checks for `<block> × <treatment>` heterogeneity (`~ 1 | block / treatment`), batch/run nesting, two-part hurdle models for zero-inflated bounded outcomes (`stats::mantelhaen.test` + binomial `mgcv::gam` + positive-only LMM), and dose-response slope/curvature (`log10(dose)` + `I(log10_dose^2)`).

---

## 3. Visualizing Nested Data with Block Variation Removed (BLUP SuperPlots)

### Why BLUP Adjustment Beats Pooled Block-Mean Subtraction

Ad-hoc pooled centering $(y_{ijk} - \bar{y}_{i\cdot\cdot}) + \bar{y}_{\cdot\cdot\cdot}$ is pulled toward whichever treatment arm has more units in an unbalanced block. Extracting each block's estimated random intercept $\hat{u}_i$ (**Best Linear Unbiased Prediction, BLUP**) via `nlme::ranef(fit, level = 1)` corrects this:

- **Original scale:** $y^{\text{BLUP}}_{ijk} = y_{ijk} - \hat{u}_i$
- **Log scale (back-transformed to original units):** $y^{\text{BLUP}}_{ijk} = \exp(\log y_{ijk} - \hat{u}_i)$

### SuperPlot Anatomy & Interpretation

- **Layers:** Semi-transparent unit-level points (`ggbeeswarm::geom_quasirandom`) colored by `<block>` (colorblind-safe Okabe–Ito palette), larger outlined `<block>` means connected across treatments/doses, and black crossbars ± 95% CIs for LMM marginal estimates.
- **Why block means scatter around the overall bar:** Subtracting one additive baseline $\hat{u}_i$ per block aligns block midpoints without altering block-specific treatment slopes; when blocks differ in slope (`<block> × <treatment>` heterogeneity), individual block means scatter around the overall marginal mean rather than collapsing onto it.
- **Axis scaling:** Display log-analyzed panels on `scale_y_log10()` with original-unit tick labels (and `scale_x_log10()` for quantitative dose-response curves, creating a **log-log** plot in original units).

---

## 4. Generic Manuscript Methods Template

Adapt the template below by replacing bracketed terms:

> Data were analyzed using linear mixed-effects models fit by restricted maximum likelihood (REML; Harville, 1977), with `<treatment>` (`<control>` vs. `<treated>`) and—for repeated-measures panels—`<condition>` as fixed effects, `<block>` as a random block effect, `<unit>` as the experimental unit of replication nested within `<block>`, and treatment- or condition-specific residual variance (plus within-unit AR(1) autocorrelation for sequential repeated measures) where supported by REML likelihood-ratio tests. Skewed positive measurements were log-transformed prior to analysis, with estimates back-transformed to geometric means and geometric mean ratios in original units. For single-measurement panels, `<treatment>` was tested directly within `<block>`. For repeated-measures panels, data were first analyzed with an overall mixed-effects model (`<treatment> × <condition>`, with `<unit>` nested within `<block>`). Where pure `<treatment> × <condition>` interactions were significant (Type III marginal F-tests), `<treatment>` was then compared separately within each `<condition>` using a mixed model with `<block>` as a random intercept, and *p*-values were adjusted across conditions within each panel by Benjamini–Hochberg (1995). Plotted `<unit>` values are best linear unbiased predictions (BLUPs) with the estimated `<block>` effect removed and, for log-transformed panels, back-transformed to original units.

---

## 5. Using AI Assistants (Gemini) for Nested Designs

Gemini performs strongly as a **conceptual guide and code generator** for hierarchical, multilevel, and split-plot designs, though direct in-chat calculations on raw uploaded tables can be inconsistent. Effectiveness depends on using the AI to write reproducible R or Python scripts that you execute locally rather than asking it to crunch numbers in chat.

### Strengths & Caveats

- **Strengths:** Translates experimental hierarchies into R (`nlme`, `lme4`, `lmerTest`, `glmmTMB`) and Python (`statsmodels` MixedLM); distinguishes fixed vs. random effects, experimental units vs. subsampling, and nested vs. crossed factors; builds modular plotting and Quarto (`.qmd`) reporting pipelines.
- **Caveats:** Avoid direct in-chat arithmetic; explicitly specify unique vs. overlapping nesting IDs (overlapping IDs like `"Subject 1"` in every group can cause an AI to default to a crossed design); explicitly request REML and appropriate denominator degrees of freedom or covariance structures for unbalanced designs.

### Performance Breakdown & Recommended Workflow

| Task | Effectiveness | Best Practice |
| :--- | :---: | :--- |
| **Experimental Design & Planning** | High | Describe randomization and sampling hierarchy clearly before coding. |
| **Writing R / Python Scripts** | High | Request modular, namespaced scripts (`nlme`, `lme4`, `tidyverse`) and run locally. |
| **Direct File Analysis in Chat** | Moderate | Limit to quick structural audits; run all formal models via scripts. |
| **Interpreting Model Output** | High | Share empirical script output so the assistant translates variance components, F-tests, and $p$-values accurately. |

**Workflow:** (1) Map the hierarchy and randomization unit explicitly (using globally unique or scoped IDs); (2) generate reproducible R/Python scripts rather than in-chat calculations; (3) run locally, inspect diagnostics, and iterate to refine models and draft Methods/Results text.

---

## 6. Reusable AI Prompt Templates

Replace bracketed placeholders (`<block>`, `<unit>`, `<treatment>`, `<condition>`, `<response>`) with your study's variable names.

### Prompt A — Single-Measurement GRCBD

> Analyze `<dataset>` as an unbalanced Generalized Randomized Complete Block Design (GRCBD) with `<block>` as a random blocking factor and `<unit>` as the experimental unit of replication assigned to `<treatment>` (`<control>` vs. `<treated>`). Fit `nlme::lme` via REML (`<response> ~ <treatment>`, `random = ~ 1 | <block>`). Use `log(<response>)` for skewed positive outcomes, back-transforming estimates to geometric means and fold-change ratios in original units. Check treatment-specific residual variance (`varIdent`), `<block> × <treatment>` heterogeneity, nested batch/run blocks, and zero-inflation (two-part hurdle model) where applicable.

### Prompt B — Three-Step Repeated-Measures / Split-Plot GRCBD

> Analyze `<dataset>` as an unbalanced Repeated-Measures GRCBD on `log(<response>)` with sequential `<condition>`s nested within `<unit>` and `<unit>` nested within random `<block>`:
>
> 1. **Step 1 (Overall model):** Fit `log(<response>) ~ <treatment> * <condition>` (`random = ~ 1 | <block> / <unit>`), selecting condition-specific variance (`varIdent`) and within-unit serial autocorrelation (`corAR1`) via REML likelihood-ratio tests. Report a compact table of Type III marginal $F$-values and $p$-values for `Trt`, `Cond`, and the **pure `Trt:Cond` interaction**, with a brief plain-language explanation.
> 2. **Step 2 (Per-condition analysis):** When the pure `Trt:Cond` interaction is significant, fit the single-measurement GRCBD model (Prompt A) separately for each `<condition>`, applying Benjamini–Hochberg (1995) $p$-value adjustment across conditions within each panel.
> 3. **Step 3 (Dose-response curve analysis, when `<condition>` is a quantitative dose):** Analyze unit-level slopes over `log10(dose)` as a response via GRCBD LMM, verified by a one-stage joint random-slope LMM, quadratic curvature test (`I(log10_dose^2)`), and segment contrasts if non-monotonic.

### Prompt C — Block-Adjusted (BLUP) SuperPlots & Reproducible Reporting

> Visualize unit-level data in **original units** (`log-log` for quantitative dose-response profiles; `semi-log` for skewed single-condition or categorical repeated-measures panels) with individual `<block>` baseline variation removed via LMM BLUPs (`y - u_block`, or `exp(log(y) - u_block)` on the log scale) and `<block>` identified by color (Okabe–Ito palette). Compare Raw, LMM BLUP-adjusted, Unweighted block-centered, and pooled block-centered views. Export standalone vector PDFs of BLUP plots, tidy CSVs of raw and adjusted values, and a self-contained Quarto HTML/PDF report.

---

## 7. References

### Statistical Literature

- **Benjamini, Y., & Hochberg, Y. (1995).** Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. *Journal of the Royal Statistical Society: Series B (Methodological)*, 57(1), 289–300. <https://doi.org/10.1111/j.2517-6161.1995.tb02031.x>
- **Harville, D. A. (1977).** Maximum likelihood approaches to variance component estimation and to related problems. *Journal of the American Statistical Association*, 72(358), 320–338.
- **Brauer, M., & Curtin, J. J. (2018).** Linear mixed-effects models and the analysis of nonindependent data: A unified framework to analyze categorical and continuous independent variables that vary within-subjects and/or within-items. [PDF (UW–Madison)](https://psych.wisc.edu/Brauer/BrauerLab/wp-content/uploads/2014/04/Brauer-2018-Repeated-Measures.pdf)
- **PMC Article on Nested & Repeated-Measures Mixed Models:** [PMC3638804](https://pmc.ncbi.nlm.nih.gov/articles/PMC3638804/)

### Course Notes & Tutorials on Nested and Repeated-Measures Designs

- **Purdue STAT 514 Lecture Notes (Repeated Measures):** [LectureNotes23-Repeated-Measures-Rmd.html](https://www.stat.purdue.edu/~zhanghao/STAT514/Lecture_Notes/LectureNotes23-Repeated-Measures-Rmd.html)
- **Rizopoulos, D. (Erasmus MC) — Repeated Measurements (LMMs, GLMMs, GEE):** [CE08.pdf](https://www.drizopoulos.com/courses/EMC/CE08.pdf)
- **University of Lleida (UdL) — Nested & Random Effects Design Guide:** [Design of Experiments (Random/Nested)](https://www.biomodels.udl.cat/en/Learning-tools/Learning-statistics/Design-of-experiments-random/)
- **The Open Educator — Nested, Repeated-Measures & Split-Plot Designs:** [12.2 Repeated Measure Design](https://www.theopeneducator.com/doe/12-mixed-factors-design-of-experiments-nested-repeated-measure-split-plot/12-2-repeated-measure-design)
- **Laerd Statistics — Mixed ANOVA Guide:** [Mixed ANOVA](https://statistics.laerd.com/spss-tutorials/mixed-anova-using-spss-statistics.php)
- **ERIC Technical Paper on Nested/Repeated-Measures Diagnostics:** [ED277720.pdf](https://files.eric.ed.gov/fulltext/ED277720.pdf)

### Video Tutorials

- [Linear Mixed-Effects Models for Repeated Measures](https://www.youtube.com/watch?v=EgoiWImcg4s)
- [Nested Designs & Hierarchical Models](https://www.youtube.com/watch?v=7LAi8g9LAA0)
- [Combined Nested & Repeated-Measures / Split-Plot Designs](https://www.youtube.com/watch?v=D-pFruUsqxo)
- [Mixed / Repeated-Measures ANOVA Error Terms](https://www.youtube.com/watch?v=pZ_mKXya-p8&t=1)
- [Diagnostics & Model Checking for Repeated Measures](https://www.youtube.com/watch?v=Uz2o8satLfk&t=235)

### AI-Assisted Statistical Analysis Background

- [Gemini vs. ChatGPT for Statistical Analysis Tasks](https://sneos.com/share/2026-04-12-gemini-vs-chatgpt-for-statistical-analysis-tasks-8510)
- [Reddit r/Bard Discussion on Gemini for Statistical Analysis](https://www.reddit.com/r/Bard/comments/1kygb87/has_anyone_had_success_using_gemini_25_pro_for/)
- [Gemini Advanced Data Analysis Review](https://aionx.co/gemini-advanced-reviews/gemini-advanced-data-analysis/)
- [Data Analysis with Google's Gemini AI](https://medium.com/@acpdavis2005/data-analysis-with-googles-gemini-ai-e77464f1a93e)
