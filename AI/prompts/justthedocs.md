---
title: "Configure Just-the-Docs"
parent: "Craft Prompts"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 5
redirect_from:
  - /prompts/justthedocs/
  - /prompts/justthedocs.html
---

# Configure Just-the-Docs

> **Skill Status:** `Graduated Skill` (Wave 1 → bundled with [`refactor-docs`](https://github.com/byandell/DocumentSkills/blob/main/skills/refactor-docs/SKILL.md) in `byandell/DocumentSkills`)  
> **Trigger:** When the user asks to set up or configure a Just-the-Docs Jekyll site (`_config.yml`, frontmatter navigation, SEO, Mermaid).  
> **Verification:** Confirm valid `_config.yml`, 3-level frontmatter hierarchy, and clean `bundle exec jekyll build`.  
> **Canonical Assets:** None.

**Challenge**:
When setting up a documentation site using GitHub Pages, you want a clean, modern, responsive design with hierarchical navigation (headings, sub-pages) and proper SEO tags (including page names in browser tabs), without having to build a custom site from scratch.

**Use**:
Set up a standard Jekyll repository and apply the following configuration to enable the
[just-the-docs](https://just-the-docs.com/)
theme, customize navigation hierarchy, and configure site metadata.

**Prompt:**

> Follow [Configure Just-the-Docs](justthedocs.md) to set up and configure the `just-the-docs` remote theme, establish a site-wide navigation structure, enable page names in browser tabs, and enable Mermaid diagram rendering.

---

## Just-the-Docs Configuration Guide

### 1. Remote Theme Configuration

To run
[just-the-docs](https://just-the-docs.com/)
directly on GitHub Pages without installing local gems, configure `_config.yml` in the root of your repository:

```yaml
# Site branding and URLs
title: "Document Tools"
description: "Document Tools"
url: "https://byandell.github.io"
baseurl: "/DocumentTools"
permalink: pretty

# Theme setup
remote_theme: just-the-docs/just-the-docs

# Enable Mermaid diagram support
mermaid:
  version: "11.4.1"

# Plugins for remote theme, relative links, and zero-stub redirects
plugins:
  - jekyll-relative-links
  - jekyll-remote-theme
  - jekyll-redirect-from

relative_links:
  enabled: true
  collections: true

# Apply default theme layout to all pages
defaults:
  - scope:
      path: ""
      type: pages
    values:
      layout: default
```

> **Note (GitHub Actions / Jekyll 4):** Including the `defaults:` block above is especially important when deploying via GitHub Actions (`Gemfile` + `theme: just-the-docs`) rather than native GitHub Pages (`remote_theme`), because standalone Jekyll 4 does not auto-apply `jekyll-default-layout`—omitting `layout: default` renders pages as unstyled HTML.

### 2. Page Navigation and Hierarchy

Use Jekyll front matter at the top of each Markdown (`.md`) file to configure where it appears in the navigation sidebar:

#### Homepage (`index.md` or `README.md`)

Specify `permalink: /` to render this page at the root URL.

```yaml
---
title: "Document Tools"
nav_order: 1
permalink: /
---
```

#### Top-level Navigation Page

Set a high-level page order using `nav_order`.

```yaml
---
title: "AI (Artificial Intelligence)"
nav_order: 5
has_children: true
---
```

#### Second-level child page

Link to a parent page by matching its exact title in `parent`.

```yaml
---
title: "Craft Prompts"
parent: "AI (Artificial Intelligence)"
nav_order: 1
has_children: true
---
```

#### Third-level grandchild page

Link to a parent and grandparent page.

```yaml
---
title: "Just the Docs Configuration"
parent: "Craft Prompts"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 2
---
```

### 3. Enabling Page Names in Browser Tabs

To display tab titles in the browser as `Page Title | Site Title` (e.g. `Configure Just the Docs | Documentation`), the site must have:

1. `title` defined in `_config.yml` (e.g., `title: "Documentation"`).
2. `title` defined in the page's YAML front matter (e.g., `title: "Configure Just the Docs"`).
3. The `jekyll-seo-tag` plugin (which is loaded automatically by the
[just-the-docs](https://just-the-docs.com/)
theme through its `{% seo %}` block in `_includes/head.html`).

### 4. Enabling Mermaid Diagrams

To render interactive Mermaid diagrams (flowcharts, sequence diagrams, architecture trees) in Markdown, enable Mermaid in `_config.yml`:

```yaml
mermaid:
  version: "11.4.1"
```

To match GitHub.com's `default` Mermaid theme on GitHub Pages, also add `_includes/mermaid_config.js` containing `{ "theme": "default" }`.

Once enabled, standard Markdown ` ```mermaid ` code blocks render automatically as responsive SVG diagrams:

```mermaid
graph TD
    A[Markdown File] --> B[Jekyll / Just-the-Docs]
    B --> C[Mermaid JS Engine]
    C --> D[SVG Diagram Output]
```

For local previewing, styling tips, and Quarto/`pkgdown` setup, see [Draw Mermaid Diagrams](../../github/pages/mermaid.md).

### 5. Enabling MathJax Equations

Unlike Mermaid, Just-the-Docs does not bundle MathJax by default. Add `_includes/head_custom.html` to load MathJax v3 conditionally whenever `math: mathjax` is set in a page's YAML front matter (recommended per page) or in `_config.yml` (site-wide).

For the full `_includes/head_custom.html` snippet, cross-compatible `$...$` / `$$...$$` syntax, and local Antigravity preview tips, see [Render Math Symbols with MathJax](../../datasci/mathjax.md#enabling-mathjax-on-github-pages-just-the-docs).

### 6. Monitoring Navigation & Link Health

To audit `nav_order` collisions, parent/child frontmatter matching, H1 hygiene, and broken internal links across a growing Just-the-Docs site, see [Monitor Site Navigation & Links](../../github/pages/navigate.md).

