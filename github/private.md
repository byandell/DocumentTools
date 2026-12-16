# Private Repo and Public Report

Often a research team has a collection of work in various stages,
some ready to share and others in a more private or confidential stage.
This is meant as a companion to
[Password Protect for GitHub Pages](password.md).

I would like to explore both options further. I imagine 2 repos, one for reports that is public metarepo and has GitHub Actions while a second private repo that has data, scripts/code, chats and report drafts. That is, the reports repo might function as a "synthetic monorepo" or "metarepo" (see

## Maintain Privacy with GitHub Pages Deployment

Deploying with GitHub Pages and Actions requires a public repo.
Private data must be stored elsewhere and downloaded during the build process.

Because `data/` is excluded from the public repository, [.github/workflows/publish.yml](/.github/workflows/publish.yml) will not find `E9ViAzf_all_samples_outliers_removed_processed_values_run173.tsv` when running `quarto render` on GitHub's servers.

To keep raw data completely off GitHub while still publishing the password-protected interactive report:

1. **Recommended (local render + encrypt → push encrypted HTML only):** Render `axl_report.qmd` and encrypt it with `staticrypt` locally, then publish only the encrypted `index.html` (+ `.nojekyll`) to the `gh-pages` branch. That way, raw data never leaves your machine and GitHub only ever holds the AES-256 encrypted page.
2. **Alternative (cloud build):** Store a private download URL (e.g., from Box) in a GitHub Actions secret and download the TSV inside `publish.yml` before `quarto render`.
