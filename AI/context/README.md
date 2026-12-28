---
title: "Engineer Context"
parent: "AI (Artificial Intelligence)"
nav_order: 4
has_children: true
permalink: /AI/context/
redirect_from:
  - /AI/context.html
---

# Engineer Context

Context engineering is the practice of curating the prompts, files, rules, and examples supplied to an AI agent so that it stays focused within its finite context window.
This section covers practical context management, how in-context learning (ICL) lets models adapt from prompt examples without retraining, and links to repository rulebooks (`AGENTS.md`) and reusable skills.

- [What is Context Engineering?](#what-is-context-engineering)
- [In-Context Learning (ICL)](#in-context-learning-icl)
- [Context References](#context-references)
- Additional Pages
  - [Agents and Workspace Rules](agents.md)
  - [Launch Skills](../skills/README.md)

## What is Context Engineering?

A conversation with an AI agent involves a chain of prompts and their responses,
which over time fill up an agent's limited attention budget,
otherwise known as the `context window`.
At some point the AI agent runs out of gas and
either cannot proceed or starts hallucinating,
and we might consider moving to a new conversation.
Curating the material passed to an AI agent, including prompts
and shared documents, is known as `context engineering`.

Simply put, we should design our conversations
so that they are sufficiently focused to achieve our goal.
For instance, limit unnecessary background information, and limit the size of documents we
ask the AI agent to ingest.
It is better to ask an AI agent to summarize a document
than to have it read and retained,
and then perhaps save that summary
for use in subsequent conversations.

Another trick is to
[Launch Skills](../skills/),
reusable packages of knowledge that extend what an agent
can do to handle different aspects of a project.
These are housed in `skills/` subfolders, each containing a `SKILL.md` file.
See also
[Agents and Workspace Rules](agents.md).

## In-Context Learning (ICL)

**In-context learning (ICL)** is a technique in which a large language model (LLM) learns a new task dynamically from examples included directly in the prompt—adapting during inference to recognize the pattern and produce the desired output without retraining or modifying the model's internal parameters.

### How ICL Works

- **Prompt-Based Learning**: ICL relies on examples provided in the prompt to guide the model's responses; the model analyzes those examples to identify patterns and generate matching outputs.
- **No Parameter Changes**: Unlike traditional machine learning or fine-tuning, ICL never updates the model's weights—it leverages knowledge already encoded in the model during inference.

| Feature | Description |
| :--- | :--- |
| **Dynamic Learning** | Adapts to new tasks based on examples in the prompt. |
| **No Retraining Required** | Operates without modifying the model's internal parameters. |
| **Pattern Recognition** | Learns to recognize and replicate patterns from the provided examples. |

### Applications & Limitations

- **Applications**: Text generation (producing coherent, contextually relevant text), translation (adapting to languages from example pairs), and sentiment analysis (categorizing tone from labeled examples).
- **Dependence on Prompt Quality**: Effectiveness is closely tied to the quality, clarity, and relevance of the examples supplied in the prompt.
- **Generalization Issues**: Performance can degrade on unseen tasks if the prompt examples do not adequately represent the underlying task structure.

## Context References

### Context Engineering & Agent Skills

- [Agent Skills for Context Engineering (Murat Cankoylan)](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering)
- [Antigravity Agent Skills](https://antigravity.google/docs/skills)
- [Antigravity Skills (CodeLabs)](https://codelabs.developers.google.com/getting-started-google-antigravity#8)
- [Claude Skills](https://claude.com/skills)
- [Anthropic Skills](https://github.com/anthropics/skills)
& [Anthropic Context Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [AgentSkills.io](https://agentskills.io/home)
- [GitHub Topics: agent-skills](https://github.com/topics/agent-skills)

### In-Context Learning

- [What is In-Context Learning? (IBM Think)](https://www.ibm.com/think/topics/in-context-learning)
- [In-Context Learning Guide (PromptHub)](https://www.prompthub.us/blog/in-context-learning-guide)
- [What is In-Context Learning? (Lakera AI)](https://www.lakera.ai/blog/what-is-in-context-learning)
- [All You Need to Know About In-Context Learning (Towards Data Science)](https://towardsdatascience.com/all-you-need-to-know-about-in-context-learning-55bde1180610/)
- [Introduction to In-Context Learning (`intro-to-icl.github.io`)](https://intro-to-icl.github.io)
- [Understanding In-Context Learning (Stanford AI Lab)](https://ai.stanford.edu/blog/understanding-incontext/)
- [Larger Language Models Do In-Context Learning Differently (Google Research)](https://research.google/blog/larger-language-models-do-in-context-learning-differently/)
- [In-Context Learning Preprint (`arXiv:2509.10414`)](https://arxiv.org/abs/2509.10414)
