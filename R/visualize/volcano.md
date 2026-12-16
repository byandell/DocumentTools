---
title: "Interactive Volcano Plots in R"
parent: "Visualize Data with R"
grand_parent: "R Language"
nav_order: 6
math: mathjax
---

# Interactive Volcano Plots in R

R implementation blueprints for building interactive volcano plots with `plotly`, optional `limma` differential analysis, automatic `CSV`/`TSV`/`XLSX` ingestion, live **BH FDR ($q$-value)** vs. **raw $p$-value** toggling, and a reusable `bslib` Shiny module/app.

For conceptual guidance on interpreting volcano plots, raw $p$-values vs. BH-adjusted $q$-values, and how scientists invoke the companion `volcano-plot` skill, see [Volcano Plots](../../datasci/volcano.md).

- [Input Data Formats (CSV, TSV, XLSX)](#input-data-formats-csv-tsv-xlsx)
  - [Auto-Dispatch File Reader](#auto-dispatch-file-reader)
  - [Mode A: Pre-Computed Results Table](#mode-a-pre-computed-results-table)
  - [Mode B: Raw Expression / Intensity Matrix via `limma`](#mode-b-raw-expression--intensity-matrix-via-limma)
- [Standalone Interactive Plotly Blueprint](#standalone-interactive-plotly-blueprint)
- [Modular `bslib` Shiny App](#modular-bslib-shiny-app)
- [Related Pages](#related-pages)

---

## Input Data Formats (CSV, TSV, XLSX)

### Auto-Dispatch File Reader

Use a single extension-aware reader so users can swap `.csv`, `.tsv`, or `.xlsx` files without editing analysis code:

```r
read_volcano_table <- function(path, sheet = 1) {
  ext <- tolower(tools::file_ext(path))
  switch(
    ext,
    csv  = readr::read_csv(path, show_col_types = FALSE),
    tsv  = readr::read_tsv(path, show_col_types = FALSE),
    txt  = readr::read_tsv(path, show_col_types = FALSE),
    xlsx = readxl::read_excel(path, sheet = sheet),
    xls  = readxl::read_excel(path, sheet = sheet),
    stop("Unsupported file extension: .", ext, " (expected csv, tsv, or xlsx)")
  )
}
```

### Mode A: Pre-Computed Results Table

Standardize user column names into four canonical columns (`feature`, `logFC`, `p_value`, `q_value`). If the file lacks an adjusted $q$-value column, compute Benjamini–Hochberg FDR automatically with `stats::p.adjust()`:

```r
prep_volcano_df <- function(df, feature_col = "feature", logfc_col = "logFC",
                            p_col = "p_value", q_col = NULL, p_floor = 1e-300) {
  out <- dplyr::tibble(
    feature = as.character(df[[feature_col]]),
    logFC   = as.numeric(df[[logfc_col]]),
    p_value = as.numeric(df[[p_col]]),
    q_value = if (!is.null(q_col) && q_col %in% names(df)) {
      as.numeric(df[[q_col]])
    } else {
      stats::p.adjust(as.numeric(df[[p_col]]), method = "BH")
    }
  ) |>
    dplyr::filter(!is.na(.data$logFC), !is.na(.data$p_value)) |>
    dplyr::mutate(
      neg_log10_p = -log10(pmax(.data$p_value, p_floor)),
      neg_log10_q = -log10(pmax(.data$q_value, p_floor))
    )
  out
}
```

*(Clamping values below `p_floor = 1e-300` prevents `-log10(0) == Inf` from dropping extreme hits off the y-axis.)*

### Mode B: Raw Expression / Intensity Matrix via `limma`

When starting from a normalized feature-by-sample matrix (`expr_mat`, rows = features, columns = samples) and a design/contrast specification, use `limma` empirical Bayes moderation and pipe directly into `prep_volcano_df()`:

```r
run_limma_contrast <- function(expr_mat, group, contrast = "Treatment - Control") {
  design <- stats::model.matrix(~ 0 + factor(group))
  colnames(design) <- levels(factor(group))
  cm <- limma::makeContrasts(contrasts = contrast, levels = design)

  fit <- limma::lmFit(expr_mat, design) |>
    limma::contrasts.fit(cm) |>
    limma::eBayes()

  res <- limma::topTable(fit, coef = 1, number = Inf, adjust.method = "BH")
  res$feature <- rownames(res)
  prep_volcano_df(res, feature_col = "feature", logfc_col = "logFC",
                  p_col = "P.Value", q_col = "adj.P.Val")
}
```

---

## Standalone Interactive Plotly Blueprint

This function builds a self-contained `plotly` widget that opens on **BH FDR ($q$-value)** and uses Plotly's native `updatemenus` buttons to switch to **Raw $p$-value** (updating points, colors, y-axis title, and horizontal cutoff line client-side—no server required). Colors follow a colorblind-safe palette (see [Color Blind Safe Palettes](../../datasci/README.md#color-blind-safe-palettes)).

```r
make_volcano_plotly <- function(df, fc_cut = 1.0, sig_cut = 0.05,
                                title = "Interactive Volcano Plot",
                                use_webgl = nrow(df) > 10000) {
  pal <- c(Up = "#D55E00", Down = "#0072B2", NS = "#999999")
  trace_type <- if (use_webgl) "scattergl" else "scatter"

  classify <- function(fc, val) {
    dplyr::case_when(
      val < sig_cut & fc >=  fc_cut ~ "Up",
      val < sig_cut & fc <= -fc_cut ~ "Down",
      TRUE                          ~ "NS"
    )
  }

  df <- df |>
    dplyr::mutate(
      status_q = classify(.data$logFC, .data$q_value),
      status_p = classify(.data$logFC, .data$p_value),
      hover = sprintf(
        "<b>%s</b><br>log2FC: %.3f<br>BH q: %.3g<br>Raw p: %.3g",
        .data$feature, .data$logFC, .data$q_value, .data$p_value
      )
    )

  fig <- plotly::plot_ly()
  # Traces 1-3: BH FDR q-value (default visible)
  for (grp in c("NS", "Down", "Up")) {
    sub <- df[df$status_q == grp, , drop = FALSE]
    fig <- fig |>
      plotly::add_trace(
        data = sub, x = ~logFC, y = ~neg_log10_q, text = ~hover,
        type = trace_type, mode = "markers", name = grp, legendgroup = grp,
        hoverinfo = "text", visible = TRUE,
        marker = list(color = pal[[grp]], size = if (grp == "NS") 5 else 7,
                      opacity = if (grp == "NS") 0.45 else 0.85)
      )
  }
  # Traces 4-6: Raw p-value (hidden initially)
  for (grp in c("NS", "Down", "Up")) {
    sub <- df[df$status_p == grp, , drop = FALSE]
    fig <- fig |>
      plotly::add_trace(
        data = sub, x = ~logFC, y = ~neg_log10_p, text = ~hover,
        type = trace_type, mode = "markers", name = grp, legendgroup = grp,
        hoverinfo = "text", visible = FALSE,
        marker = list(color = pal[[grp]], size = if (grp == "NS") 5 else 7,
                      opacity = if (grp == "NS") 0.45 else 0.85)
      )
  }

  cut_y <- -log10(sig_cut)
  ref_shapes <- list(
    list(type = "line", x0 = -fc_cut, x1 = -fc_cut, y0 = 0, y1 = 1, yref = "paper",
         line = list(dash = "dash", color = "#555555", width = 1)),
    list(type = "line", x0 =  fc_cut, x1 =  fc_cut, y0 = 0, y1 = 1, yref = "paper",
         line = list(dash = "dash", color = "#555555", width = 1)),
    list(type = "line", x0 = 0, x1 = 1, xref = "paper", y0 = cut_y, y1 = cut_y,
         line = list(dash = "dash", color = "#555555", width = 1))
  )

  fig |>
    plotly::layout(
      title = title,
      xaxis = list(title = "log2 Fold Change"),
      yaxis = list(title = "-log10(BH FDR q-value)"),
      shapes = ref_shapes,
      updatemenus = list(list(
        type = "buttons", direction = "right", x = 0.0, y = 1.12,
        buttons = list(
          list(
            method = "update", label = "BH FDR (q-value)",
            args = list(
              list(visible = c(TRUE, TRUE, TRUE, FALSE, FALSE, FALSE)),
              list(yaxis = list(title = "-log10(BH FDR q-value)"))
            )
          ),
          list(
            method = "update", label = "Raw p-value",
            args = list(
              list(visible = c(FALSE, FALSE, FALSE, TRUE, TRUE, TRUE)),
              list(yaxis = list(title = "-log10(Raw p-value)"))
            )
          )
        )
      ))
    )
}
```

Save as a standalone HTML file for sharing:

```r
# htmlwidgets::saveWidget(fig, "volcano_plot.html", selfcontained = TRUE)
```

---

## Modular `bslib` Shiny App

When scientists want to upload their own `CSV`, `TSV`, or `XLSX` file and adjust fold-change or significance thresholds interactively, wrap the helpers above in a reusable Shiny module (`volcanoUI()` / `volcanoServer()`) with a `bslib::page_fluid()` launcher (`volcanoApp()`):

```r
volcanoUI <- function(id) {
  ns <- shiny::NS(id)
  bslib::layout_sidebar(
    sidebar = bslib::sidebar(
      shiny::fileInput(ns("file"), "Data file (CSV, TSV, XLSX)",
                       accept = c(".csv", ".tsv", ".txt", ".xlsx", ".xls")),
      shiny::radioButtons(ns("metric"), "Significance metric",
                          choices = c("BH FDR (q-value)" = "q", "Raw p-value" = "p"),
                          selected = "q"),
      shiny::sliderInput(ns("fc_cut"), "|log2FC| threshold",
                         min = 0, max = 5, value = 1, step = 0.25),
      shiny::numericInput(ns("sig_cut"), "Significance cutoff",
                          value = 0.05, min = 1e-10, max = 0.5, step = 0.01),
      shiny::downloadButton(ns("dl_hits"), "Download significant hits (CSV)")
    ),
    bslib::card(
      bslib::card_header("Interactive Volcano Plot"),
      plotly::plotlyOutput(ns("plot"), height = "560px")
    )
  )
}

volcanoServer <- function(id, default_df = NULL, feature_col = "feature",
                          logfc_col = "logFC", p_col = "p_value", q_col = NULL) {
  shiny::moduleServer(id, function(input, output, session) {
    raw_df <- shiny::reactive({
      if (!is.null(input$file)) {
        read_volcano_table(input$file$datapath)
      } else {
        shiny::req(default_df)
        default_df
      }
    })

    volc_df <- shiny::reactive({
      prep_volcano_df(raw_df(), feature_col = feature_col,
                      logfc_col = logfc_col, p_col = p_col, q_col = q_col)
    })

    output$plot <- plotly::renderPlotly({
      df <- volc_df()
      fig <- make_volcano_plotly(df, fc_cut = input$fc_cut, sig_cut = input$sig_cut)
      if (identical(input$metric, "p")) {
        fig <- fig |> plotly::style(visible = FALSE, traces = 1:3) |>
          plotly::style(visible = TRUE, traces = 4:6) |>
          plotly::layout(yaxis = list(title = "-log10(Raw p-value)"))
      }
      fig
    })

    output$dl_hits <- shiny::downloadHandler(
      filename = function() paste0("volcano_hits_", input$metric, ".csv"),
      content = function(file) {
        df <- volc_df()
        metric_col <- if (identical(input$metric, "q")) "q_value" else "p_value"
        hits <- df[df[[metric_col]] < input$sig_cut & abs(df$logFC) >= input$fc_cut, ]
        readr::write_csv(hits, file)
      }
    )
  })
}

volcanoApp <- function(default_df = NULL, ...) {
  ui <- bslib::page_fluid(
    title = "Volcano Plot Explorer",
    theme = bslib::bs_theme(version = 5),
    volcanoUI("volcano")
  )
  server <- function(input, output, session) {
    volcanoServer("volcano", default_df = default_df, ...)
  }
  shiny::shinyApp(ui, server)
}
```

---

## Related Pages

- [Volcano Plots (Concepts, Skill Workflow & References)](../../datasci/volcano.md)
- [Significance and Importance — Multiple Testing](../../datasci/signif.md#multiple-testing)
- [Shiny Web Applications](shiny.md) & [Shiny Apps](../../shiny/README.md)
- [DocumentTools Companion Skills](../../AI/skills/companion.md)
