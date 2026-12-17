---
title: "Share Projects with GitHub"
parent: "Document Tools"
nav_order: 3
has_children: true
permalink: /github/
---

# Share Projects with GitHub

[GitHub](https://github.com/) is a great tool to organize and share digital projects stored as online repositories.
While [Git](https://git-scm.com/) and GitHub were originally focused on storing and
sharing code,
they have now expanded to a variety of uses and capabilities.

A free GitHub account gives you a place to save a folder of files online as
a "repository" (or "repo" for short).
In fact, you can have multiple folders on different topics.
At a minimum, this gives you a backup copy of your projects,
which could be made "private" or "public" at your discretion.

The `DocumentTools` GitHub repo is itself an example of many of these techniques.
For instance, this page you are viewing has the following instances:

- [Published](https://byandell.github.io/DocumentTools/github/)
- [Preview](https://github.com/byandell/DocumentTools/blob/main/github/README.md)
- [Code](https://github.com/byandell/DocumentTools/blob/main/github/README.md?plain=1)
- [Raw](https://raw.githubusercontent.com/byandell/DocumentTools/refs/heads/main/github/README.md)

Get started with the
[ESIIL Data Short Course: Create your own portfolio webpage](https://cu-esiil-edu.github.io/esiil-learning-portal/shortcourse/pages/03-git-github/03-github-portfolio/01-create-portfolio-website.html).
This walks through setting up an account and creating a special GitHub repo that
holds your "portfolio", which can be published as a homepage on the Internet.
With a modest effort, you can learn how to
[Embed Objects in GitHub Pages](embed.md),
such as images or even dynamic apps.

Taking this tool further, you can
[Publish GitHub Pages](pages.md) to share projects as websites,
[Access Data](../datasci/access.md),
[Draw Mermaid Diagrams](mermaid.md),
and [Deploy with GitHub Actions](actions.md) to automate tasks.
[Collaborate with GitHub Orgs](org.md) to coordinate sharing across a collective,
[Design a GitHub Repository](design/README.md) for simple, package, hybrid, monorepo, or [metarepo](design/metarepo.md) workflows,
[Multi-Folder Workspaces for Metarepos](design/workspace.md) to attach and persist sibling repositories in VS Code or Antigravity IDE,
[Private Repos with Public Report](design/private.md) to pair private working repos with a public `metarepo`,
or [Move or Rename a GitHub Repo](move/README.md) cleanly without broken Pages URLs.
[Use Codespaces within GitHub](codespace.md) to create and share cloud based development environments.

## Table of Contents

- [View GitHub Slides](https://byandell.github.io/DocumentTools/quarto/github.html)
- [Connect with GitHub](#connect-with-github)
- [Public Preview a GitHub Profile](#public-preview-a-github-profile)
- [GitHub References](#github-references)
- Additional Pages
  - [Collaborate with GitHub Orgs](org.md)
  - [Move or Rename a GitHub Repo](move/README.md)
  - [Use Codespaces in GitHub](codespace.md)
  - [Publish GitHub Pages](pages.md)
  - [Version GitHub Docs](version.md)
  - [Design a GitHub Repository](design/README.md)
    - [Metarepos & Synthetic Monorepos](design/metarepo.md)
    - [Multi-Folder Workspaces for Metarepos](design/workspace.md)
    - [Private Repos with Public Report](design/private.md)
  - [Prompt Examples](../prompts/)
    - [Create Developer Guides (Blueprint)](../prompts/devel_guide.md)
      - [Create Developer Guide to `qtl2shiny` (Reference Case Study)](../prompts/devel_guide.md#case-study-qtl2shiny-package-developer-guide)
    - [Create Shiny App Gallery](../prompts/gallery.md)
    - [Version GitHub Docs Prompt](../prompts/github.md)

## Connect with GitHub

Posit's Connect is a platform for sharing resources such as R shiny apps, Quarto documents,
and python apps.

- [Posit Connect](https://posit.co/products/enterprise/connect/)

Deployment of apps using GitHub repos to a Connect server can be tricky, as Connect relies on the
`renv` package to create reproducible environments for your R projects.
A message like
**Deployment error: unknown package source**
indicates that the `renv` package does not recognize where a package was installed,
for instance if one uses `devtools::install_github()`.
`renv` cannot track the source well enough to reproduce it, and it refuses to bundle the app as a result.
The fix is to reinstall the package using `renv::install()` instead, which records the GitHub source in a way that `renv` can reproduce:

```r
renv::install("github_user/package_name")
renv::snapshot()
```

After running those two lines, retry the deployment. The snapshot validator should pass and the bundle should reach the server cleanly.
If for any reason that does not work, you can also try explicitly recording the source before deploying:

```r
renv::record("github_user/package_name")
```

- [renv](https://rstudio.github.io/renv/)
- [Manage dependencies with renv](https://www.r-bloggers.com/2021/03/new-on-techguides-manage-dependencies-with-renv/)
- [Using renv with Posit Connect](https://pkgs.rstudio.com/renv/articles/rsconnect.html)
- [R Package Management](https://docs.posit.co/connect/admin/r/package-management/)

## Public Preview a GitHub Profile

To preview how others see your GitHub profile, open your profile URL in an incognito/private browser window (since GitHub does not have a built-in "View as Public" toggle for personal accounts, unlike organization pages).
If your profile is currently hidden and you want to make it visible to everyone.

- Preview Your Profile as a Visitor
  - Open an Incognito/Private Window. Open a private tab in your browser (`New Incognito Window`) or log out of your GitHub account.
  - Go to Your Profile URL. Navigate to `https://github.com/[YOUR_USER_NAME]`.
  - Check visible details. Everything displayed on this page—-such as your bio, pinned repositories, profile README, and contribution graph (unless your profile is set to private)--is what the public sees.
- Change Your Profile from Private to Public (if desired)
  - Open `Settings`. Click your profile picture in the top-right corner of GitHub and select `Settings`.
  - Go to `Public Profile`. In the left sidebar, click `Public profile` (this is usually the default tab).
  - Uncheck `Private Profile`. Scroll down to the `Contributions & Activity` section and uncheck `Make profile private and hide activity`.
  - Save Changes. Click `Update preferences`.

(Note: Making your profile public only reveals your activity feed, contribution graph, and follower counts. Any private repositories you own will remain completely hidden unless you manually change their individual visibility to public.)

## GitHub References

- [What is GitHub? (Coursera)](https://www.coursera.org/articles/what-is-github)
- [Get started with GitHub (Happy Git with R)](https://happygitwithr.com/usage-intro#usage-intro)
- [Git and GitHub Troubleshooting](https://happygitwithr.com/troubleshooting)
- [Install Git for Windows (Git-SCM)](https://git-scm.com/install/windows)
- [Install Git (Git Guides)](https://github.com/git-guides/install-git)
- GitHub Profile
  - [About Your Profile](https://docs.github.com/articles/about-your-profile)
  - [Setting Your Profile to Private](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/setting-your-profile-to-private)
  - [Sharing Your Activity Publicly](https://docs.github.com/articles/sharing-your-activity-publicly)
  - [Making your profile private](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/setting-your-profile-to-private)
