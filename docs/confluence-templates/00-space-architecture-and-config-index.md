# Confluence Space Architecture & Ecosystem Config Index

In Matt Pocock’s engineering skill suite, `/setup-matt-pocock-skills` writes a compact pointer block into `AGENTS.md` / `CLAUDE.md` so every agent knows where issues, glossaries, and ADRs live. Because Langdock Skills are stateless across chats, **one canonical root page in Confluence (`00 — L&D Ecosystem Config Index`)** serves that exact function for all 4 Langdock Agents.

Pin this Confluence space (or the `00 Governance & Config` parent folder) as an attached **Knowledge Base** on all 4 Langdock Agents.

---

## 1. Recommended Confluence Space Page Tree

Create a dedicated Confluence Space (recommended Space Key: `LND`) with the following page hierarchy:

```text
LND (Learning & Development Hub)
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
    └── [INIT-KEY] Initiative Name (e.g., "[LND-101] CRM Opportunity Pipeline Rollout") <-- Scaffolded by @init-project
        ├── [LND-101] Learning Design Specification (LDS) — CRM Opportunity Pipeline <-- Produced by @to-learning-spec
        ├── [LND-101] SME Discovery & Gap Brief — CRM Opportunity Pipeline           <-- Produced by @to-sme-questionnaire
        ├── [LND-102] Executive Why & Process Overview — Synthesia Script            <-- Produced by @implement-synthesia
        ├── [LND-103] Mastering CPQ Judgment — Rise 360 Storyboard                   <-- Produced by @implement-rise
        ├── [LND-104] First-Time Quote Guide — WalkMe Blueprint                      <-- Produced by @implement-walkme
        ├── [LND-105] Deal Coaching Clinic — Workshop Blueprint                      <-- Produced by @implement-workshop
        ├── [LND-103] Mastering CPQ Judgment — QA Review Report                      <-- Produced by @qa-review
        └── [LND-106] Mastering CPQ Judgment — Localization Pack (de-DE)             <-- Produced by @localize-pack
```

> **Page Naming & Auto-Parent Rule:** Prefix every initiative parent page, spec, storyboard, QA report, and localization pack title with its **Jira Key in brackets** (e.g., `[LND-101] Learning Design Specification (LDS) — <Title>`). Always search and resolve Confluence pages by their **exact `[JIRA-KEY]` title prefix**. At project kickoff, **`@init-project` in Agent 1** mints the Jira Parent Epic (`[LND-XXX]`) and scaffolds the `[LND-XXX] <Initiative Name>` parent page under `02 — Training Initiatives` (cross-linking both). As a safety fallback, if an Agent ever publishes a child artifact when `[LND-XXX] <Initiative Name>` does not exist yet, the Agent creates that parent page first before publishing the child page.

---

## 2. Copy-Ready Template: `00 — L&D Ecosystem Config Index`

Copy the Markdown below into your root Confluence page titled **`00 — L&D Ecosystem Config Index`** and replace bracketed placeholders (`<...>`) with your live URLs/keys once created:

```markdown
# 00 — L&D Ecosystem Config Index (Agent Pointer Map)

> **Purpose:** Canonical configuration map read by Langdock L&D Agents and Instructional Designers. Update this page whenever Confluence space keys, Jira project keys, SharePoint root folders, or supported target languages change.

## 1. System Locations & Keys

| System | Identifier / Key | Canonical Root Location / Lookup Convention |
| :--- | :--- | :--- |
| **Confluence Space** | `LND` | `<https://your-org.atlassian.net/wiki/spaces/LND>` |
| **Initiatives Parent Page** | `02 — Training Initiatives` | Exact Title Lookup: `02 — Training Initiatives` (Optional Page ID: `<CONFLUENCE_PAGE_ID>`) |
| **Global Glossary & DNT** | `Global Corporate Glossary & DNT Registry` | Exact Title Lookup: `Global Corporate Glossary & DNT Registry` (under `01 — Domain Glossaries & Decision Logs`) |
| **Jira Project Key** | `LND` | `<https://your-org.atlassian.net/jira/software/c/projects/LND>` |
| **SharePoint Source Hub** | `L&D-Production` | `/Sites/LD-Production/Initiatives/[JIRA-EPIC-KEY]/` *(or direct file upload/download in Langdock Chat)* |

