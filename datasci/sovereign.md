---
title: "Data Sovereignty in Practice"
parent: "Data Sciences"
nav_order: 4
redirect_from:
  - /datasci/sovereign.html
---

# Data Sovereignty in Practice

Data sovereignty is the inherent right of Peoples and Tribal Nations to govern how data about their communities, lands, and resources are collected, shared, and used. Rather than treating sovereignty as a policy afterthought, projects across [ATNI Climate](https://github.com/atniclimate) — summarized in [pfGuides](https://github.com/byandell/pfGuides) — build sovereignty directly into software architecture using the [Tiered Sovereign Data Framework (TSDF)](https://atniclimate.github.io/TieredSovereignDataFramework/) (endorsed by ATNI Resolution #2026-034; currently pre-release v0.9.8 as a target design standard rather than a formal compliance claim).

## References

- [Data Sovereignty](https://byandell.github.io/Data-Sovereignty/)
- [Indigenous Data Science & Data Sovereignty](https://byandell.github.io/pages/indigenous/)
- [US Indigenous Data Network (USIDN)](https://usindigenousdatanetwork.org/)
- [Indigenous Data Alliance](https://indigenousdata.org/)
- [CARE Data Maturity Model (Indigenous DataLab)](https://indigenousdatalab.org/care-data-maturity-model/)
- [Tiered Sovereign Data Framework (Patrick Freeland)](https://atniclimate.github.io/TieredSovereignDataFramework/)
([source](https://github.com/atniclimate/TieredSovereignDataFramework))

---

## The Tiered Sovereign Data Framework (TSDF)

TSDF organizes data into four nested trust boundaries, moving inward from public information to material that never leaves community systems:

```mermaid
flowchart LR
    T0(["🌐 <b>T0: Open / Public</b><br/>Authorized public release<br/>or public agency sources"])
    T1["🤝 <b>T1: Community Network</b><br/>Trusted Indigenous network<br/>Views, not copies"]
    T2["📝 <b>T2: Negotiated Partner</b><br/>Named partners under<br/>revocable FPIC agreement"]
    T3(["🔒 <b>T3: Sovereign Restricted</b><br/>Never leaves community<br/>Withholding is sovereignty"])

    T0 --- T1 --- T2 --- T3

    style T0 fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0f172a
    style T1 fill:#d1fae5,stroke:#059669,stroke-width:2px,color:#0f172a
    style T2 fill:#fef3c7,stroke:#d97706,stroke-width:2px,color:#0f172a
    style T3 fill:#fee2e2,stroke:#dc2626,stroke-width:2px,color:#0f172a
```

Three governing rules protect these boundaries:

1. **Restrictive default**: Unclassified bulk inputs default to **T3 (Sovereign Restricted)** pending review (and uncertain items stay closed until an owner explicitly decides).
2. **Authorized outward movement**: Moving data outward to a more open tier requires a documented decision by the Nation's authorized representatives.
3. **Most-restrictive inheritance**: Any derived analysis, summary, or export inherits the tier of its most restrictive input.

Across projects, Indigenous Data Sovereignty serves as the overarching theme across four domains — **Data** (CARE, OCAP®, tiers), **Network** (transmission), **Digital** (service jurisdiction), and **Computational** (models and AI/ML) — guided by the principle that *sharing opens a window, not the whole house* and that **public availability does not authorize AI/ML training**.

---

## How Seven Projects Put Sovereignty into Code

### 1. Dynamic Drought Module (`dynamic-drought-module`) — Live-Fetch & Self-Hosted Slots

- **Strict T0 public baseline**: All default layers are public federal or state data; protected cultural or sacred sites are never sought or stored.
- **Read live, copy nothing**: Public federal Tribal boundary layers are fetched live at view time into browser memory (never copied into the repository or blended together) with clear caveats that federal maps are representations, not legal truth.
- **Deployer-owned slots**: Two empty, hidden placeholders (`tribal`, `treaty`) let a Tribal Nation attach its own boundaries on its own self-hosted copy under its own governance.
- **Zero logging**: No cookies, analytics, or server logs — even where visitors look on a map is never recorded.

### 2. ATNI Task Force (`atni-task-force`) — Hard T0/T1 Separation & AI Guardrails

- **Hold T0/T1, publish only T0**: Community network drafts (**T1**) stay exclusively in local git-ignored folders; only owner-approved **T0** files are compiled into `site/` and published.
- **Automated leak & boundary gates**: Before pushing, a local script checks public files for verbatim text overlap with T1 drafts; during deployment, a CI gate blocks any private paths, emails, trackers, or non-T0 tags.
- **AI boundaries**: T1 material is never used to train AI models, and sending T1 text to any external AI screening tool requires owner direction, human review of the actual payload, and an entry in a processing log.

### 3. Policy Sentinel (`policy-sentinel`) — Provenance & Private Local Custody

- **Public records with clear limits**: Searches only official federal and state records (**T0**) and stamps every exported briefing with provenance and an explicit note that keyword matches establish no relationship to any Tribal Nation.
- **Privacy by design**: Search terms travel in request bodies rather than URLs, edge relays disable logging, personal/parcel fields are guarded, and user notes stay in the visitor's browser unless exported.
- **Local-only private boundary**: Any private study collection or future Nation-held data is isolated to local-only (`127.0.0.1`) execution requiring written owner-and-Nation authorization.

### 4. TERRA (`TERRA`) — Public Showcase & Transparent Posture

- **Public-only & allowlisted**: Publishes only public baseline maps and dated status records via a strict repository allowlist; all photographs have metadata stripped and carry no place or Nation identifiers.
- **Zero telemetry & opt-in embeds**: No external API calls on load; the sole external demo embed loads only on explicit click.
- **Honest status**: Explicitly distinguishes target TSDF architecture from what is enforced today, rather than claiming compliance prematurely.

### 5. OCR Engine (`ocr-engine-next`) — Air-Gapped Local Processing & Audit Provenance

- **Zero network egress**: Processes Tribal-government PDFs strictly offline on the user's computer — enforced by compile-time bans on networking libraries and automated tests proving zero outbound connections.
- **Synthetic-only repository**: Only generated synthetic test PDFs are committed to Git, verified by an automated CI sovereignty guard on every change.
- **Non-inference & local provenance**: Maintains an optional local, hash-chained provenance log (following IEEE 2890-2025) with explicit `known`, `unknown`, `withheld`, or `not_applicable` states — never guessing Indigenous affiliation, Nation relationships, or governance authority from document text.

### 6. ResIST (`ResIST`) — Derived Tiers, Pool Ceilings & Verbatim Integrity

- **Derived, never asserted**: Ignores filenames and strips caller-supplied tier labels; derives tier and quarantine status strictly from SHA-256 manifest membership (failing closed on malformed manifests and defaulting unclassified or convention material to **T3**).
- **Monotonic propagation & pool ceilings**: Tiers can only rise across linked records (`max_tier`), never silently downgrade, and each local data pool enforces a maximum admissible tier (`pool_max_tier`, defaulting to **T0**) before opening or exporting.
- **No generative alteration & no corpus leaks**: Data models reject AI-generated text, quote published resolutions verbatim (preserving Tribal spellings), mask contact details, and ensure error messages never quote corpus text.

### 7. Climate Action Task Force (`climate-action-taskforce`) — T0 Governance Guide & Honest Limits

- **Strict T0 scope & governance guide**: Publishes only public-source metadata and derived summaries (zero TEK, sealed records, or private Nation files) while presenting TSDF's four domains and voluntary Tribal adoption directly inside the presentation.
- **Honest qualification & non-fabrication**: Retains missingness rather than fabricating values — explicitly stating that a public "no-match" never implies a Tribe lacks a plan and that county totals are not Tribal loss estimates.
- **Zero surveillance**: Generates QR codes locally, avoids analytics or shared submissions, and keeps discussion notes strictly in browser storage or user-downloaded text.

---

## Comparison at a Glance

| Project | Tier Posture | Key Technical Safeguards | Stewardship Focus |
| :--- | :--- | :--- | :--- |
| **[`dynamic-drought-module`](https://atniclimate.github.io/dynamic-drought-module/)** | T0 public + empty deployer slots | Live-fetched federal layers (`no-store`), zero-logging relays, Community License | Bring your own data; federated self-hosting |
| **[`atni-task-force`](https://atniclimate.github.io/atni-task-force/)** | Hold T0/T1, publish T0 only | Git-ignored T1 workspace, verbatim leak check, CI boundary validator, AI log | Human release authority & leak prevention |
| **[`policy-sentinel`](https://atniclimate.github.io/policy-sentinel/)** | T0 public demo + local private boundary | Structural Nation-name masking, zero search logs, browser-local notes | Provenance back to official sources; no false claims |
| **[`TERRA`](https://atniclimate.github.io/TERRA/)** | T0 public showcase | Root `.gitignore` allowlist, metadata-stripped photos, opt-in embeds | Honest architecture status; zero telemetry |
| **`ocr-engine-next`** | Local-only (offline native) | Banned network crates, no-egress tests, synthetic-only CI guard, local ledger | Air-gapped custody & non-inference provenance |
| **[`ResIST`](https://atniclimate.github.io/ResIST/)** | Derived T0–T3 local pool; publish T0 only | SHA-256 manifest derivation, monotonic `max_tier`, `pool_max_tier`, offline `netguard` | Verbatim fidelity; no generative alteration |
| **[`climate-action-taskforce`](https://atniclimate.github.io/climate-action-taskforce/)** | T0 public presentation | Local `validate_public.py`, `.gitignore` isolation, local QR codes, browser-only notes | Operational TSDF guide & honest data limits |

---

## Stewardship Licensing, Citation & Provenance

Data sovereignty does not end at access tiers; it also shapes how repositories declare **reuse rights, citation metadata, and record-level provenance** (see [pfGuides: Licensing & Provenance](https://byandell.github.io/pfGuides/topics/provenance/)):

- **Stewardship & noncommercial licensing**: Public repositories serving communities often use licenses that permit study and community reuse while blocking commercial extraction — such as **CC BY-NC-SA 4.0** (paired with an Indigenous Governance Notice in `TieredSovereignDataFramework`), **PolyForm Noncommercial 1.0.0** (`policy-sentinel`, `ResIST`), or a domain-specific **Community License** (`dynamic-drought-module`, binding deployments to TSDF and mandatory data provenance). Keep standard/framework licenses cleanly separate from individual tool licenses.
- **Machine-readable citation & attribution**: Ship `CITATION.cff` for academic and policy citation alongside `NOTICE` or generated `THIRD-PARTY-NOTICES.txt` files so downstream users know the exact provenance and license of bundled assets and libraries.
- **Honest provenance & non-inference (IEEE 2890-2025)**: Rather than silently filling gaps or guessing community affiliation, record explicit provenance states — `known`, `unknown`, `withheld`, or `not_applicable` (`ocr-engine-next`'s observational hash-chained ledger) — stamp source agency/date disclaimers onto exported briefings (`policy-sentinel`, `dynamic-drought-module`), and retain explicit missingness (`climate-action-taskforce`: a public "no-match" never implies a Tribe lacks a plan).

---

## Five Takeaways for Data Scientists

1. **Default closed, open by explicit decision**: Treat unclassified data as restricted until authorized representatives approve release, carry the strictest tier forward to derived outputs, and remember that public availability does not authorize AI/ML training.
2. **Bring your own data — don't centralize custody**: Build analytical engines and baseline layers that communities can self-host or run locally instead of pooling sovereign data in one central repository.
3. **Zero tracking is stewardship**: Avoid analytics, cookies, search logs, and map-view logs — *what* a community looks up can be as sensitive as the data itself.
4. **Never infer identity or fabricate completeness**: Record explicit provenance, missingness, and `unknown`/`withheld` states rather than using code or AI to guess Tribal affiliation or fill data gaps.
5. **Enforce boundaries in code, not just policy**: Derive tiers from verified manifests rather than filenames, and pair governance agreements with technical guardrails — `.gitignore` allowlists, automated leak scanners, offline no-egress tests, and human-logged AI/release gates.

*See [Data Access](access.md) for how these projects move data on the web, [Deploy a Serverless Interactive Website](../github/pages/serverless.md) for their deployment pipelines, and [byandell/pfGuides](https://github.com/byandell/pfGuides) for detailed notes.*
