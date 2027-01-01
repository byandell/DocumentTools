---
title: "Org OAuth & Push Access"
parent: "Team with Orgs"
grand_parent: "Share via GitHub"
nav_order: 2
---

# Org OAuth & Push Access

GitHub organizations block unapproved third-party OAuth apps by default, which can cause HTTPS pushes from IDEs to report missing push permissions and offer to fork.

**Prompts:**

- Fix github sync issue: You don't have permissions to push to "byandell-sysgen/qtlnet" on GitHub. Would you like to create a fork and push to it instead?
- I don't see "Applications" on <https://github.com/organizations/byandell-sysgen/settings/profile>

**Responses:**

## Root Cause

- `byandell-sysgen/qtlnet` is hosted under a **GitHub Organization** (`byandell-sysgen`, active and not archived).
- Your local `origin` remote was configured with **HTTPS** (`https://github.com/byandell-sysgen/qtlnet.git`), which routes sync/push in the IDE through its GitHub OAuth app. GitHub organizations block unapproved third-party OAuth apps by default, causing the IDE to report no push permission and offer to fork.
- Meanwhile, your SSH key is already authenticated to GitHub as `byandell` (`ssh -T git@github.com` confirmed: `Hi byandell! You've successfully authenticated`).

## Repo Fix Applied

- Updated `.git/config` in the local clone to switch `origin` from HTTPS to SSH:

  ```text
  git@github.com:byandell-sysgen/qtlnet.git
  ```

- Verified read-only connectivity via `git ls-remote origin`, which resolved `refs/heads/master` cleanly over SSH.

You can now stage, commit, and sync/push directly to `byandell-sysgen/qtlnet` from the IDE or terminal (no fork needed).

Switching `origin` to SSH `git@github.com:byandell-sysgen/qtlnet.git` bypasses OAuth app restrictions, so `git push` / IDE sync should work without changing any GitHub web settings.

## Organization-level Fix

> **Optional (for other HTTPS repos in `byandell-sysgen`)**: If you also want HTTPS/OAuth syncing in the IDE to work for other repositories in the `byandell-sysgen` organization without switching each one to SSH, go to GitHub → **Settings → Applications → Authorized OAuth Apps** → select your IDE's GitHub OAuth app → click **Grant** next to `byandell-sysgen` (or adjust **Third-party access → OAuth application policy** in the `byandell-sysgen` organization settings).

**"Applications"** is in your **Personal** GitHub settings, not on the **Organization** settings page. Here are the two exact places:

### Option 1 — Right on the `byandell-sysgen` Organization Settings page you have open

1. In the left sidebar under **Third-party Access**, click **OAuth app policy** (`https://github.com/organizations/byandell-sysgen/settings/oauth_application_policy`).
2. Approve any pending OAuth app requests (click **Review** → **Grant access**), or remove OAuth app access restrictions for the org if you prefer.

### Option 2 — From your Personal GitHub Settings (to grant a specific IDE app)

1. Click your **profile avatar** (top-right corner of GitHub) → **Settings**.
2. In the left sidebar under **Integrations**, click **Applications** → open the **Authorized OAuth Apps** tab.
3. Click your IDE's OAuth app (e.g., **Visual Studio Code** / **GitHub for VS Code**) → under **Organization access**, click **Grant** next to `byandell-sysgen`.