## 2. SharePoint Initiative Folder Convention

For each new Jira Epic (`[LND-XXX]`), store binary and Office files in SharePoint under:
- `/01-SME-Inputs/` — Raw SME slide decks, SOP PDFs, Teams SME interview transcripts (`.docx`/`.vtt`)
- `/02-Authoring-Packs/` — Magic Import `.docx`/`.md` files & custom `.html` Code Blocks for Articulate Rise 360, standalone `.html` Interactive Job Aids, WalkMe CSVs, M365 Copilot `.pptx`/`.docx` source packs
- `/03-Lead-Exports/` — Signed-off English Lead `.pptx`, `.docx`, `.html` Job Aids, SCORM packages, Synthesia MP4s, Rise XLIFF exports
- `/04-Localized-Packages/` — Per-project localized exports (`/de-DE/`, `/nl-NL/`, `/sv-SE/`, `/pl-PL/`, `/cs-CZ/`, `/ro-RO/`, `/it-IT/`, including localized `COPY`-isolated `.html` Code Blocks & Job Aids)

## 3. Language & Localization Governance

- **Lead Authoring Language (Mandatory on All Projects):** **English (`en`)** is **always** the Lead Language. Every initiative is scoped, story-boarded, QA’d, and SME-approved in English first.
- **Per-Project Target Language Selection:** Additional translation languages are selected **on a per-project basis** during Discovery (`@grill-discovery`) and locked in the project’s Confluence LDS (`None — English Only`, or any subset of the 7 supported languages below).
- **Localization Gate:** Strictly **post–Lead Sign-Off** (Jira Story `Done` + label `lead-locked`). Never translate unapproved drafts.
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
| **Interactive / Printable Job Aid** | Standalone Zero-CDN HTML/CSS/JS + `@media print` (`modality:job-aid`) | Confluence Interactive Job Aid Blueprint (SME Logic + Appendix `.html`) + Downloadable `[JIRA-KEY]-Job-Aid.html` |
| **AI Video** | Synthesia (Browser Studio, no API) | Confluence Scene Script Table (~135 WPM) + Synthesia AI Assistant & PPTX-Import Prompt Pack |
| **Digital Adoption (DAP)** | WalkMe | Confluence Technical & UX Step Blueprint (URL/Screen rules, UI element hints, capped balloon copy, Goals) |
| **Live / Virtual ILT** | Microsoft PowerPoint, Word & Teams (with M365 Copilot) | Confluence Run-of-Show + Facilitator/Participant Guides + Optional `.html` Case Board + M365 Copilot PPT/Word Prompt Pack |

- **Rise Native+ Interactive HTML Brand Tokens (Used by `@interactive-code-and-visuals`):**
  - `--brand-accent`: `<#0F52BA — replace with your Rise 360 Theme Accent Hex>`
  - `--font-sans`: `<system-ui, -apple-system, "Segoe UI", Roboto, sans-serif>`
  - **Surface & Code Contract:** Clean light editorial canvas (`#FFFFFF` / `#F8FAFC`), zero external CDNs, 100% of learner/ARIA strings isolated in top-of-file `const COPY = { ... }`, fluid heights (`min-block-size`), and `@media print` support on Job Aids.

## 5. Two-Step Commit Governance Rule (Mandatory for All Agents)

Because Langdock Workflows are not active, **no Agent or Skill may create or overwrite a Confluence page or Jira issue silently**:
1. **Preview First:** Output a structured summary/preview of the proposed Confluence update or Jira ticket batch in chat.
2. **Confirm:** Wait for explicit user approval (e.g., *"Publish to Confluence"*, *"Create import file"*, *"Apply updates"*) before executing write actions.
3. **Jira Is Update-Only:** The Jira integration cannot create issues. People create Epics by hand and import Stories from the CSV file Agent 2 generates; agents only read, update, and comment.
```
