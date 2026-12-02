# Confluence Space Architecture & Ecosystem Config Index

In Matt Pocock’s engineering skill suite, `/setup-matt-pocock-skills` writes a compact pointer block into `AGENTS.md` / `CLAUDE.md` so every agent knows where issues, glossaries, and ADRs live. Because Langdock Skills are stateless across chats, **one canonical root page in Confluence (`00 — L&D Ecosystem Config Index`)** serves that exact function for all 4 Langdock Agents.

Pin this Confluence space (or the `00 Governance & Config` parent folder) as an attached **Knowledge Base** on all 4 Langdock Agents.

---

## 1. Recommended Confluence Space Page Tree

Create a dedicated Confluence Space (recommended Space Key: `CST`) with the following page hierarchy:

```text
CST (Learning & Development Hub)
├── 00 — L&D Ecosystem Config Index              <-- Root pointer page ("AGENTS.md" equivalent)
│   ├── Pedagogical, Brand & Modality Standards  <-- Human-readable mirror of pedagogy-and-brand-voice
│   └── QA & Localization Governance Checklist
│
├── 01 — Domain Glossaries & Decision Logs
│   ├── Global Corporate Glossary & DNT Registry <-- Cross-company terms, brand names, UI globals
│   ├── [Domain/Product A] Glossary & DNT        <-- Product-specific UI strings & translations
│   └── Learning Design Decision Log (LD-ADRs)   <-- Cross-initiative architectural trade-offs
│
└── 02 — Training Initiatives
    └── [CST-XXX] Initiative Name (e.g., "[CST-001] CRM Opportunity Pipeline Rollout") <-- Scaffolded by @init-project
        ├── [CST-001] Learning Design Specification (LDS) — CRM Opportunity Pipeline <-- Produced by @to-learning-spec
        ├── [CST-001] SME Discovery & Gap Brief — CRM Opportunity Pipeline           <-- Produced by @to-sme-questionnaire
        ├── [CST-001-01] Executive Why & Process Overview — Synthesia Script         <-- Produced by @implement-synthesia
        ├── [CST-001-02] Mastering CPQ Judgment — Rise 360 Storyboard                <-- Produced by @implement-rise
        ├── [CST-001-03] First-Time Quote Guide — WalkMe Blueprint                   <-- Produced by @implement-walkme
        ├── [CST-001-04] Deal Coaching Clinic — Workshop Blueprint                   <-- Produced by @implement-workshop
        ├── [CST-001-02] Mastering CPQ Judgment — QA Review Report                   <-- Produced by @qa-review
        └── [CST-001-05] Mastering CPQ Judgment — Localization Pack (de-DE)          <-- Produced by @localize-pack
```

> **Page Naming & Auto-Parent Rule:** Prefix every initiative parent page, spec, storyboard, QA report, and localization pack title with its **key in brackets**: the initiative key `[CST-XXX]` for initiative-level pages (e.g., `[CST-001] Learning Design Specification (LDS) — <Title>`), and the work item key `[CST-XXX-NN]` for storyboards, QA reports and localization packs (e.g., `[CST-001-02] Mastering CPQ Judgment — Rise 360 Storyboard`). Keys come from the SharePoint lists `L&D Initiatives` and `L&D Work Items`. Always search and resolve Confluence pages by their **exact key prefix**. At project kickoff, **`@init-project` in Agent 1** creates the initiative row (`CST-XXX`) and scaffolds the `[CST-XXX] <Initiative Name>` parent page under `02 — Training Initiatives` (cross-linking both). As a safety fallback, if an Agent ever publishes a child artifact when `[CST-XXX] <Initiative Name>` does not exist yet, the Agent creates that parent page first before publishing the child page.

---

## 2. Copy-Ready Template: `00 — L&D Ecosystem Config Index`

Copy the Markdown below into your root Confluence page titled **`00 — L&D Ecosystem Config Index`** and replace bracketed placeholders (`<...>`) with your live URLs/keys once created:

