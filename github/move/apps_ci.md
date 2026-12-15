---
title: "Apps & CI/CD Resilience"
parent: "Move or Rename a GitHub Repo"
grand_parent: "Share Projects with GitHub"
nav_order: 2
redirect_from:
  - /github/move/apps_ci.html
---

# Apps & CI/CD Resilience

Patterns for keeping Shiny / Shinylive web applications and GitHub Actions workflows resilient when a repository is renamed or transferred to a new owner or organization. See [Move or Rename a GitHub Repo](README.md) for the step-by-step execution checklists.

- [Web Application Runtime Resilience](#web-application-runtime-resilience)
  - [Dynamic Client-Side Path Resolution](#dynamic-client-side-path-resolution)
  - [Preserving Parent Window Control (`rel="opener"`)](#preserving-parent-window-control-relopener)
- [Owner and Repo-Agnostic CI/CD Workflows](#owner-and-repo-agnostic-cicd-workflows)

---

## Web Application Runtime Resilience

Web applications (such as Shiny or Shinylive apps) should avoid hardcoding the deployment URL at runtime—and avoid duplicating hardcoded `if (!exists("GITHUB_CONFIG"))` fallback blocks in `SHINY_APP/app.R` that can silently retain a previous owner after a transfer.

### Dynamic Client-Side Path Resolution

In `SHINY_APP/app.R`, client-side JavaScript dynamically inspects `window.location` to determine the active host and base path:

```javascript
function resolveDocsUrl(subpath) {
  subpath = subpath || 'user_guide.html';
  if (window.location.pathname.indexOf('/app_') !== -1 || window.location.hostname.includes('github.io')) {
    var base = window.location.pathname.replace(/\/app_[^\/]+.*$/, '').replace(/\/index\.html$/, '').replace(/\/$/, '');
    return window.location.origin + base + '/docs/' + subpath;
  }
  return 'docs/' + subpath;
}
```

### Preserving Parent Window Control (`rel="opener"`)

When linking from an interactive application to external documentation, use `rel = "opener"` instead of `rel = "noopener noreferrer"`:

```r
tags$a(
  id = "btn-guide-link",
  href = sprintf("%s/user_guide.html", GITHUB_CONFIG$docs_url),
  target = "_blank",
  rel = "opener",
  onclick = "this.href = resolveDocsUrl('user_guide.html');",
  class = "btn btn-sm btn-help",
  "📖 Guide ↗"
)
```

This allows the documentation page's "Open App" button to return directly to the existing session tab and close the guides tab:

```javascript
function handleOpenApp(e) {
  if (window.opener && !window.opener.closed) {
    e.preventDefault();
    try { window.opener.focus(); } catch (err) {}
    try { window.close(); } catch (err) {}
    return false;
  }
  return true;
}
```

---

## Owner and Repo-Agnostic CI/CD Workflows

Ensure GitHub Actions deployment workflows contain zero hardcoded user or repository names.

In `.github/workflows/deploy-shinylive.yaml` or `.github/workflows/pages.yaml`:

- **Trigger Rebuilds on Config Changes**: Always include `config.R` (or `_config.yml`) under `on.push.paths:` so updating repository ownership or repo name automatically rebuilds and redeploys `docs/`:

  ```yaml
  on:
    push:
      paths:
        - 'config.R'
        - 'render_docs.R'
        - 'SHINY_APP/**'
        - 'guides/**'
        - '*.md'
  ```

- **Use Built-in Action Variables**: Rely on default repository tokens (`secrets.GITHUB_TOKEN`) and built-in Pages outputs:

  ```yaml
  url: ${{ steps.deployment.outputs.page_url }}
  ```

- **Bundle Central Configuration**: Ensure `config.R` is copied into the application export directory prior to packaging so the deployed bundle remains self-contained:

  ```bash
  cp config.R SHINY_APP/ 2>/dev/null || true
  ```

- **Bypass Jekyll Processing**: Always include an empty `.nojekyll` file in the published site root to ensure files starting with underscores or custom directory structures are not ignored by GitHub Pages.
