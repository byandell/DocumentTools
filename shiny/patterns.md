---
title: "Shiny Engineering Patterns"
parent: "Shiny Apps"
nav_order: 4
redirect_from:
  - /shiny/patterns.html
---

# Shiny Engineering Patterns

This guide collects recurring reactive, UI, and file-handling patterns distilled from modular R Shiny applications such as [ewing](https://byandell.github.io/ewing/articles/devel_guide/) and [qtl2shiny](https://byandell-sysgen.github.io/qtl2shiny/articles/devel_guide/).

- [1. `bindCache()` and Action Button Anti-Pattern](#1-bindcache-and-action-button-anti-pattern)
- [2. `DT::renderDataTable` Inside `renderUI`](#2-dtrenderdatatable-inside-renderui)
- [3. Safe Download Device Closures (`on.exit`)](#3-safe-download-device-closures-onexit)
- [4. Tab-Aware Sidebar Decluttering (`bslib` + `conditionalPanel`)](#4-tab-aware-sidebar-decluttering-bslib--conditionalpanel)
- [5. Log-Scale `ion.rangeSlider` 0-Based Index Offset](#5-log-scale-ionrangeslider-0-based-index-offset)
- [6. Web-Safe Interactive Plot Clicks](#6-web-safe-interactive-plot-clicks)

---

## 1. `bindCache()` and Action Button Anti-Pattern

Never include an incrementing action button (`input$go`) in the cache key tuple of `shiny::bindCache()`. Because an action button increments on every click (`1, 2, 3, ...`), including it guarantees a 100% cache miss.

```r
# Good: cache on model inputs only; trigger execution with bindEvent()
sim_res <- shiny::reactive({
  run_simulation(input$n_hosts, input$n_steps)
}) |>
  shiny::bindCache(input$n_hosts, input$n_steps) |>
  shiny::bindEvent(input$go)
```

---

## 2. `DT::renderDataTable` Inside `renderUI`

Do not place `DT::renderDataTable(...)` directly inside `shiny::renderUI(shiny::tagList(...))`. `renderDataTable()` returns a server render function rather than a UI tag, which can fail to render or raise active-binding errors. Always separate the UI placeholder from the server binding:

```r
output$panel_ui <- shiny::renderUI({
  shiny::tagList(
    shiny::selectInput(ns("table_name"), "Table", choices = table_names()),
    DT::dataTableOutput(ns("data_table"))
  )
})

output$data_table <- DT::renderDataTable({
  get_selected_table(shiny::req(input$table_name))
}, options = list(scrollX = TRUE, pageLength = 10))
```

---

## 3. Safe Download Device Closures (`on.exit`)

When writing PDFs or PNGs inside `shiny::downloadHandler()`, always register `on.exit(grDevices::dev.off(), add = TRUE)` immediately after opening the graphics device. If plotting throws an error mid-render, `on.exit()` guarantees the device closes and prevents leaked file locks:

```r
output$download_pdf <- shiny::downloadHandler(
  filename = function() "plots.pdf",
  content = function(file) {
    grDevices::pdf(file, width = 9)
    on.exit(grDevices::dev.off(), add = TRUE)
    print(shiny::req(plot_reactive()))
  }
)
```

---

## 4. Tab-Aware Sidebar Decluttering (`bslib` + `conditionalPanel`)

In multi-tab `bslib::page_sidebar()` dashboards, bind `shiny::conditionalPanel()` to the active tab (`input.tabset`) so plot-specific controls appear only when their target panel is visible:

```r
shiny::conditionalPanel(
  condition = "input.tabset == 'Substrate Plot'",
  ns = ns,
  shiny::checkboxInput(ns("show_habitat"), "Show habitat", value = TRUE)
)
```

Pair tab-scoped controls with compact single-row flex action buttons (`display: flex; gap: 8px;`) for primary **Run** and **Reset** actions so the sidebar matches the height of the main output card without unnecessary scrolling.

---

## 5. Log-Scale `ion.rangeSlider` 0-Based Index Offset

When customizing Shiny's `ion.rangeSlider` with non-linear `data-values` (e.g., logarithmic step sizes `1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000`), JavaScript sends **0-based** indices (`0..k-1`) back to R. Parse the incoming value with `choices[as.integer(val) + 1L]` to avoid an off-by-one bug.

---

## 6. Web-Safe Interactive Plot Clicks

Desktop R scripts often use blocking `graphics::locator()` calls for interactive point selection, which do not work in Shiny or WebAssembly (`webR`). Replace `locator()` with `shiny::plotOutput(ns("plot"), click = ns("plot_click"))`, update the nearest knot/point inside `shiny::observeEvent(input$plot_click, ...)`, and keep numeric/slider inputs synchronized bi-directionally.
