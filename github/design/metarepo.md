---
title: "Design a Metarepo"
parent: "Design a GitHub Repository"
grand_parent: "Share Projects with GitHub"
nav_order: 1
---

# Design a Metarepo

A **metarepo** (*meta-repository*) is an umbrella repository or management layer that coordinates multiple independent repositories, packages, or research artifacts without merging them into a single monorepo. In AI-assisted software engineering, the closely related term **synthetic monorepo** emphasizes giving humans and AI agents monorepo-style visibility, dependency graphs, and coordinated workflows across those separate repositories while preserving their independent Git histories, ownership, and visibility.

See [Design a GitHub Repository](README.md) for single-repo archetypes and deployment boundaries, [Multi-Folder Workspaces for Metarepos](workspace.md) for attaching sibling repos in VS Code or Antigravity IDE, and [Private Repos with Public Report](private.md) for pairing private working repos with a public publishing `metarepo`.

- [Forms and Trade-Offs](#forms-and-trade-offs)
- [Lightweight Local Metarepo (Prompts & `.agents`)](#lightweight-local-metarepo-prompts--agents)
- [Tool-Backed Synthetic Monorepo (Polygraph & Meta-Harnesses)](#tool-backed-synthetic-monorepo-polygraph--meta-harnesses)
  - [Polygraph](#polygraph)
  - [What Is a Meta-Harness?](#what-is-a-meta-harness)
- [Example Metarepos & Path Forward](#example-metarepos--path-forward)
  - [Active & Planned Examples](#active--planned-examples)
  - [Path Forward](#path-forward)
- [Metarepo References](#metarepo-references)

---

## Forms and Trade-Offs

Depending on the domain, metarepos typically appear in three forms:

- **Multi-repo software development**: A lightweight umbrella workspace or manifest-driven CLI (such as `git-metarepo` as an alternative to Git submodules, or Rust-based multi-repo CLIs like `metarepo`) that tracks sibling Git repositories, runs batch operations, and shares docs or AI/agent instructions without forcing a monorepo migration.
- **Reproducible research**: A single entry point tying together minted datasets, DOIs, software versions, and figure scripts for a publication (e.g., `IMMM-SFA/metarepo`).
- **Package & metadata registries**: Systems that aggregate upstream package mirrors into managed downstream pools or validate and query shared metadata schemas.

**Trade-offs vs. a [Monorepo](README.md#monorepo):**

- **Pros**: Keeps independent release cycles, CI pipelines, public/private custody, and Git histories intact; avoids disruptive repository rewrites.
- **Cons**: No single atomic cross-repo commit by default (changes land as coordinated per-repo PRs), and shared manifests or docs can drift out of sync unless tooling or link-audit checks enforce consistency.

In practice, you can adopt a metarepo at two scales: a **lightweight local metarepo** built on prompts and `.agents` rules, or a **tool-backed synthetic monorepo** using cross-repo dependency graphs and meta-harnesses.

---

## Lightweight Local Metarepo (Prompts & `.agents`)

Before adopting dedicated enterprise tooling, you can create a lightweight metarepo (or local synthetic monorepo) directly in your local development environment. As highlighted in [Build a Portfolio That Opens Doors and Launch It as a Website with AI](https://dev.to/gdg/build-a-portfolio-that-opens-doors-and-launch-it-as-a-website-with-ai-2e2a) and practiced in `DocumentTools`, you coordinate sibling repositories through structured prompts, shared `AGENTS.md` instructions, and reusable `.agents/skills/` runbooks:

```text
~/Documents/GitHub/
├── DocumentTools/
│   ├── AGENTS.md              # Documentation & workflow standards
│   └── .agents/skills/        # Shared skills attached across local repos
├── repo-core/                 # Independent Git repo (e.g., R or Python package)
│   └── AGENTS.md
└── repo-app/                  # Independent Git repo (e.g., Shiny app or site)
    └── AGENTS.md
```

- **Zero migration cost**: Each repo keeps its own Git history, permissions, and [GitHub Organization](../org.md) ownership.
- **Mixed public/private custody**: Private, strictly offline repos (such as `ocr-engine-next`) stay local with zero web exposure while a documentation hub documents their architectural patterns alongside public sibling repos and distills general practices into a public toolkit repo (see also [Private Repos with Public Report](private.md)).
- **Multi-root IDE workspaces**: Attach sibling repos side-by-side in VS Code or Antigravity IDE using `.code-workspace` files (see [Multi-Folder Workspaces for Metarepos](workspace.md)).
- **Shared agent instructions**: Global rules (`~/.agents/AGENTS.md`) and shared skills (see [AI Agents](../../AI/context/agents.md), [AI Skills](../../AI/skills/README.md), and [DocumentTools Companion Skills](../../AI/skills/companion.md)) give AI agents consistent conventions across every local repo.
- **Human-in-the-loop coordination**: Prompts reference sibling repo paths or shared conventions to keep docs, packages, and downstream apps aligned.

In practice, this forms a bidirectional loop—implemented live across [pfGuides](https://byandell.github.io/pfGuides/) and `DocumentTools`:

```mermaid
%%{init: {'theme': 'default'}}%%
flowchart TB
  subgraph REPOS["Independent Sibling Repos"]
    direction LR
    PUB["Public Apps & Frameworks (separate Git histories & CI)"]
    PRIV["Private / Local-Only Repos (offline custody preserved)"]
  end

  subgraph HUB["Coordination Hub (e.g., pfGuides)"]
    GUIDE["Per-Repo Guides: design, deploy, access, sovereign"]
  end

  subgraph TOOLKIT["Shared Toolkit Repo (e.g., DocumentTools)"]
    direction LR
    PAT["Reusable Guides: design, serverless, access, sovereign"]
    SKILLS["Shared .agents/skills: refactor-docs, check-links, agents-craft"]
  end

  PUB -->|"inspect layouts & pipelines"| GUIDE
  PRIV -->|"document custody boundaries"| GUIDE
  GUIDE -->|"distill general patterns"| PAT
  PAT -.->|"prompts & conventions"| HUB
  SKILLS -.->|"reusable agent runbooks"| HUB
```

Patrick Freeland operates a related collection of tools somewhat like a synthetic monorepo, complete with visualization tools (not yet public), bridging a core monorepo with companion repositories.

---

## Tool-Backed Synthetic Monorepo (Polygraph & Meta-Harnesses)

At larger scale, a [synthetic monorepo](https://monorepo.tools/synthetic-monorepos) connects separate code repositories into a unified dependency graph without moving any code or forcing a repository migration. It simulates multiple repositories in a single coordinated environment—preserving the separation of distinct projects while giving teams and AI agents monorepo-style visibility and coordination across repository boundaries. For instance, if one repo or tool is updated, changes can be propagated to other repos or tools that depend on it.

**How It Works:**

- **Cross-repo dependency graph**: A tooling layer indexes accessible repositories and maps how projects, packages, and APIs depend on one another.
- **Impact analysis and governance**: Platform teams can see downstream effects before making changes and apply conformance rules across repository boundaries.
- **Cross-repo workflows and AI agents**: Instead of getting stuck inside a single repository, AI agents and automation can trace dependencies across repos, propose coordinated pull requests, and track CI across affected projects.
- **Eventually consistent changes**: Because repositories stay separate, changes typically land as coordinated pull requests per repo rather than a single atomic commit in one shared repository.

**Common Use Cases:**

- **Gradual migration**: Teams can start with a synthetic layer across existing repos and later consolidate closely tied projects into true monorepos over time.
- **Mixed visibility or ownership**: Organizations can keep public open-source code separate from private code, or work across external vendor boundaries, while still mapping dependencies.

### Polygraph

Within a single repository, tools like Nx provide unified dependency visibility and task orchestration, but those properties stop at the repository boundary. To extend monorepo behavior to organizations that cannot move all their code into one repository, Nx built [Polygraph](https://trypolygraph.com/), an agent-agnostic [meta-harness](https://metaharness.tools/) that creates a synthetic monorepo by removing three walls across an organization:

- **Read**: Connects all repositories—private and public—into one dependency graph without moving any code, so the agent sees the whole system.
- **Write**: Writes across every accessible repository and orchestrates pull requests and CI as a single coordinated change.
- **Memory**: Records every session so any agent, on any machine, can resume or build on prior work rather than starting from scratch.

### What Is a Meta-Harness?

A standard agent *harness* (see [What is an AI Harness?](../../AI/tools/harness.md)) runs inside a single folder (usually one repository), where the agent reads code, runs tests, makes changes, and opens a PR. Because a harness is local to a single repo, coordinating work across multiple repositories (such as a frontend and backend, or a core package and downstream apps) normally requires manual stitching.

A **meta-harness** sits above individual harnesses to orchestrate work across multiple repositories. On GitHub, `meta-harness` primarily points to three main projects—one from the original research paper and two CLI/framework implementations:

- **[stanford-iris-lab/meta-harness](https://github.com/stanford-iris-lab/meta-harness)**: Official repository for the *Meta-Harness: End-to-End Optimization of Model Harnesses* paper (2026), providing an automated search framework and reference experiments for optimizing code around a fixed base model.
- **[ruvnet/metaharness](https://github.com/ruvnet/metaharness)** ([npm](https://www.npmjs.com/package/metaharness)): Node.js/TypeScript CLI (`npx metaharness`) and scaffolding tool for generating custom AI agent harnesses, MCP configs, and model routing (`@metaharness/router`) across hosts such as Claude Code, Codex, and GitHub Actions.
- **[SuperagenticAI/metaharness](https://github.com/SuperagenticAI/metaharness)**: Open-source Python library and CLI inspired by the Meta-Harness paper for optimizing instruction files, scripts, and routing around agentic coding workflows (focused on Codex CLI, with experimental Gemini CLI and [Omnigent](https://www.omnigent.ai/) support).

---

## Example Metarepos & Path Forward

### Active & Planned Examples

- **[pfGuides](https://byandell.github.io/pfGuides/)** *(active lightweight synthetic monorepo)*: Coordinates per-tool documentation (`design.md`, `deploy.md`, `access.md`, `sovereign.md`) and video outlines across 9 Patrick Freeland / ATNI Climate sibling repos while feeding shared patterns back into `DocumentTools`.
- **`DocumentTools` + `DocumentSkills`** *(active — Phase 2)*: Pairs `DocumentTools` (narrative guides, slides, and prompt incubator) with the standalone lightweight `DocumentSkills` sister repo via `DocumentSuite.code-workspace` for portable Agent Skills (see [DocumentSkills Metarepo Plan](../../AI/skills/documentskills.md)).
- `AttieLabData` *(planned)*: Coordinate data documentation and analysis scripts for different data collections (`HeurekaDO`, `sysgenDO1200`, `founder_diet_study`) and code (`mkeller3Projects2`, `sysgenAnalysis`, `FounderTools`).
- `FounderTools` *(planned)*: Coordinate across packages (`foundr`, `foundrShiny`, `foundrHarmony`) and deployment repos (`FounderDietStudy`, `FounderCalciumStudy`).
- `qtl2` suite *(planned)*.

### Path Forward

- Start with **lightweight local synthetic monorepo** conventions (`AGENTS.md` + `.agents/skills/` + [`.code-workspace`](workspace.md)) for gradual integration of existing tools.
- Work cleanly across personal repos and [GitHub Organization](../org.md) repos.
- Evaluate cross-repo dependency polygraph and meta-harness tooling as agent workflows mature.
- Coordinate polyrepo evolution and only consolidate into a true monorepo where tightly coupled release cycles justify it.

---

## Metarepo References

### Metarepos & Synthetic Monorepos

- IMMM-SFA, `metarepo` (Reproducible Research Template): <https://github.com/IMMM-SFA/metarepo> (Documentation: <https://immm-sfa.github.io/metarepo/>)
- `git-metarepo` (Manifest-Based Multi-Repo Tool): <https://github.com/blejdfist/git-metarepo>
- `codyaverett/metarepo` (Rust Multi-Repo CLI, Context7): <https://context7.com/codyaverett/metarepo>
- DEV Community (GDG), *Build a Portfolio That Opens Doors and Launch It as a Website with AI*: <https://dev.to/gdg/build-a-portfolio-that-opens-doors-and-launch-it-as-a-website-with-ai-2e2a>
- DEV Community, *The Meta-Repo as AI Multiplier*: <https://dev.to/jensreynderstech/the-meta-repo-as-ai-multiplier-2dda>
- DevNewsletter, *The Meta-Repo Pattern*: <https://devnewsletter.com/p/meta-repo-pattern/>
- `metarepo` Read the Docs (Package Mirror Pools): <https://metarepo.readthedocs.io/>
- NFFA-Europe, *MetaRepo Virtual Access Service*: <https://nffa.eu/apply/virtual-access-services/metarepo/>
- Monorepo Explained, *Synthetic Monorepos*: <https://monorepo.tools/synthetic-monorepos>
- Nx Blog, *The Monorepo Advantage for AI Agents*: <https://nx.dev/blog/the-effect-of-monorepos-on-the-effectiveness-of-ai-agents>
- Riftmap Blog, *Nx Polygraph & Synthetic Monorepos*: <https://riftmap.dev/blog/nx-polygraph-synthetic-monorepo/>
- Tianpan Forum, *AI Will Make 2026 the Year of the Monorepo / Synthetic Monorepos*: <https://tianpan.co/forum/t/ai-will-make-2026-the-year-of-the-monorepo-synthetic-monorepos-bridge-polyrepo-teams-without-the-migration-pain/579>

### Polygraph, Meta-Harnesses & Related Tools

- Polygraph: <https://trypolygraph.com/> (Documentation: <https://docs.trypolygraph.com/>)
- Meta-Harness Tools: <https://metaharness.tools/>
- Stanford IRIS Lab, `meta-harness`: <https://github.com/stanford-iris-lab/meta-harness>
- ruvnet, `metaharness`: <https://github.com/ruvnet/metaharness> (npm: <https://www.npmjs.com/package/metaharness>)
- SuperagenticAI, `metaharness`: <https://github.com/SuperagenticAI/metaharness>
- Omnigent: <https://www.omnigent.ai/> (GitHub: <https://github.com/omnigent-ai/omnigent>)