```markdown
# 00 — L&D Ecosystem Config Index (Agent Pointer Map)

> **Purpose:** Canonical configuration map read by Langdock L&D Agents and Instructional Designers. Update this page whenever Confluence space keys, SharePoint list names, SharePoint root folders, or supported target languages change.

## 1. System Locations & Keys

| System | Identifier / Key | Canonical Root Location / Lookup Convention |
| :--- | :--- | :--- |
| **Confluence Space** | `CST` | `<https://your-org.atlassian.net/wiki/spaces/CST>` |
| **Initiatives Parent Page** | `02 — Training Initiatives` | Exact Title Lookup: `02 — Training Initiatives` (Optional Page ID: `<CONFLUENCE_PAGE_ID>`) |
| **Global Glossary & DNT** | `Global Corporate Glossary & DNT Registry` | Exact Title Lookup: `Global Corporate Glossary & DNT Registry` (under `01 — Domain Glossaries & Decision Logs`) |
| **Initiatives List** | `L&D Initiatives` | `<https://your-org.sharepoint.com/sites/LD-Production/Lists/LD%20Initiatives>` (one row per training, key `CST-XXX`) |
| **Work Items List** | `L&D Work Items` | `<https://your-org.sharepoint.com/sites/LD-Production/Lists/LD%20Work%20Items>` (one row per deliverable / slice / translation, key `CST-XXX-NN`) |
| **SharePoint Source Hub** | `L&D-Production` | `/Sites/LD-Production/Initiatives/[CST-XXX]/` *(or direct file upload/download in Langdock Chat)* |

## 2. SharePoint Initiative Folder Convention

For each new initiative row (`[CST-XXX]`), store binary and Office files in SharePoint under:
- `/01-SME-Inputs/` — Raw SME slide decks, SOP PDFs, Teams SME interview transcripts (`.docx`/`.vtt`)
- `/02-Authoring-Packs/` — Magic Import `.docx`/`.md` files & custom `.html` Code Blocks for Articulate Rise 360, standalone `.html` Interactive Job Aids, WalkMe CSVs, M365 Copilot `.pptx`/`.docx` source packs
- `/03-Lead-Exports/` — Signed-off English Lead `.pptx`, `.docx`, `.html` Job Aids, SCORM packages, Synthesia MP4s, Rise XLIFF exports
- `/04-Localized-Packages/` — Per-project localized exports (`/de-DE/`, `/nl-NL/`, `/sv-SE/`, `/pl-PL/`, `/cs-CZ/`, `/ro-RO/`, `/it-IT/`, including localized `COPY`-isolated `.html` Code Blocks & Job Aids)

## 3. Language & Localization Governance

- **Lead Authoring Language (Mandatory on All Projects):** **English (`en`)** is **always** the Lead Language. Every initiative is scoped, story-boarded, QA’d, and SME-approved in English first.
- **Per-Project Target Language Selection:** Additional translation languages are selected **on a per-project basis** during Discovery (`@grill-discovery`) and locked in the project’s Confluence LDS (`None — English Only`, or any subset of the 7 supported languages below).
- **Localization Gate:** Strictly **post–Lead Sign-Off** (work item `Done` + `Lead locked` = Yes). Never translate unapproved drafts.
- **Supported Target Language Catalog & Expansion Budgets:**

| Locale | Language | Text Expansion vs. EN | Spoken Duration vs. EN | Key Modality & Linguistic Watchouts |
| :--- | :--- | :--- | :--- | :--- |
| `de-DE` | **German** | +25% to +35% | +15% to +20% | WalkMe balloon width; long compound nouns in Rise tabs/buttons; Synthesia scene overflow |
| `nl-NL` | **Dutch** | +15% to +25% | +10% to +15% | Compound nouns in headers/buttons; maintain consistent `je/jij` vs. `u` register |
| `sv-SE` | **Swedish** | +5% to +15% | +5% to +10% | Compound words; verify `å/ä/ö` rendering and concise imperative microcopy in WalkMe |
| `pl-PL` | **Polish** | +20% to +30% | +15% to +20% | Case inflection & gendered verb forms (keep `DNT` UI strings quoted); verify `ą/ć/ę/ł/ń/ó/ś/ź/ż` encoding |
| `cs-CZ` | **Czech** | +15% to +25% | +10% to +15% | Case inflection & gendered participles; `Vy` (`vykání`) vs. `ty`; verify `č/ď/ě/ň/ř/š/ť/ů/ž` encoding |
| `ro-RO` | **Romanian** | +20% to +30% | +15% to +20% | Enforce true UTF-8 comma-below `ș`/`ț` (never legacy cedilla `ş`/`ţ`) across PPTX/Rise/WalkMe |
| `it-IT` | **Italian** | +20% to +30% | +15% to +20% | Fast spoken syllable cadence in Synthesia voiceovers; article/preposition expansion in UI headers |

