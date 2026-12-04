---
title: "Video Outline Capture Workflow"
parent: "Create Guides"
nav_order: 2
---

# Video Outline Capture Workflow

A generic, portable workflow for capturing structured, timestamped Markdown outlines from YouTube videos or webinar series using local CLI tools (`yt-dlp`, `jq`, and Python).

- [Reusable Prompt Template](#reusable-prompt-template)
- [Workflow Steps](#workflow-steps)
  - [1. Extract Metadata and Captions (`yt-dlp`)](#1-extract-metadata-and-captions-yt-dlp)
  - [2. Normalize Rolling WebVTT Captions](#2-normalize-rolling-webvtt-captions)
  - [3. Draft Structured Markdown Outlines](#3-draft-structured-markdown-outlines)
  - [4. Verify Before Wrapping Up](#4-verify-before-wrapping-up)
- [WebVTT Usage, Copyright & Attribution Considerations](#webvtt-usage-copyright--attribution-considerations)
  - [How `*.vtt` Files Are Used](#how-vtt-files-are-used)
  - [Copyright, Platform & Attribution Constraints](#copyright-platform--attribution-constraints)
  - [Recommended Repository Policy](#recommended-repository-policy)

## Reusable Prompt Template

Start a new video-outlining task with a prompt such as:

> Create a plan to capture outlines of the videos linked in `<path>/README.md` with clickable timestamps and supporting reference features (speakers, Q&A breakdown, mentioned organizations/programs, acronyms glossary, notable quotes, and connections to this repository).

Common decisions to confirm before running:

- **Transcript retention**: Keep raw `.vtt` and normalized `.txt` transcripts locally (gitignored) vs. tracked in Git (see [Copyright, Platform & Attribution Constraints](#copyright-platform--attribution-constraints)).
- **Output filenames**: Choose a clear naming pattern (e.g., `<topic>1.md`, `<topic>2.md`).
- **Navigation**: Whether to link the video folder from the repository's root `README.md`.

## Workflow Steps

### 1. Extract Metadata and Captions (`yt-dlp`)

Fetch video metadata JSON and English captions (preferring manual subtitles and falling back to auto-generated WebVTT) without downloading video files:

```bash
yt-dlp --write-info-json --write-sub --write-auto-sub \
  --sub-lang en --sub-format vtt --skip-download \
  -P video/transcripts -o '%(id)s.%(ext)s' \
  '<YOUTUBE_URL_1>' '<YOUTUBE_URL_2>' '<YOUTUBE_URL_3>'
```

Inspect key metadata fields with `jq`:

```bash
jq '{id, title, upload_date, duration, duration_string, channel, chapters, subtitles_keys: (.subtitles | keys), auto_keys: (.automatic_captions | keys | map(select(startswith("en")))), description}' video/transcripts/*.info.json
```

*Tip*: Save a compact `video/transcripts/metadata.json` containing durable fields (`id`, `title`, `url`, `channel`, `upload_date`, `duration`, `duration_string`, `description`, `chapters`, `caption_type`), then remove the bulky `*.info.json` files (~500 KB+ each) so expiring YouTube CDN format URLs are not committed to Git.

*Fallback*: If a video has no YouTube captions, download audio only (`yt-dlp -x --audio-format m4a`) and transcribe locally before proceeding.

### 2. Normalize Rolling WebVTT Captions

YouTube auto-generated `.vtt` files repeat lines across rolling cues and embed inline timing tags (`<00:00:01.234><c>`). Strip HTML/WebVTT tags, deduplicate consecutive or overlapping lines, and group segments into ~30-second `[HH:MM:SS]` blocks to produce clean, auditable `.txt` transcripts (`part<N>_<id>.txt`).

### 3. Draft Structured Markdown Outlines

For each video, generate a Markdown guide containing:

- **Metadata header** (video link, channel, upload date, duration, caption source, series navigation)
- **Executive Summary** (1 concise paragraph)
- **Speakers & Panelists** (roles, affiliations, and auto-caption spelling notes)
- **Timestamped Outline** with clickable YouTube deep links (`https://www.youtube.com/watch?v=<id>&t=<seconds>s`)
- **Q&A / Interactive Exchanges Breakdown**
- **Key Themes & Takeaways**
- **Mentioned Organizations, Programs & Resources** (with timestamps; never invent unverified URLs)
- **Acronyms & Terms Glossary**
- **Notable Quotes** (lightly cleaned from captions, with timestamps and speaker attribution)
- **Connections to Repository / Project Themes**

### 4. Verify Before Wrapping Up

- Confirm every `&t=<seconds>s` parameter matches its displayed `HH:MM:SS` timestamp and falls within `[0, duration]` from `metadata.json`.
- Confirm every Markdown file has a single `#` H1 title and valid relative links.
- Spot-check speaker names, organization spellings, acronyms, and metadata discrepancies (e.g., substitute speakers) against the normalized transcripts.

## WebVTT Usage, Copyright & Attribution Considerations

*(General guidance, not formal legal advice.)*

### How `*.vtt` Files Are Used

`*.vtt` ([WebVTT](https://www.w3.org/TR/webvtt1/)) is the standard plain-text subtitle/caption format used by HTML5 `<video>` players, YouTube, VLC, and video editors. Each entry pairs a `start --> end` timestamp with caption text (YouTube's auto-generated `.vtt` files also embed word-level `<00:00:01.234><c>` timing tags).

Practical uses include:

- **Playback & accessibility**: Loading captions into an HTML5 `<video>` (`<track>`), VLC, or a video editor alongside a video file.
- **Re-processing without re-downloading**: Converting to `.srt`, re-chunking into different timestamp intervals, or building a search index (e.g., SQLite FTS5) from exact millisecond timings.
- **Auditing**: Verifying exact wording and timestamps behind an outline or quote.

For human reading and LLM analysis, normalized `.txt` transcripts (~65–80 KB per 90-minute video) are far more compact and readable than raw `.en.vtt` files (~600–725 KB).

### Copyright, Platform & Attribution Constraints

- **Copyright on full transcripts vs. outlines**:
  - Publicly posted or grant-funded videos are **not** automatically public domain (unlike works created directly by U.S. federal employees). Under YouTube's standard license, the channel and/or speakers retain copyright in the spoken content.
  - **Outlines & summaries**: Transformative, non-commercial educational summaries with short attributed quotes and deep links back to the source videos fit comfortably within typical **fair use** and drive viewers to the original channel.
  - **Full verbatim transcripts (`*.vtt`, `*.txt`)**: Redistributing complete verbatim transcripts in a **public** repository reproduces the entire spoken work and carries higher copyright risk without explicit permission or an open license (e.g., Creative Commons).
- **YouTube Terms of Service**: YouTube's ToS restrict redistributing scraped or downloaded assets outside YouTube's player or API. Using captions locally to draft notes is routine; hosting raw YouTube `.vtt` files publicly in Git is more likely to raise ToS issues.
- **Community, Consent & Accuracy**: Live webinars often include personal stories, community or Indigenous knowledge, and auto-caption errors on proper nouns. Keeping raw auto-captioned transcripts local unless reviewed and approved by the host/speakers respects consent and accuracy.

### Recommended Repository Policy

- **Track in Git**: Outlines, series hub `README.md`, workflow notes (`video.md`), and compact `transcripts/metadata.json`.
- **Ignore via `.gitignore` (local audit trail only)**:

```gitignore
video/transcripts/*.vtt
video/transcripts/*.txt
```

If public transcript hosting is desired later, obtain permission from the channel owner or speakers first.

---

[Back to Create Guides](README.md) | [Back to Document Tools](../README.md)
