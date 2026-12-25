**Prompt:**

> Change profile link: Currently `FounderTools` publishes via GitHub Pages to `https://byandell-sysgen.github.io/FounderTools/`. I would like it to publish to `https://byandell.github.io/sysgen/FounderTools/`. How do I set this up?

**Response:**
GitHub Pages ties URLs directly to the repository owner and name (`https://<owner>.github.io/<repo>/`), so `byandell-sysgen/FounderTools` cannot publish directly to `https://byandell.github.io/sysgen/FounderTools/` from its own **Settings → Pages** panel (and custom domains cannot point to another `*.github.io` host or include a subpath).

To serve this site at `https://byandell.github.io/sysgen/FounderTools/` while keeping the source repo in `byandell-sysgen/FounderTools`, you build the Jekyll site in `FounderTools` and push the built HTML into a `FounderTools/` subfolder of `byandell/sysgen` (or `sysgen/FounderTools/` inside `byandell/byandell.github.io`).

---

### Recommended Setup: Build in `FounderTools`, Deploy to `byandell/sysgen` via GitHub Actions

#### 1. Prepare the target repo (`byandell/sysgen`)

- Ensure `byandell/sysgen` exists and has GitHub Pages enabled (**Settings → Pages → Deploy from a branch**, e.g. `gh-pages` branch, root `/`).
- Add an empty `.nojekyll` file to the root of `byandell/sysgen`'s `gh-pages` branch so GitHub Pages serves pre-built HTML directly without trying to re-run Jekyll over it.
- *(If you don't have a `byandell/sysgen` repo and instead use your user site `byandell/byandell.github.io`, use `byandell/byandell.github.io` as the target repo and `sysgen/FounderTools` as the destination directory below.)*

#### 2. Create a deploy key (or fine-grained PAT) for cross-repo push

Because `byandell-sysgen/FounderTools` is pushing to `byandell/sysgen`, the default `GITHUB_TOKEN` cannot write across repos:

- **Deploy key (recommended, scoped to one repo)**:
  1. Generate a key pair locally: `ssh-keygen -t ed25519 -C "foundertools-pages" -f foundertools_deploy -N ""`
  2. Add `foundertools_deploy.pub` to `byandell/sysgen` → **Settings → Deploy keys** with **Allow write access** checked.
  3. Add the private key (`foundertools_deploy`) as a secret named `SYSGEN_DEPLOY_KEY` in `byandell-sysgen/FounderTools` → **Settings → Secrets and variables → Actions**.

#### 3. Update `_config.yml` (and doc links) in `FounderTools`

In [_config.yml](file:///Users/brianyandell/Documents/GitHub/byandell-sysgen/FounderTools/_config.yml):

```yaml
url: "https://byandell.github.io"
baseurl: "/sysgen/FounderTools"
```

Also update the existing references to `byandell-sysgen.github.io/FounderTools` in:

- [AGENTS.md](file:///Users/brianyandell/Documents/GitHub/byandell-sysgen/FounderTools/AGENTS.md)
- [roadmap/README.md](file:///Users/brianyandell/Documents/GitHub/byandell-sysgen/FounderTools/roadmap/README.md)
- [guides/design/phase1.md](file:///Users/brianyandell/Documents/GitHub/byandell-sysgen/FounderTools/guides/design/phase1.md)

#### 4. Add a GitHub Actions workflow in `byandell-sysgen/FounderTools`

Create `.github/workflows/deploy-pages.yml` to build the Just-the-Docs site and push `_site/` into `byandell/sysgen`'s `gh-pages` branch under `FounderTools/`:

```yaml
name: Deploy FounderTools to byandell.github.io/sysgen/FounderTools

on:
  push:
    branches: ["main"]
  workflow_dispatch:

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Build Jekyll site (GitHub Pages environment)
        uses: actions/jekyll-build-pages@v1
        with:
          source: ./
          destination: ./_site

      - name: Deploy to byandell/sysgen (gh-pages/FounderTools)
        uses: peaceiris/actions-gh-pages@v4
        with:
          deploy_key: ${{ secrets.SYSGEN_DEPLOY_KEY }}
          external_repository: byandell/sysgen
          publish_branch: gh-pages
          publish_dir: ./_site
          destination_dir: FounderTools
```

*(This only overwrites `FounderTools/` inside `byandell/sysgen`'s `gh-pages` branch, leaving any other pages or sibling project folders in `byandell/sysgen` untouched.)*

#### 5. Clean up the old Pages deployment

- In `byandell-sysgen/FounderTools` → **Settings → Pages**, either **unpublish** it once the new URL is live, or switch it to a minimal redirect branch pointing to `https://byandell.github.io/sysgen/FounderTools/` if you want existing bookmarks to keep working.

---

### Simpler Alternative (if you don't want cross-repo deploys)

Keep GitHub Pages on `byandell-sysgen/FounderTools` as-is (`https://byandell-sysgen.github.io/FounderTools/`), and place a link or HTML redirect at `byandell/sysgen/FounderTools/index.html` pointing to it. The trade-off is that the browser address bar will switch to `byandell-sysgen.github.io/FounderTools/`.

---

If you'd like to go with the GitHub Actions setup, let me know whether your target repo is `byandell/sysgen` or `byandell/byandell.github.io`, and I can update [_config.yml](file:///Users/brianyandell/Documents/GitHub/byandell-sysgen/FounderTools/_config.yml), add `.github/workflows/deploy-pages.yml`, and update the URL references across the repo.
