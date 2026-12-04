---
title: "Collaborate with GitHub Organizations"
parent: "Share Projects with GitHub"
nav_order: 1
---

# Collaborate with GitHub Organizations

[GitHub Organizations](https://docs.github.com/organizations)
allow teams (or an individual like me) to collaborate on related repositories.
Think of these as publishing and organizing vehicles for collectives
or federations.
The organization `owner`(s) manage `member`(s) and repositories (repos).
Each repo can be `public` or `private`, and members can have one of 5 `permission` levels
with increasing level of control/danger: read, triage, write, maintain or admin.
Organization and repo membership are managed, respectively,
with the `Settings` menu in the upper right-hand corner.
The [GitHub Organizations References](#github-organizations-references) on GitHub are quite good;
here I include some things that I have encountered as well as a history of
[My GitHub Organizations](#my-github-organizations).

- [My GitHub Organizations](#my-github-organizations)
- [Organization Profile README](#organization-profile-readme)
- [Move a GitHub User Account to an Organization](#move-a-github-user-account-to-an-organization)
- [Organization Authorization (OAuth)](#organization-authorization-oauth)
- [GitHub Organizations References](#github-organizations-references)

## My GitHub Organizations

I belong to a variety of
[GitHub Organizations](https://github.com/settings/organizations):

- My Organizations
  - [byandell-envsys](https://github.com/byandell-envsys)
  - [byandell-sysgen](https://github.com/byandell-sysgen)
- UW-Madison Organizations:
  - [UW-Madison Data Science Institut (DSI](https://github.com/UW-Madison-DSI)
  - [UW-Madison Data Science Hub](https://github.com/UW-Madison-DataScience)
- CU-Boulder Environmental Organizations:
  - [Environmental Data Science Innovation and Impact Lab (ESIIL)](https://github.com/cu-esiil)
  - [ESIIL Education](https://github.com/cu-esiil-edu)
  - [Earth Analytics Education Program (Earth Lab)](https://github.com/earthlab-education)
- Oglala Lakota College (OLC)
  - [OLC Geospatial Data Science Hub](https://github.com/olc-techsupport)

## Organization Profile README

An optional special repo in an organization, `.github`, can be used to provide an organization-level README and default settings.
I use mine to provide a brief introduction to an organization and links to its resources.
For instance, see the
`.github/README.md`
file in my
[byandell-envsys](https://github.com/byandell-envsys)
and
[byandell-sysgen](https://github.com/byandell-sysgen)
repositories.
The
[`envsys` README.md](https://github.com/byandell-envsys/.github/blob/main/profile/README.md)
is very simple, providing a one-paragraph intro and links to resources.
In contrast, the
[`sysgen` README.md](https://github.com/byandell-sysgen/.github/blob/main/profile/README.md)
has dropdown sections to help
organize multiple repos.
This is done with old style HTML code:

```
<details>
<summary>QTL Repos</summary>
<br>
...
</details>
```

## Organization Authorization (OAuth)

**Prompts:**

- Fix github sync issue: You don't have permissions to push to "byandell-sysgen/qtlnet" on GitHub. Would you like to create a fork and push to it instead?
- I don't see "Applications" on <https://github.com/organizations/byandell-sysgen/settings/profile>

**Responses:**

### Root Cause

- `byandell-sysgen/qtlnet` is hosted under a **GitHub Organization** (`byandell-sysgen`, active and not archived).
- Your local `origin` remote was configured with **HTTPS** (`https://github.com/byandell-sysgen/qtlnet.git`), which routes sync/push in the IDE through its GitHub OAuth app. GitHub organizations block unapproved third-party OAuth apps by default, causing the IDE to report no push permission and offer to fork.
- Meanwhile, your SSH key is already authenticated to GitHub as `byandell` (`ssh -T git@github.com` confirmed: `Hi byandell! You've successfully authenticated`).

### Repo Fix Applied

- Updated [`.git/config`](file:///Users/brianyandell/Documents/Research/byandell-sysgen/qtlnet/.git/config#L8-L10) to switch `origin` from HTTPS to SSH:

  ```text
  git@github.com:byandell-sysgen/qtlnet.git
  ```

- Verified read-only connectivity via `git ls-remote origin`, which resolved `refs/heads/master` cleanly over SSH.

You can now stage, commit, and sync/push directly to `byandell-sysgen/qtlnet` from the IDE or terminal (no fork needed).

Switching `origin` to SSH `git@github.com:byandell-sysgen/qtlnet.git` bypasses OAuth app restrictions, so `git push` / IDE sync should work without changing any GitHub web settings.

### Organization-level Fix

> **Optional (for other HTTPS repos in `byandell-sysgen`)**: If you also want HTTPS/OAuth syncing in the IDE to work for other repositories in the `byandell-sysgen` organization without switching each one to SSH, go to GitHub → **Settings → Applications → Authorized OAuth Apps** → select your IDE's GitHub OAuth app → click **Grant** next to `byandell-sysgen` (or adjust **Third-party access → OAuth application policy** in the `byandell-sysgen` organization settings).

**"Applications"** is in your **Personal** GitHub settings, not on the **Organization** settings page. Here are the two exact places:

#### Option 1 — Right on the `byandell-sysgen` Organization Settings page you have open

1. In the left sidebar under **Third-party Access**, click **OAuth app policy** (`https://github.com/organizations/byandell-sysgen/settings/oauth_application_policy`).
2. Approve any pending OAuth app requests (click **Review** → **Grant access**), or remove OAuth app access restrictions for the org if you prefer.

#### Option 2 — From your Personal GitHub Settings (to grant a specific IDE app)

1. Click your **profile avatar** (top-right corner of GitHub) → **Settings**.
2. In the left sidebar under **Integrations**, click **Applications** → open the **Authorized OAuth Apps** tab.
3. Click your IDE's OAuth app (e.g., **Visual Studio Code** / **GitHub for VS Code**) → under **Organization access**, click **Grant** next to `byandell-sysgen`.

## Move a GitHub User Account to an Organization

GitHub deprecated the direct conversion of personal user accounts into organizations on January 12, 2026. Instead, you must keep your personal account and use GitHub's Move work flow to migrate your repositories into a new or existing organization.

### 1. Keep Your Original Username (Optional)

If you want your new organization to have your current personal username, free up the handle first:

- Go to your **Settings > Account**.
- Change your personal account username to something else. (Your old username will then become available for the organization.)

### 2. Move Your Work to an Organization

Use the built-in migration tool on GitHub.com to create the organization and transfer your repositories in one step:

1. Click your profile picture in the upper-right corner and select **Settings**.
2. In the left sidebar under **Access**, click **Organizations** (or **SSO and organizations**).
3. Under the **Move to an organization** section, click **Move work to an organization**.
4. Select the repositories and projects you want to transfer.
5. Choose an existing organization or follow the prompts to create a new organization (entering your desired organization name, contact email, and plan).
6. Click **Move to an organization** to complete the transfer.

### Important Caveats

- **GitHub Enterprise Server (GHES) Users**: If you are on a self-hosted Enterprise Server (such as GHES 3.20), the "Move work" feature is unavailable. You can still use the legacy **Turn USERNAME into an organization** option under **Settings > Organizations** after creating a separate secondary personal account to act as the organization owner.
- **Issue Assignees**: If you are migrating team repositories, invite your collaborators to the new organization before transferring the repositories, or their issue assignments will be cleared.

## GitHub Organization References

- [How to Create a GitHub Organization From Scratch (GeeksforGeeks)](https://www.geeksforgeeks.org/git/how-to-create-github-organization-from-scratch/)
- [What Are GitHub Organizations and Should You Use One? (How-To Geek)](https://www.howtogeek.com/devops/what-are-github-organizations-and-should-you-use-one/)
- [GitHub Organizations and Teams Documentation (GitHub)](https://docs.github.com/organizations)
- [Managing an organization (git-scm.com)](https://git-scm.com/book/en/v2/GitHub-Managing-an-organization.html)
- Moving or Transferring a GitHub Organization
  - [GitHub Docs: Moving Your Work to an Organization](https://docs.github.com/en/account-and-profile/how-tos/account-management/moving-your-work-to-an-organization)
  - [GitHub Changelog: Deprecation of User-to-Organization Account Transformation (Jan 12, 2026)](https://github.blog/changelog/2026-01-12-deprecation-of-user-to-organization-account-transformation/)
  - [GitHub Enterprise Server 3.20 Docs: Converting a User into an Organization](https://docs.github.com/en/enterprise-server@3.20/account-and-profile/how-tos/account-management/converting-a-user-into-an-organization)
  - [GitHub Community Discussion: Issue Assignees During Repository Transfer](https://github.com/orgs/community/discussions/188479)
  - [YouTube Walkthrough: Moving Work to a GitHub Organization](https://www.youtube.com/watch?v=sp5zpuG6_bA&t=1)
