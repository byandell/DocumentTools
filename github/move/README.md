---
title: "Move or Rename a GitHub Repo"
parent: "Share Projects with GitHub"
nav_order: 2
has_children: true
permalink: /github/move/
---

# Move or Rename a GitHub Repo

A practical guide and checklist for renaming repositories, transferring ownership between accounts, or moving personal repositories into a [GitHub Organization](../org.md) without broken links, deployment failures, or 404 errors on GitHub Pages.

- [Overview and Scenarios](#overview-and-scenarios)
  - [Challenges and Failure Modes](#challenges-and-failure-modes)
- [Migration Checklists](#migration-checklists)
  - [Scenario A: Repository Renaming](#scenario-a-repository-renaming)
  - [Scenario B: Single-Repository Ownership Transfer](#scenario-b-single-repository-ownership-transfer)
  - [Scenario C: Move a Personal Account's Work to an Organization](#scenario-c-move-a-personal-accounts-work-to-an-organization)
- [References](#references)
- Additional Pages
  - [Links, Sync & Redirect Stubs](links_redirects.md)
  - [Apps & CI/CD Resilience](apps_ci.md)
  - [Back-Tracing Inbound Links Across Repositories](../../prompts/check_links.md#back-tracing-inbound-links-across-repositories)

---

## Overview and Scenarios

Moving a repository typically involves one or more of three scenarios:

A. **Repository Renaming** (e.g., `byandell/Documentation` → `byandell/DocumentTools`): Changing the repository name while retaining the same owner account.
B. **Single-Repository Ownership Transfer** (e.g., `byandell/MafADiscovery` → `lab-org/MafADiscovery`): Transferring an individual repository to another personal account or organization.
C. **Moving a Personal Account's Work to an Organization**: Migrating multiple repositories and projects from a personal account into a new or existing organization using GitHub's *Move work to an organization* workflow.

For a concrete example of scenario B,

- <https://github.com/byandell/MafADiscovery>

is a pass-through to

- <https://github.com/Chalab2022/MafADiscovery>,

which makes sure that

- <https://byandell.github.io/MafADiscovery>

immediately gets redirected to

- <https://chalab2022.github.io/MafADiscovery>.

With proper prep, you can accomplish this move in a few minutes with only a name change in one file.
A similar but simpler process was used to move
<https://github.com/byandell/Documentation>
to
<https://github.com/byandell/DocumentTools>
under scenario A.

### Challenges and Failure Modes

| Challenge Area | Symptoms if Unprepared | Root Cause |
| :--- | :--- | :--- |
| **GitHub Pages Divergence** | Broken documentation or 404 errors for external visitors. | While GitHub sets up temporary HTTP redirects for repository code (`github.com/old/repo` → `github.com/new/repo`), **GitHub Pages URLs (`old.github.io/old_repo`) do not redirect** once pages are rebuilt or namespaces change. |
| **Markdown Source Link Fragility** | Links to guides fail when readers browse source files directly on GitHub. | Relative links to rendered HTML pages (e.g., `[User Guide](user_guide.html)`) produce 404 errors in GitHub's raw markdown viewer because GitHub only serves source files, not compiled web assets. |
| **Compiled Website Relative Pathing** | Deployed documentation links break when previewed locally or offline. | Hardcoded absolute URLs (`https://old.github.io/repo/docs/...`) prevent local preview servers and static builds from resolving internal pages relatively. |
| **Project & IDE Containers** | RStudio / IDE configurations break or refer to obsolete projects. | Project descriptor files (such as `Documentation.Rproj`) fail to track the new repository naming. |
| **Application Runtime Navigation** | Help/Guide buttons in Shiny/web apps point to obsolete URLs. | Hardcoded URLs in the application UI fail to track the new hosting namespace. |
| **CI/CD Pipeline Lock-In** | Automated deployments fail or publish to incorrect locations. | Workflows with hardcoded organization or repository names fail upon transfer or rename. |
| **Issue Assignee Loss** | Collaborator issue assignments disappear during org migration. | Transferring team repositories before inviting collaborators to the destination organization clears their issue assignments. |

To address these sustainably, decouple repository identity into a single source of truth ([Links, Sync & Redirect Stubs](links_redirects.md)) and keep web apps and GitHub Actions owner/repo-agnostic ([Apps & CI/CD Resilience](apps_ci.md)).

---

## Migration Checklists

### Scenario A: Repository Renaming

For renaming `owner/old_repo` → `owner/new_repo`:

#### Phase 1: Pre-Rename Local Configuration

1. **Update Root Configuration**:
   - For Jekyll sites: Update `_config.yml` (`baseurl: "/<new_repo>"`, `title`, and external links).
   - For R/Shiny sites: Update `config.R` (`repo = "<new_repo>"`).
2. **Rename Project Container**:
   - Rename `<old_repo>.Rproj` to `<new_repo>.Rproj`.
3. **Synchronize Documentation Links**:
   - Run `sync_markdown_links()` or the Python sync utility in [Links, Sync & Redirect Stubs](links_redirects.md#automated-markdown-link-synchronization).
   - Update governance files (`AGENTS.md`, `DEVELOPER.md`, `README.md`).
4. **Recompile Documentation & Verify**:
   - Recompile slides or site assets (`quarto render`).
   - Run link health checks (`python3 scripts/check_links.py`).
5. **Commit & Push Prepared Changes**:
   - Push all updated files to the current remote repository on GitHub before renaming.

#### Phase 2: Execute GitHub Rename (Web UI)

1. On GitHub, navigate to **Settings → General**.
2. Under **Repository name**, enter the new repository name and click **Rename**.
3. GitHub automatically updates GitHub Pages publishing to `https://<owner>.github.io/<new_repo>/`.

#### Phase 3: Post-Rename Local Alignment

1. **Update Local Git Remote**:

   ```bash
   git remote set-url origin https://github.com/<owner>/<new_repo>.git
   git remote -v
   ```

2. **(Optional) Rename Local Clone Directory**:

   ```bash
   cd ..
   mv <old_repo> <new_repo>
   cd <new_repo>
   ```

#### Phase 4: Deploy Legacy Redirect Stub Repository (Prevent 404s)

1. Create a new public repository on GitHub named `<old_repo>`.
2. Commit `index.html` and `404.html` as detailed in [Preserving Legacy URLs: The Redirect Stub Repository Pattern](links_redirects.md#preserving-legacy-urls-the-redirect-stub-repository-pattern).
3. Enable GitHub Pages on the stub repository (**Settings → Pages** → Deploy from branch `main` / `/ (root)`).
4. Visit `https://<owner>.github.io/<old_repo>/` to confirm instant redirection to `https://<owner>.github.io/<new_repo>/`.

#### Phase 5: Back-Trace Inbound Links

Search your other repositories and local clones for stale URLs pointing to `<old_repo>` using [Back-Tracing Inbound Links Across Repositories](../../prompts/check_links.md#back-tracing-inbound-links-across-repositories).

---

### Scenario B: Single-Repository Ownership Transfer

For transferring `old_owner/repo` → `new_owner/repo`:

1. **Pre-Transfer Configuration**: Update `config.R` (`owner = "new-owner"`) or `_config.yml`, and run `sync_markdown_links()`. Commit and push to `origin/main`.
2. **Invite Collaborators First (If Transferring to an Organization)**: Ensure team members are already members of the destination organization so issue assignees are preserved.
3. **GitHub Transfer (Web UI)**: Navigate to **Settings → General → Danger Zone → Transfer ownership** and confirm the transfer.
4. **Post-Transfer Verification**:
   - Verify GitHub Pages settings (**Settings → Pages**).
   - Trigger deployment workflow under the **Actions** tab.
   - Update local git remote:

     ```bash
     git remote set-url origin https://github.com/<new_owner>/<repo>.git
     ```

   - If pushing via an IDE to a GitHub Organization reports permission errors, switch the remote to SSH or approve the OAuth app (see [Organization Authorization (OAuth)](../org.md#organization-authorization-oauth)).

---

### Scenario C: Move a Personal Account's Work to an Organization

GitHub deprecated the direct conversion of personal user accounts into organizations on January 12, 2026. Instead, keep your personal account and use [GitHub's **Move work** flow](../org.md#move-a-github-user-account-to-an-organization)
to migrate repositories into a new or existing organization.

#### 1. Keep Your Original Username (Optional)

If you want your new organization to use your current personal username, free up the handle first:

- Go to **Settings → Account**.
- Change your personal account username to something else. Your old username becomes available for the organization.

#### 2. Move Your Work to an Organization

Use the built-in migration tool on GitHub.com to create the organization and transfer repositories in one step:

1. Click your profile picture in the upper-right corner and select **Settings**.
2. In the left sidebar under **Access**, click **Organizations** (or **SSO and organizations**).
3. Under **Move to an organization**, click **Move work to an organization**.
4. Select the repositories and projects you want to transfer.
5. Choose an existing organization or follow the prompts to create a new organization (entering your desired organization name, contact email, and plan).
6. Click **Move to an organization** to complete the transfer.

#### Important Caveats

- **GitHub Enterprise Server (GHES) Users**: On self-hosted Enterprise Server (such as GHES 3.20), the *Move work* feature is unavailable. Use the legacy **Turn USERNAME into an organization** option under **Settings → Organizations** after creating a secondary personal account to act as the organization owner.
- **Issue Assignees**: When migrating team repositories, invite collaborators to the new organization *before* transferring the repositories, or their issue assignments will be cleared.
- **Post-Transfer Cleanup**: Update local remotes (`git remote set-url origin ...`), verify GitHub Pages URLs, and check IDE OAuth/SSH settings ([Organization Authorization (OAuth)](../org.md#organization-authorization-oauth)).

---

## References

- [GitHub Docs: Moving Your Work to an Organization](https://docs.github.com/en/account-and-profile/how-tos/account-management/moving-your-work-to-an-organization)
- [GitHub Changelog: Deprecation of User-to-Organization Account Transformation (Jan 12, 2026)](https://github.blog/changelog/2026-01-12-deprecation-of-user-to-organization-account-transformation/)
- [GitHub Enterprise Server 3.20 Docs: Converting a User into an Organization](https://docs.github.com/en/enterprise-server@3.20/account-and-profile/how-tos/account-management/converting-a-user-into-an-organization)
- [GitHub Community Discussion: Issue Assignees During Repository Transfer](https://github.com/orgs/community/discussions/188479)
- [YouTube Walkthrough: Moving Work to a GitHub Organization](https://www.youtube.com/watch?v=sp5zpuG6_bA&t=1)
