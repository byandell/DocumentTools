---
title: "Use AI Tools"
parent: "AI (Artificial Intelligence)"
nav_order: 1
has_children: true
permalink: /AI/tools/
redirect_from:
  - /AI/env/
  - /AI/env.html
---

# Use AI Tools

We typically work with AI through a **tool** embedded in a local **workspace** (such as a VS Code–family IDE) or a cloud **environment** (such as GitHub Codespaces, CyVerse, MESA, or a multi-agent team platform).
People use *AI tools*, *workspaces*, and *environments* somewhat interchangeably: *tools* emphasizes the software you operate, *workspaces* emphasizes your local files and project context, and *environments* emphasizes the broader runtime and agent ecosystem where AI interacts with data and users.
Most traditional tools are now flavored with AI suggestions,
including messaging and email apps
(which can be optionally turned off).
There are now innumerable AI tools for coding and analysis,
and this will not be a compendium.
Instead, I am trying to keep abreast of the landscape
that seems relevant to me,
and will add notes here as I learn more.

- [What is an AI Environment?](#what-is-an-ai-environment)
- [Agentic AI](#agentic-ai)
  - [SOUL.md](#soulmd)
  - [Agentic AI References](#agentic-ai-references)
- Additional Pages
  - [VS Code–Family AI IDEs](IDE.md)
  - [Modify Editor AI Behavior](editor.md)
  - [Connect Box Drive to AI Workspaces](box.md)
  - [What is an AI Harness?](harness.md)
  - [Research & NSF AI Platforms](platforms.md)
  - [Team Science Platforms](team.md)
  - [Explore AI Models](../models/README.md) & [Google Gemini & Antigravity](../models/gemini.md)

## What is an AI Environment?

An AI environment is a setting where artificial intelligence systems operate and interact with data and users.
It includes hardware, software, data, and algorithms that facilitate AI functions.
Environments can be physical (like robots) or virtual (like simulations or cloud platforms).
AI environments allow for real-time interaction and feedback between AI systems and their surroundings.
They often incorporate machine learning capabilities, enabling AI to adapt and improve over time.
Common applications include autonomous vehicles, smart homes, and virtual assistants.

- [Types of Environments in AI (Geeks4Geeks)](https://www.geeksforgeeks.org/artificial-intelligence/types-of-environments-in-ai/)
- [What is an Environment in AI (Analytics Vidhya)](https://www.analyticsvidhya.com/blog/2026/01/types-of-environments-in-ai/)
- [Environment in AI (ScholarHat)](https://www.scholarhat.com/tutorial/artificialintelligence/environment-in-ai)
- [What is Environment in AI: A Complete Guide (KeyGroup)](https://key-g.com/blog/what-is-environment-in-ai-types-of-environments-in-ai-a-complete-guide)

For practical coding workspaces, see [VS Code–Family AI IDEs](IDE.md); for NSF-funded compute, CyVerse/AI Verde, and MESA, see [Research & NSF AI Platforms](platforms.md).

## Agentic AI

There are concepts of "AI-native" and "agent-native" IDEs, but I am not sure I fully grasp the distinction.
It seems that "AI-native" concerns conversations with LLMs, while "agent-native" concerns the use of AI agents to do work.
Further, the straightforward use of conversations via prompt
and context engineering is often described in the
setting of using one AI agent at a time.

Nowadays (Spring 2026), sophisticated users of AI orchestrate multiple AI agents
to accomplish complex tasks.
[Claude](https://claude.com/solutions/agents),
[OpenAI ChatGPT](https://openai.com/index/introducing-workspace-agents-in-chatgpt/)
and
[Google Antigravity](https://antigravity.google/)
have been evolving such capabilities quickly
in the commercial world.

### SOUL.md

There is an emerging concept of
[SOUL.md](https://soul.md/)
that defines each agent by the content
of a markdown file in a project folder.

- [SOUL Overview (Richard Weiss, Anthropic)](https://gist.github.com/Richard-Weiss/)
- [SOUL Template (OpenClaw)](https://docs.openclaw.ai/reference/templates/SOUL/)
- [SOUL Personality Guide (OpenClaw)](https://docs.openclaw.ai/concepts/soul)

This all takes time and practice
to build up both our ability
to understand and use multiple agents
and the selection and organization of appropriate agents for a task.
Further, multiple agents will likely require a larger monthly
fee, if using commercial agents.

### Agentic AI References

- [Agentic AI](https://tyson-swetnam.github.io/intro-gpt/agentic/)
- [Agent-Environment Interface in AI](https://www.geeksforgeeks.org/artificial-intelligence/agent-environment-interface-in-ai/)
- [Multi-Agent Orchestration Guide](https://www.agensi.io/learn/multi-agent-orchestration-guide)
- [Agentic Engineering (Jaymin West)](https://www.jayminwest.com/agentic-engineering-book/)
- [A multi-agent system for automating scientific discovery (Nature)](https://doi.org/10.1038/s41586-026-10652-y)
