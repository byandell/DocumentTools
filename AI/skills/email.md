---
title: "Share a Skill by Email"
parent: "Launch Skills"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 6
---

# Share a Skill by Email

This page provides a ready-to-send email template for sharing a graduated Agent Skill from [`byandell/DocumentSkills`](https://github.com/byandell/DocumentSkills) alongside its narrative guide in [`DocumentTools`](https://byandell.github.io/DocumentTools), illustrated with [`video-outline`](https://github.com/byandell/DocumentSkills/tree/main/skills/video-outline).

> **Before sending:** Push any pending commits in both `DocumentSkills` and `DocumentTools` so the GitHub skill links and GitHub Pages guides resolve live.

- [Draft Email: Sharing `video-outline`](#draft-email-sharing-video-outline)
- [Quick URL Reference (`video-outline`)](#quick-url-reference-video-outline)
- [Adapting for Another Skill](#adapting-for-another-skill)
- [Related Pages](#related-pages)

---

## Draft Email: Sharing `video-outline`

**Subject:** Reusable AI Agent Skill for Outlining YouTube Videos (`video-outline`)

> Hi [Name / Team],
>
> I put together a reusable AI Agent Skill called **`video-outline`** that turns YouTube videos or webinar series into structured, timestamped Markdown outlines (with speakers, clickable `&t=...s` deep links, Q&A breakdowns, glossary, notable quotes, and optional in-place YouTube player seeking for Just-the-Docs GitHub Pages sites).
>
> **1. Workflow Guide & Live Example (`DocumentTools`)**
> - **Step-by-step narrative guide** (including `yt-dlp`/`jq` commands, embedded player setup, and copyright/transcript hygiene): [DocumentTools/guides/video/](https://byandell.github.io/DocumentTools/guides/video/)
> - **Live working example** (embedded players + live speaker/timestamp seeking): [pfGuides/video](https://byandell.github.io/pfGuides/video)
>
> **2. Executable Agent Skill (`DocumentSkills`)**
> - **`video-outline` skill folder on GitHub** (self-contained `SKILL.md`, WebVTT normalizer script `scripts/normalize_vtt.py`, outline template, and optional `assets/head_custom.html` snippet): [DocumentSkills/skills/video-outline](https://github.com/byandell/DocumentSkills/tree/main/skills/video-outline)
> - **Full lightweight skills repo (`< 1 MB`)** — works with Antigravity, Claude Code, Codex, Cursor, Gemini CLI, and GitHub Copilot: [byandell/DocumentSkills](https://github.com/byandell/DocumentSkills)
>
> **3. How to Try It**
> - **Single skill only**: Copy the `skills/video-outline/` folder into your project's `.agents/skills/` directory.
> - **Documentation bundle (`docs` preset)**: Clone [byandell/DocumentSkills](https://github.com/byandell/DocumentSkills) and attach the `docs` preset ([DocumentSkills/presets/docs.json](https://github.com/byandell/DocumentSkills/blob/main/presets/docs.json)), which includes `video-outline` alongside link-checking and Markdown/Quarto skills.
> - **Setup instructions** (macOS/Linux and Windows): [DocumentTools/AI/skills/companion/](https://byandell.github.io/DocumentTools/AI/skills/companion/)
>
> *(Note: Running the workflow locally requires `yt-dlp` and `jq` to pull captions without downloading video files.)*
>
> Best,  
> Brian

---

## Quick URL Reference (`video-outline`)

| Purpose | Link |
| :--- | :--- |
| **`video-outline` skill folder** | [DocumentSkills/skills/video-outline](https://github.com/byandell/DocumentSkills/tree/main/skills/video-outline) |
| **`video-outline` `SKILL.md` directly** | [DocumentSkills/skills/video-outline/SKILL.md](https://github.com/byandell/DocumentSkills/blob/main/skills/video-outline/SKILL.md) |
| **`docs` preset (`presets/docs.json`)** | [DocumentSkills/presets/docs.json](https://github.com/byandell/DocumentSkills/blob/main/presets/docs.json) |
| **`DocumentSkills` repo** | [byandell/DocumentSkills](https://github.com/byandell/DocumentSkills) |
| **Workflow guide (`DocumentTools`)** | [DocumentTools/guides/video/](https://byandell.github.io/DocumentTools/guides/video/) |
| **Skill attachment guide (`DocumentTools`)** | [DocumentTools/AI/skills/companion/](https://byandell.github.io/DocumentTools/AI/skills/companion/) |
| **Live example (`pfGuides`)** | [pfGuides/video](https://byandell.github.io/pfGuides/video) |

---

## Adapting for Another Skill

To share any other graduated skill from [DocumentTools Companion Skills](companion.md#active-graduated-skills-14-skills-in-documentskills), swap three links:

1. **Skill folder**: `https://github.com/byandell/DocumentSkills/tree/main/skills/<skill-name>`
2. **Matching preset**: `https://github.com/byandell/DocumentSkills/blob/main/presets/<preset>.json` (`core`, `docs`, `repo`, or `r-dev`)
3. **Companion guide**: the published `https://byandell.github.io/DocumentTools/...` page listed in the catalog table.

---

## Related Pages

- [Launch Skills](README.md) — Core Agent Skills concepts and documentation map.
- [DocumentTools Companion Skills](companion.md) — Active catalog of all 14 graduated skills, presets, and attachment recipes.
- [Video Outline Capture Workflow](../../guides/video.md) — Full narrative workflow and embedded player instructions.