## 4. Authoring Tool Landscape, Design Tokens & Handoff Mode

| Modality | Tool Version / Tier | Agent Output Format (Handoff Contract) |
| :--- | :--- | :--- |
| **Interactive eLearning** | Articulate Rise 360 (Magic Import + AI Assistant + Native HTML `Code` Blocks) | Confluence Block Storyboard (with Appendix `.html`) + Magic-Import `.md`/`.docx` + Zero-CDN `.html` Code Blocks & Insertion Manifest + Rise AI Prompt Pack |
| **Interactive / Printable Job Aid** | Standalone Zero-CDN HTML/CSS/JS + `@media print` (Modality `Job aid`) | Confluence Interactive Job Aid Blueprint (SME Logic + Appendix `.html`) + Downloadable `[CST-XXX-NN]-Job-Aid.html` |
| **AI Video** | Synthesia (Browser Studio, no API) | Confluence Scene Script Table (~135 WPM [G6]) + Synthesia AI Assistant & PPTX-Import Prompt Pack |
| **Digital Adoption (DAP)** | WalkMe | Confluence Technical & UX Step Blueprint (URL/Screen rules, UI element hints, capped balloon copy, Goals) |
| **Live / Virtual ILT** | Microsoft PowerPoint, Word & Teams (with M365 Copilot) | Confluence Run-of-Show + Facilitator/Participant Guides + Optional `.html` Case Board + M365 Copilot PPT/Word Prompt Pack |

- **Rise Native+ Interactive HTML Brand Tokens (Used by `@interactive-code-and-visuals`):**
  - `--brand-accent`: `<#0F52BA — replace with your Rise 360 Theme Accent Hex>`
  - `--font-sans`: `<system-ui, -apple-system, "Segoe UI", Roboto, sans-serif>`
  - **Surface & Code Contract:** Clean light editorial canvas (`#FFFFFF` / `#F8FAFC`), zero external CDNs, 100% of learner/ARIA strings isolated in top-of-file `const COPY = { ... }`, fluid heights (`min-block-size`), and `@media print` support on Job Aids.

## 5. Guardrails (Live Values)

Agents read this table, and its values win over the numbers written in skills. Change a value here to try it during the pilot. Once an `LD-ADR` accepts the change, update `docs/guardrails.md` in the repo (`python3 scripts/guardrails.py set <ID> <value>`) so new skill uploads match. Start by copying the table from `docs/guardrails.md`.

| ID | Guardrail | Value | Unit | Decision |
| :--- | :--- | :--- | :--- | :--- |
| G1 | Default max seat time per self-paced e-learning | 15 [G1] | minutes | Starting guess |
| G2 | Hard ceiling per self-paced e-learning | 20 [G2] | minutes | Starting guess |
| `…` | *Copy the remaining rows (G3–G14) from `docs/guardrails.md`.* | | | |

## 6. Two-Step Commit Governance Rule (Mandatory for All Agents)

Because Langdock Workflows are not active, **no Agent or Skill may create or overwrite a Confluence page or SharePoint list item silently**:
1. **Preview First:** Output a structured summary/preview of the proposed Confluence update or work item batch in chat.
2. **Confirm:** Wait for explicit user approval (e.g., *"Publish to Confluence"*, *"Create work items"*) before executing write actions.
```
