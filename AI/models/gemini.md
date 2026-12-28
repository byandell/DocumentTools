---
title: "Google Gemini & Antigravity"
parent: "Explore AI Models"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 1
redirect_from:
  - /AI/gemini/
  - /AI/gemini.html
  - /AI/gemini_recover.html
  - /AI/gemini/recover/
  - /AI/gemini/recover.html
---

# Google Gemini & Antigravity

- [Overview](#overview)
- [Gemini Antigravity](#gemini-antigravity)
- [Gemini 4 Models](#gemini-4-models)
- [Recover Antigravity Chats](#recover-antigravity-chats)
- [Gemini References](#gemini-references)
- Additional Pages
  - [VS Code–Family AI IDEs](../tools/IDE.md)
  - [Connect Box Drive to AI Workspaces](../tools/box.md)

## Overview

Google Gemini has an enterprise contract with UW-Madison; hence I concentrate a bit on it here.
Much of this applies more broadly to other AI environments.
While Gemini is available via the browser, it is also being embedded
into a variety of tools.
These tools are evolving fast, due to competition as well as
tool advances through use of AI on the tool development process.

## Gemini Antigravity

Google initially offered `Antigravity 1.0` as an extension of
[`VS Code`](https://code.visualstudio.com/)
with a Gemini AI agent in the right panel.
On 19 May 2026, Google released
[`Antigravity 2.0`](https://antigravity.google/)
as a suite of 4 tools:

- `Antigravity 2.0`: full multi-agentic AI code development environment
- `Antigravity CLI`: command line interface (CLI), used in the terminal
- `Antigravity SDK`: software development kit (SDK), used by developers to build apps
- `Antigravity IDE`: integrated development environment (IDE), an updated version of the previous (`1.x`) IDE

Unfortunately, this release confused previous users.
The new tool, with the same name as the previous tool, presents
as a chat window without IDE-like features, and without clear indication
about how it differs from the prior tool, or how to get back
to the prior tool.
This will be a useful tool for
[vibe coding](https://vibe-coding.run/)
but not directly relevant to those of us developing code-based tools.
`Antigravity IDE` seems better suited for that task.
Again, unfortunately, the IDE did not carry any previous chat history
(known as `conversations`) over to 2.0.
See
[Recover Antigravity Chats](#recover-antigravity-chats)
below for notes on recovering legacy conversations.
To access Box folders alongside a local workspace (or from R and GitHub Actions), see
[Connect Box Drive to AI Workspaces](../tools/box.md).

## Gemini 4 Models

- [Side-by-Side Comparison](#side-by-side-comparison)
- [How to Choose](#how-to-choose)

Google's Gemini 4 lineup uses chemical element names—Neon, Carbon, Hydrogen, and Argon—to represent different points along a speed, cost, and reasoning-depth curve rather than a simple sequential ranking. Neon leads recent intelligence benchmarks while offering faster execution and lower task costs than Carbon, Hydrogen targets high-speed, cost-efficient execution, and Argon serves as the earlier frontier release.

For a broader walkthrough of how the lineup fits together, MindStudio breaks down the release progression and practical trade-offs, while Medium covers how teams route tasks across the four models.

### Side-by-Side Comparison

- **Gemini 4 Neon (Balanced Frontier & Analytical Reasoning)**: Adapted from Carbon as the middle tier between Hydrogen and Carbon, delivering top-tier intelligence with stronger speed and cost efficiency (priced at \$3/M input and \$15/M output tokens across low, medium, and high thinking-effort tiers). According to Artificial Analysis benchmark comparisons and DEV.to reviews, Neon (Xhigh) reaches 61 on the Intelligence Index (60 at High) and 1336 on the Agent Arena Index, with faster task completion (3.7 minutes at Low vs. 29.3 minutes for Carbon at Medium) and lower per-task cost (\$0.75 at Low vs. \$6.59 for Carbon at Medium). It performs strongly across coding agents, finance/accounting, legal, engineering, and multimodal workflows, and supports a 1M unified context window (up to 64K default synchronous output tokens or up to 1M via background long decode).
- **Gemini 4 Carbon (Deep Long-Horizon Specialist)**: Built for sustained agentic sessions, complex system architecture, difficult repository-wide debugging, and cybersecurity tasks where persisting through multi-step problems matters most. On Artificial Analysis evaluations, Carbon (High) scores 60 on the Intelligence Index (and 65.2 on Terminal-Bench 4.0). It often takes longer and costs more per task than Neon, making it best reserved for high-stakes, long-horizon reasoning.
- **Gemini 4 Hydrogen (Fast Execution & High Volume)**: Designed for low latency, cost efficiency, and high-throughput tasks such as everyday coding, prototyping, document processing, and worker/verifier roles in multi-agent setups. According to Google and benchmark reports, Hydrogen supports four thinking effort tiers (low, medium, high, and Xhigh), scores 51 at default high and 54 at Xhigh on the Artificial Analysis Intelligence Index, runs roughly three times faster than Carbon (~200 vs. ~76 output tokens per second), and offers lower task latency and cost (1.5 minutes and \$0.29 at Low).
- **Gemini 4 Argon (Original Frontier Release)**: An earlier frontier model strong in multimodal generalization and enterprise knowledge work (noted by Google DeepMind for a 14% accuracy gain over Gemini 3.1 Pro on enterprise knowledge work and priced at \$2/M input and \$10/M output tokens on OpenRouter). Newer releases have shifted its role: Hydrogen beats Argon's 50 Intelligence Index score at high effort (reaching 51 at default high and 54 at Xhigh) at lower cost, while Neon and Carbon take the lead on deeper reasoning and newer workflows.

### How to Choose

- Use **Hydrogen** for high-volume requests, quick prototypes, fast turnaround, or sub-agent execution where latency and cost are primary constraints.
- Use **Neon** as a default for complex analytical work, finance/legal/engineering tasks, and production agents needing high capability without Carbon's time and cost overhead.
- Use **Carbon** for tough architectural design, long-horizon debugging, and high-stakes tasks where deep persistence outweighs runtime and cost.
- Pair models in agentic workflows (such as using a stronger coordinator model with Hydrogen worker agents) when balancing accuracy, speed, and quota usage.

## Recover Antigravity Chats

### When a Local Repo Moves

An existing Antigravity conversation's workspace binding (`metadata.projectId` and working directory) is **immutable after creation**. If you move or rename a local repository, start a **new conversation** in the new workspace and point it to the prior session's transcript at `~/.gemini/antigravity/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` (macOS/Linux) or `%USERPROFILE%\.gemini\antigravity\brain\<conversation-id>\.system_generated\logs\transcript.jsonl` (Windows).

### Legacy Antigravity 1.x → 2.0 Migration

When Antigravity transitioned from `1.x` (VS Code fork storing individual `.pb` protocol-buffer logs in `~/.gemini/antigravity-ide/conversations`) to `2.0` (SQLite index), older conversations disappeared from the sidebar even though the `.pb` files remained intact on disk.

To back up and re-index legacy `.pb` conversations, back up `~/.gemini/antigravity-ide/conversations` first, close Antigravity IDE, and use the community [`antigravity-chat-recovery`](https://github.com/keisksw/antigravity-chat-recovery) CLI (`antigravity-history`):

```bash
# macOS / Linux
pip install antigravity-history
mkdir -p ~/Desktop/Antigravity_Backup
aghistory export --output ~/Desktop/Antigravity_Backup
aghistory recover
```

```powershell
# Windows (PowerShell)
pip install antigravity-history
New-Item -ItemType Directory -Force "$env:USERPROFILE\Desktop\Antigravity_Backup"
aghistory export --output "$env:USERPROFILE\Desktop\Antigravity_Backup"
aghistory recover
```

For manual `.pb` injection workarounds and community troubleshooting, see the [Chat History Recovery Guide](https://discuss.ai.google.dev/t/chat-history-recovery-guide-recovered-26-missing-sessions-using-pb-injection/136496).

## Gemini References

- [Google Gemini](https://gemini.google.com/)
  - [Generative AI Services at UW–Madison: Tools, Policies & Resources](https://kb.wisc.edu/ai/) ⚠️
  - [Prompt design strategies (Google AI for Developers)](https://ai.google.dev/gemini-api/docs/prompt-design) ⚠️
  - [File input methods (Google AI for Developers)](https://ai.google.dev/gemini-api/docs/file-inputs) ⚠️
  - [Import a GitHub repository & ask about it in the Gemini web app (UW-Madison)](https://kb.wisc.edu/ai/135575) ⚠️
  - [Connect Box (Google Cloud)](https://cloud.google.com/gemini-enterprise/docs/connect-box)
- [Antigravity](https://antigravity.google/)
  - [Google Antigravity Documentation](https://antigravity.google/docs/get-started)
  - [Getting Started with Google Antigravity (CodeLabs)](https://codelabs.developers.google.com/getting-started-google-antigravity)
  - [Antigravity 2.0 Explained (OFOX)](https://ofox.ai/blog/google-antigravity-2-explained-gemini-desktop-agent-platform-2026/)
  - [antigravity-chat-recovery (GitHub)](https://github.com/keisksw/antigravity-chat-recovery)
  - [Connect Box Drive to AI Workspaces](../tools/box.md)
- Gemini 4 Models
  - [Google DeepMind: Gemini Models](https://deepmind.google/models/gemini/)
  - [Google DeepMind: Gemini 4 Neon Model Card](https://deepmind.google/models/model-cards/gemini-4-neon/)
  - [Google Blog: Introducing Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/)
  - [Artificial Analysis: Gemini 4 Neon vs. Gemini 4 Carbon](https://artificialanalysis.ai/models/comparisons/gemini-4-neon-vs-gemini-4-carbon)
  - [Artificial Analysis: Gemini 4 Neon vs. Gemini 4 Hydrogen](https://artificialanalysis.ai/models/comparisons/gemini-4-neon-vs-gemini-4-hydrogen)
  - [OpenRouter: Compare Google Gemini 4 Argon](https://openrouter.ai/compare/google/gemini-4-argon)
  - [DEV.to: Gemini 4 Neon: The Middle Tier Is Where the Real Coding Happens (Shivam Kumar)](https://dev.to/shivaysinghrajput/gemini-4-neon-the-middle-tier-is-where-the-real-coding-happens-4ehe)
  - [DEV.to: Google launches Gemini 4 Neon for coding and knowledge work at \$3/\$15 per million tokens (IA Compa)](https://dev.to/iacompa/google-launches-gemini-4-neon-its-gemini-4-model-for-coding-and-knowledge-work-at-315-per-oo)
  - [DEV.to: Google's Gemini 4 Neon Is Here. How Should Developers Test It? (John Parker / IAICB)](https://dev.to/john_parker/googles-gemini-4-neon-is-here-how-should-developers-test-it-2493)
  - [MindStudio: Google Gemini 4 Model Lineup](https://www.mindstudio.ai/blog/google-gemini-4-model-lineup)
  - [Medium: Gemini 4 Neon vs. Carbon vs. Hydrogen vs. Argon](https://medium.com/data-science-in-your-pocket/gemini-4-neon-vs-carbon-vs-hydrogen-vs-argon-cd5377c1f812)
  - [YouTube: Gemini 4 Overview](https://www.youtube.com/watch?v=d_CSS58yrxY&t=110)
