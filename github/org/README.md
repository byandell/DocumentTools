---
title: "Team with Orgs"
parent: "Share via GitHub"
nav_order: 1
has_children: true
permalink: /github/org/
redirect_from:
  - /github/org.html
---

# Team with Orgs

[GitHub Organizations](https://docs.github.com/organizations)
allow teams (or an individual like me) to collaborate on related repositories.
Think of these as publishing and organizing vehicles for collectives
or federations.
The organization `owner`(s) manage `member`(s) and repositories (repos).
Each repo can be `public` or `private`, and members can have one of 5 `permission` levels
with increasing level of control/danger: read, triage, write, maintain or admin.
Organization and repo membership are managed, respectively,
with the `Settings` menu in the upper right-hand corner.
The [GitHub Organization References](#github-organization-references) on GitHub are quite good;
here I include practical setup guides as well as a history of
[My GitHub Organizations](#my-github-organizations).

- [My GitHub Organizations](#my-github-organizations)
- [Organization Profile README](#organization-profile-readme)
- [Organization Authorization (OAuth)](#organization-authorization-oauth)
- [Move a GitHub User Account to an Organization](#move-a-github-user-account-to-an-organization)
- [GitHub Organization References](#github-organization-references)
- Additional Pages
  - [Org Profile, Pins & Hub](profile.md)
  - [Org OAuth & Push Access](oauth.md)

## My GitHub Organizations

I belong to a variety of
[GitHub Organizations](https://github.com/settings/organizations):

- My Organizations
  - [byandell-envsys](https://github.com/byandell-envsys)
  - [byandell-sysgen](https://github.com/byandell-sysgen)
  - [byandell-syseth](https://github.com/byandell-syseth) ([hub](https://byandell-syseth.github.io/))
- UW-Madison Organizations:
  - [UW-Madison Data Science Institute (DSI)](https://github.com/UW-Madison-DSI)
  - [UW-Madison Data Science Hub](https://github.com/UW-Madison-DataScience)
- CU-Boulder Environmental Organizations:
  - [Environmental Data Science Innovation and Impact Lab (ESIIL)](https://github.com/cu-esiil)
  - [ESIIL Education](https://github.com/cu-esiil-edu)
  - [Earth Analytics Education Program (Earth Lab)](https://github.com/earthlab-education)
- Oglala Lakota College (OLC)
  - [OLC Geospatial Data Science Hub](https://github.com/olc-techsupport)

## Organization Profile README

An optional public `.github` repository with `profile/README.md` renders at the top of `https://github.com/<org>`, pairing with your organization's Website URL, pinned repositories, and `<org>.github.io` GitHub Pages hub. For examples (`byandell-envsys`, `byandell-sysgen`, `byandell-syseth`), `gh` CLI automation, and pinning steps, see [Org Profile, Pins & Hub](profile.md).

## Organization Authorization (OAuth)

GitHub organizations block unapproved third-party OAuth apps by default, which can cause HTTPS pushes from IDEs to fail with permission or fork prompts. For the quick SSH remote fix and org-level OAuth approval steps, see [Org OAuth & Push Access](oauth.md).

## Move a GitHub User Account to an Organization

GitHub deprecated the direct conversion of personal user accounts into organizations on January 12, 2026, replacing it with the **Move work to an organization** workflow. For the full step-by-step guide (including freeing up your personal username, GHES 3.20 and issue-assignee caveats, and repository rename/transfer checklists), see [Move a Repo](../move/README.md#scenario-c-move-a-personal-accounts-work-to-an-organization).

## GitHub Organization References

- [How to Create a GitHub Organization From Scratch (GeeksforGeeks)](https://www.geeksforgeeks.org/git/how-to-create-github-organization-from-scratch/)
- [What Are GitHub Organizations and Should You Use One? (How-To Geek)](https://www.howtogeek.com/devops/what-are-github-organizations-and-should-you-use-one/)
- [GitHub Organizations and Teams Documentation (GitHub)](https://docs.github.com/organizations)
- [Managing an organization (git-scm.com)](https://git-scm.com/book/en/v2/GitHub-Managing-an-organization.html)
- [Move a Repo (Migration References)](../move/README.md#references)
