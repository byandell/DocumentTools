---
title: "Use `pkgdown` to Auto-Build GitHub Website"
parent: "Publish GitHub Pages"
grand_parent: "Share via GitHub"
nav_order: 4
redirect_from:
  - /github/pkgdown.html
  - /github/pkgdown/
---

# Use `pkgdown` to Auto-Build GitHub Website

`pkgdown` is an R package designed to automatically generate a complete, searchable documentation website for R packages.

When combined with Quarto WebAssembly Shinylive applications (e.g. in `demos/`), `pkgdown` serves as the primary portal for package reference, vignettes, and interactive demonstration applications.

- [Directory & Repository Layout](#directory--repository-layout)
- [What pkgdown Generates](#what-pkgdown-generates)
- [Site Architecture: Quarto Top-Level + `pkgdown` vs. Pure Quarto](#site-architecture-quarto-top-level--pkgdown-vs-pure-quarto)
- [Engineering Design Patterns for Interactive Demos](#engineering-design-patterns-for-interactive-demos)
- [GitHub Actions & Deployment](#github-actions--deployment)
- [Gotchas & Troubleshooting](#gotchas--troubleshooting)

---

## Directory & Repository Layout

In a dual `pkgdown` + Quarto Shinylive package repository, source files and build outputs are organized as follows:

```
my-r-package/
├── _pkgdown.yml              # Main pkgdown navbar & article configuration
├── DESCRIPTION               # R package metadata & dependencies
├── .Rbuildignore             # Anchored exclusions for pkgdown & CI/CD files
├── .gitignore                # Untracked build directories (docs/)
├── R/                        # R package source code
├── vignettes/                # R Markdown & Quarto articles/vignettes
├── demos/                    # Quarto Shinylive source project directory
│   ├── _quarto.yml           # Quarto website config (output-dir: ../docs/demos)
│   └── *.qmd                 # Interactive WebAssembly Shinylive apps
└── docs/                     # Compiled static output directory (deployed to gh-pages)
    ├── .nojekyll             # Disables GitHub Pages Jekyll processing
    ├── index.html            # Main pkgdown homepage
    ├── reference/            # Function reference pages
    ├── articles/             # Rendered vignettes
    └── demos/                # Compiled Quarto Shinylive gallery
        ├── index.html        # Demos gallery landing page
        ├── site_libs/        # Shinylive & WebAssembly JS/CSS assets
        └── *.html            # Compiled app pages
```

---

## What `pkgdown` Generates

`pkgdown` compiles source files into `docs/` containing:

1. **Homepage**: Rendered directly from your root `README.md`.
2. **Function Reference**: Formats `.Rd` files (generated from `roxygen2` comments) into readable reference pages with syntax highlighting.
3. **Articles & Vignettes**: Compiles R Markdown (`.Rmd`) and Quarto (`.qmd`) files in `vignettes/` into hosted articles.
4. **News**: Parses `NEWS.md` to present a chronological changelog.
5. **Interactive Demos (Optional)**: Integrates custom Quarto Shinylive apps rendered into `docs/demos/`.

---

## Site Architecture: Quarto Top-Level + `pkgdown` vs. Pure Quarto

When an R package site grows beyond simple vignettes—adding themed Shinylive demo galleries, conceptual guides, Mermaid diagrams, or a companion Python port—`pkgdown` as the top-level site can feel rigid (hardcoded `docs/articles/`, separate theme for `demos/`, limited listing/category layouts). Two Quarto-first architectures solve this:

| Criterion | Hybrid: Quarto Top-Level + `pkgdown` Reference | Pure Quarto (`altdoc` / `rd2markdown` / `quartodoc`) |
| :--- | :--- | :--- |
| **Visual & Navigation Cohesion** | Unified across Home, Concepts, Guides, and Demos; minor seam entering `reference/` (mitigated by matching Bootstrap 5 theme and mirroring the navbar in `_pkgdown.yml`). | 100% unified theme, navbar, sidebar, and dark/light mode across every page including API docs. |
| **Site-Wide Search** | Split: Quarto indexes site pages/demos; `pkgdown` maintains its own search index inside `reference/`. | Single unified search index across prose, demos, and API reference. |
| **R API Reference Quality** | **Gold standard**: runs `@examples` with rendered plots, auto-links cross-package calls via `downlit`, formats S3 methods, and supports grouped `_pkgdown.yml` `reference:` indices out of the box. | **Lower fidelity for complex `.Rd`**: `altdoc` / `rd2markdown` lack `downlit` auto-linking and can struggle with `\Sexpr{}`, complex Rd tables, or plotted examples. |
| **R + Python Multi-Language** | Quarto hosts shared concepts/guides/demos; `pkgdown` builds R `reference/` while `quartodoc` can build Python `reference-py/` alongside it. | Native `quartodoc` for Python; R requires maintaining an `altdoc` or `rd2markdown` conversion bridge. |
| **CI/CD & Maintenance** | Low–moderate: two standard, well-supported steps (`quarto render` + `pkgdown::build_reference()`). | Single `quarto render` step, but higher upkeep for `.Rd` → `.qmd` conversion edge cases as R/`roxygen2` evolve. |
| **Themed Demos & Listings** | Native Quarto `listing:` grids (`categories: true`), callouts, Mermaid, and `{shinylive-r}` / `{shinylive-python}`. | Identical (native Quarto). |

### When to Choose Which

- **Choose Hybrid (Quarto Top-Level + `pkgdown` Reference)** for active **R packages or dual R + Python packages** with a substantial exported API (20+ functions, S3 methods, runnable `@examples` with figures). Keep `pkgdown` scoped strictly to `docs/reference/` (`pkgdown::build_reference()`), match the Bootstrap 5 theme (`cosmo`, `flatly`, etc.) between `_quarto.yml` and `_pkgdown.yml`, and mirror top-level navbar links in `_pkgdown.yml` so moving between guides and API docs feels seamless.
- **Choose Pure Quarto** for **Python-first packages** (`quartodoc`), **documentation/narrative sites**, or **small R packages** (< 15–20 exported functions with minimal `.Rd` examples) where unified search and zero visual seam outweigh `downlit`/example-plot fidelity. For R packages taking this route, `altdoc` (`tool = "quarto_website"`) is the most mature bridge to avoid writing a custom `.Rd` parser.

---

## Engineering Design Patterns for Interactive Demos

### A. WebAssembly Package Installation (`webr::install`)

To eliminate code and data duplication between R package source files (`R/`, `data/`) and browser-side Shinylive applications, use `webr::install()` inside `{shinylive-r}` code blocks:

```r
```{shinylive-r}
#| standalone: true
#| viewerHeight: 800
#| components: [viewer]

webr::install("username/repository")
library(myPackage)

myAppLauncher()
```

```

This 5-line standard architecture enables `webR` to load the installed package namespace directly, ensuring 100% parity with package code without requiring build-time string splicing or file duplication.

Unfortunately, if the `repository` is large or has heavy compiled dependencies (such as `sf`, `leaflet`, or `readxl`), `webr::install()` will be slow or fail in WebAssembly. An alternative is a targeted pure-R bundler script (`demos/shinylive_helpers.R`), as documented in the [ewing Publishing, CI/CD & Shinylive Demos Guide](https://byandell.github.io/ewing/articles/devel_guide/publish.html):

- **Pure-R Bundling**: Read only the R source files required by each demo app and rely on pre-installed webR packages (`shiny`, `bslib`, `ggplot2`, `splines`, `stats`, `graphics`).
- **Strip Roxygen Comments Safely**: Remove `#'` docstrings before emitting `{shinylive-r}` blocks to avoid Pandoc JSON serialization errors (`lines <- lines[!grepl("^\\s*#'", lines)]`; never use `!grep(...)`).
- **Embed Default Data Offline**: Serialize small default tables via `dput()` directly into `.GlobalEnv` so demos run offline without `readxl` or network fetches.
- **WebR Graphics & Input Pitfalls**:
  - Specify `shiny::plotOutput()` heights in CSS pixels (`"400px"`), not inches (`"4in"`), to avoid webR graphics device errors.
  - Un-name numeric vectors (`as.numeric(x)[1]`) before calling `updateNumericInput()` so `jsonlite` does not serialize named vectors as `[object Object]`.
  - Load Google Fonts via CSS `<link>` tags in `shiny::tags$head()` rather than `bslib::font_google()` (which requires native `libcurl`).
- **Dynamic Path Resolution**: Resolve `R/` and `data/` relative to either the repository root or `demos/` so `quarto render` works from either working directory.

On a broken page, it is possible to check the DevTools Console: Press `F12` (or `Cmd + Option + I` on macOS / `Ctrl + Shift + I` on Windows/Linux) in your browser and check the **Console** tab:

* Look for red errors like `SharedArrayBuffer is not defined` (signals missing cross-origin isolation).
* Look for `Uncaught (in promise)` or missing package binaries.


### B. Navigation & Cross-Site Link Integration

To connect `pkgdown` and Quarto Shinylive galleries seamlessly:

1. **Main Site Navbar (`_pkgdown.yml`)**:
   Add a top-level **Demos** tab alongside a consolidated **Guides** dropdown (folding *Get started* and *Reference* under **Guides** keeps the top bar uncluttered):

   ```yaml
   navbar:
     structure:
       left: [demos, guides, news]
       right: [search, github]
     components:
       demos:
         text: Demos
         href: demos/index.html
       guides:
         text: Guides
         menu:
           - text: "Get started"
             href: articles/myPackage.html
           - text: "Reference"
             href: reference/index.html
           - text: "-------"
           - text: "Developer Guide"
             href: articles/devel_guide/index.html
           - text: "Technical Guide"
             href: articles/tech_guide/index.html
           - text: "-------"
           - text: "All Guides"
             href: articles/index.html
   ```

   *Note on `articles/` vs. `guides/`*: `pkgdown` (v2.2+) hardcodes `docs/articles/` across `package_vignettes()`, `build_articles_index()`, `search.json`, `sitemap.xml`, and `llms.txt`. Rather than rewriting `docs/articles/` post-build, keep `docs/articles/` natively, rename the navbar component key to `guides:`, and add a lightweight `docs/guides/index.html` meta-refresh redirect to `../articles/index.html` in CI (see [Deploy with GitHub Actions](actions.md#combined-pkgdown--quarto-shinylive-workflow)).

1. **Demos Site Return Navigation (`demos/_quarto.yml`)**:
   Point the **Home** link in Quarto's navbar back to `../index.html`:

   ```yaml
   website:
     title: "Package Demos"
     navbar:
       left:
         - href: ../index.html
           text: Home
         - href: app1.qmd
           text: App 1
   ```

### C. Mermaid Diagram Rendering in Vignettes & Articles

`pkgdown` compiles ````mermaid` code blocks in `.Rmd` vignettes into `<pre class="mermaid"><code>...</code></pre>` without loading Mermaid.js automatically. See [Draw Mermaid Diagrams (`pkgdown` R Package Sites)](mermaid.md#pkgdown-r-package-sites) for the full `_pkgdown.yml` `template: includes: in_header:` script and CSS snippet.

#### Usage in R Markdown Vignettes (`vignettes/*.Rmd`)

Once configured in `_pkgdown.yml`, write standard `mermaid` code blocks directly in `.Rmd` files:

```mermaid
graph TD
    A[Input Parameters] --> B[Simulation Engine]
    B --> C[Spatial Output Map]
```

## GitHub Actions & Deployment

Detailed deployment workflow step-by-step instructions are documented in
[Deploy with GitHub Actions](actions.md).

Key setup tasks for `pgkdown` include:

1. **Created `_pkgdown.yml`**: Configured Bootstrap 5 styling, custom navbar, and article grouping.
2. **Updated `.Rbuildignore`**: Added anchored regex patterns to ignore config files from package builds:

   ```regex
   ^_pkgdown\.yml$
   ^\.github$
   ^docs$
   ^vignettes/devel_guide$
   ^vignettes/tech_guide$
   ```

   *Note*: Anchoring patterns with `^` and `$` prevents `R CMD check` from accidentally ignoring internal package paths. Keep published guides under `vignettes/` (with sub-guide folders excluded from R package tarballs via `.Rbuildignore`) and keep repo-only case studies or historical AI chat logs in `inst/doc/chats/` rather than inside `vignettes/`.
3. **Updated `.gitignore`**: Added `docs` to keep local compiled HTML assets out of Git commits.
4. **Created `.github/workflows/pkgdown.yaml`**: Set up automated `pkgdown` + `quarto render demos` deployment pipeline.
5. **Configured `Remotes` in `DESCRIPTION`**: Specified non-CRAN GitHub dependencies so CI runners can resolve and install them automatically.
6. **Disabled Jekyll (`.nojekyll`)**: Included `touch docs/.nojekyll` step in CI pipeline to prevent GitHub Pages from ignoring directories with leading underscores (like `_quarto.yml`, `_extensions/`, `site_libs/`) and causing 404 errors.

### Comparison Table

Here is a side-by-side comparison of the two GitHub Pages deployment approaches for R packages (`pkgdown`):

| Feature / Metric | Approach 1: `docs/` folder on `main` branch | Approach 2: `/` (root) on `gh-pages` branch via GitHub Actions |
| --- | --- | --- |
| **Site Generation** | **Manual / Local**: You run `pkgdown::build_site()` on your computer | **Automated (CI/CD)**: GitHub Actions builds the site in the cloud on `git push` |
| **Git Commit Noise** | **High**: Every site build adds hundreds/thousands of HTML, CSS, JS lines to `main` history | **Zero on `main`**: Source branch remains clean; generated site sits on dedicated `gh-pages` branch |
| **`.gitignore` Setup** | `docs/` must **NOT** be in `.gitignore` | `docs/` **IS** added to `.gitignore` |
| **Risk of Stale Docs** | **Higher**: If you forget to run `pkgdown::build_site()` before pushing, website falls behind | **Zero**: Website automatically updates on every commit pushed to `main` |
| **GitHub Pages Setting** | Source: `main` branch $\rightarrow$ `/docs` directory | Source: `gh-pages` branch $\rightarrow$ `/ (root)` directory |
| **Ecosystem Standard** | Legacy / simple setup | Standard pattern used by `r-lib/actions` & `foundrHarmony` |

---

### Detailed Breakdown

#### Approach 1: `docs/` on `main` Branch (Local Build)

- **Workflow**:
  1. You edit code/vignettes locally.
  2. You run `pkgdown::build_site()` locally to produce HTML files in `docs/`.
  3. You run `git add docs/`, `git commit`, and `git push origin main`.
  4. GitHub Pages serves static files directly from `main` $\rightarrow$ `/docs`.

- **When to use**: Good for quick one-off projects or repositories where GitHub Actions CI/CD workflows are disabled.

- **Drawbacks**:
  - Inflates your git history with generated HTML/CSS binaries.
  - Large diffs during code reviews (harder to see actual R code changes among generated HTML changes).
  - Risk of human error (forgetting to rebuild `docs/` before pushing).

---

#### Approach 2: `gh-pages` Branch via GitHub Actions (Automated CI/CD)

- **Workflow**:
  1. You edit R code/vignettes locally.
  2. You commit and push *only* your source code (`R/`, `vignettes/`, `DESCRIPTION`) to `main`.
  3. GitHub Actions triggers automatically, builds the site in a cloud container, and pushes the output HTML to a separate `gh-pages` branch.
  4. GitHub Pages serves the website from `gh-pages` $\rightarrow$ `/ (root)`.

- **When to use**: Ideal for active R package development (and matches the setup in `foundrHarmony`).

- **Advantages**:
  - Keeps your `main` branch clean and lightweight.
  - Eliminates git merge conflicts in documentation files.
  - Guarantees website synchronization with your source code.

## Gotchas & Troubleshooting

### Subdirectory Articles in `_pkgdown.yml` Must Be Quoted

When grouping vignettes in subdirectories (e.g. `vignettes/devel_guide/`) under `contents:` in `_pkgdown.yml`, **paths must be enclosed in quotes**:

- **Incorrect**:

  ```yaml
  articles:
    - title: "Developer Documentation"
      contents:
        - devel_guide/index
  ```

  *Error*: `! could not find function "/"` (YAML evaluates unquoted slashes as division).
- **Correct**:

  ```yaml
  articles:
    - title: "Developer Documentation"
      contents:
        - "devel_guide/index"
  ```

### Relative Links Between Vignettes

In source `.Rmd` or `.qmd` files within subdirectories, format relative links to point to final `.html` destinations (e.g. `[Architecture](./architecture.html)`), not `.Rmd` or `.md`.

### Verbatim R Markdown Chunks Inside Vignettes

When documenting `{r, ...}` or `{shinylive-r}` syntax inside a `.Rmd` vignette, wrapping the example inside a 4-backtick block (` ````markdown `) does **not** stop `knitr` from parsing and executing the inner `{r}` chunk. Use a plain ` ```r ` code fence (without curly braces) or add `eval=FALSE` to prevent build-time execution errors.

### Mermaid Diagrams Not Displaying in `vignettes/`

Because `pkgdown` builds static HTML into `docs/` and disables Jekyll (`touch docs/.nojekyll`), Jekyll `_config.yml` settings (such as `mermaid: version: "..."`) have **no effect**. Mermaid JS must be loaded via `template: includes: in_header:` in `_pkgdown.yml` (see [Draw Mermaid Diagrams](mermaid.md#pkgdown-r-package-sites)).

---

## Local Build & Verification Command

Run the complete local build sequence from R and shell:

```bash
# 1. Build pkgdown documentation site
Rscript -e "pkgdown::build_site_github_pages(new_process = FALSE, install = FALSE)"

# 2. Render Quarto Shinylive demos (if applicable)
mkdir -p docs/demos
cd demos && quarto render && cd ..

# 3. Disable Jekyll
touch docs/.nojekyll

# 4. Preview locally over HTTP
python3 -m http.server 8000 --directory docs
```

Navigate to `http://localhost:8000/` to test site navigation and Shinylive apps.
