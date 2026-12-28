---
title: "Research & NSF AI Platforms"
parent: "AI Tools & IDEs"
grand_parent: "AI (Artificial Intelligence)"
nav_order: 5
---

# Research & NSF AI Platforms

National cyberinfrastructure and academic research platforms bridge the gap between personal coding workspaces (see [VS Code–Family AI IDEs](IDE.md)) and multi-agent collaborative suites (see [Team Science Platforms](team.md)).
They provide shared compute allocations, federated scientific data stores, open-source LLM gateways, and agentic workflow orchestration for research and instruction.

- [Platform Stack Overview](#platform-stack-overview)
- [NSF Compute & Allocation Infrastructure](#nsf-compute--allocation-infrastructure)
- [Cloud Research Workspaces & Open LLM Gateways](#cloud-research-workspaces--open-llm-gateways)
- [Agentic Data & Workflow Platforms](#agentic-data--workflow-platforms)
  - [MESA](#mesa)
  - [PegasusAI](#pegasusai)
- [Related Pages](#related-pages)

## Platform Stack Overview

| Layer | Role | Representative Platforms |
| :--- | :--- | :--- |
| **Compute & Allocations** | National cloud VMs, GPUs, and high-throughput compute | [NSF ACCESS](https://access-ci.org/), [Jetstream2](https://jetstream-cloud.org/), [HTCondor](https://htcondor.org/) & [PATh](https://path-cc.io/), [NAIRR Pilot](https://nairrpilot.org/) |
| **Workspaces & Open LLMs** | Browser-accessible research environments and self-hosted LLM APIs | [CyVerse Discovery Environment](https://de.cyverse.org/), [AI Verde](https://chat.cyverse.ai/) |
| **Agentic Data & Workflows** | Curated data fabrics, MCP orchestration, and scientific workflow engines | [MESA](https://idss-mesa.github.io/), [PegasusAI](https://pegasus-ai.org/) |

## NSF Compute & Allocation Infrastructure

NSF-funded national cyberinfrastructure provides scalable compute and AI resources for academic researchers and educators.
Access generally requires an educational or institutional account, an allocation request, and some technical guidance to configure environments effectively.

- [**NSF ACCESS**](https://access-ci.org/): The national coordination program connecting researchers and educators to NSF-funded advanced computing systems, allocations, and support.
- [**Jetstream2**](https://jetstream-cloud.org/): An NSF-funded cloud computing environment (accessible via ACCESS) used by platforms such as CyVerse, AI Verde, and MESA to host interactive VMs, GPUs, and containerized tools at scale.
- [**HTCondor**](https://htcondor.org/) & [**PATh**](https://path-cc.io/): High-throughput computing (HTC) software and the Partnership to Advance Throughput Computing, supporting large ensembles of distributed research jobs and workflow engines such as PegasusAI.
- [**NAIRR Pilot**](https://nairrpilot.org/): The National Artificial Intelligence Research Resource pilot connecting U.S. researchers and educators to shared AI compute, datasets, models, and training resources.

## Cloud Research Workspaces & Open LLM Gateways

- [**CyVerse Discovery Environment (DE)**](https://de.cyverse.org/): A cloud-based environment for data science and bioinformatics used in conjunction with the [Environmental Science and Innovation & Impact Laboratory (ESIIL)](https://esiil.org/) to catalyze instruction, research, and tool development. CyVerse DE integrates VS Code with AI extensions ([Roo and Cline](https://www.openxcell.com/blog/roo-code-vs-cline/), which work best in Chrome) and backs institutional data management via the CyVerse Data Store.
- [**AI Verde**](https://chat.cyverse.ai/) ([Manual](https://aiverde-docs.cyverse.ai/), [API](https://aiverde-docs.cyverse.ai/api/)): CyVerse's open-source LLM gateway running on NSF compute infrastructure (including Jetstream2). Researchers can tunnel open-source LLMs from AI Verde into CyVerse DE, local IDEs, or agentic platforms—see [Open Source LLMs](../models/README.md#open-source-llms) for the catalog of models available via AI Verde.

## Agentic Data & Workflow Platforms

### MESA

[**MESA**](https://idss-mesa.github.io/) (*Multidisciplinary Environment for Scientific Advancement*) is an open-source, agentic AI research platform funded by NSF Integrated Data Systems & Services (IDSS Category II Award `#OAC-2632685`, led by the University of New Mexico with RENCI/UNC and the University of Arizona).
MESA connects national compute, federated scientific data, and AI agents into one cohesive environment:

- **Compute & Infrastructure**: Integrates with **CyVerse**, **NSF ACCESS**, **Jetstream2**, **TACC**, and **NAIRR**.
- **Data Fabric**: Pairs a federated **iRODS** data mesh (spanning the CyVerse Data Store and partner repositories) with an open-source data lakehouse (**DuckLake** / Apache Iceberg / Parquet with time-travel versioning) over object storage (S3, OSN).
- **Agentic AI & MCP Layer**: Bridges coding agents and custom clients to curated scientific datasets via Model Context Protocol (MCP) servers (`mesa-mcp`), RAG pipelines, and self-hosted LLMs (via vLLM / [AI Verde](https://chat.cyverse.ai/)).
- **Workspaces & Training**: Supports container-orchestrated cloud desktops alongside community workshops and tutorials.

- [MESA Portal (`idss-mesa.github.io`)](https://idss-mesa.github.io/)
- [MESA AI Workshop (01-27)](https://idss-mesa.github.io/AI-Workshop-01-27/)
- [MESA on CyVerse (`mesa.cyverse.org`)](https://mesa.cyverse.org)
- [MESA GitHub Organization (`idss-mesa`)](https://github.com/idss-mesa)

### PegasusAI

[**PegasusAI**](https://pegasus-ai.org/) is an AI-assisted scientific workflow system that uses [Specification.md](https://specification.md/) in collaboration with [HTCondor](https://htcondor.org/) and [PATh](https://path-cc.io/), reported at [High Throughput Computing Week 2026 (HTCondor)](https://agenda.hep.wisc.edu/event/2432/).

- [PegasusAI](https://pegasus-ai.org/)
  - [Specification.md](https://specification.md/)
  - [Pegasus and AI: Use a Napkin, Run a Workflow (HTCondor Week 2026)](https://path-cc.io/presentations/2026/06/10/pegasus-and-ai-use/)

## Related Pages

- [VS Code–Family AI IDEs](IDE.md) — Local AI editors and lightweight cloud workspaces (GitHub Codespaces, Google Colab).
- [Team Science Platforms](team.md) — Multi-agent collaboration frameworks (agentic repositories, OpenClaw/Hermes/OASIS ScienceClaw, and commercial science platforms).
- [What is an AI Harness?](harness.md) — Constraining and verifying agentic workflows around scientific tools.
- [AI Models](../models/README.md#open-source-llms) — Open-source LLM catalog available via AI Verde.
- [Codespace a Repo](../../github/codespace.md) — Setting up and managing GitHub Codespaces.
