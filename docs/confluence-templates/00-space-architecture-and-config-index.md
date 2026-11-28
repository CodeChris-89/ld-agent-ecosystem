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
    └── [INIT-KEY] Initiative Name (e.g., "[LND-101] CRM Opportunity Pipeline Rollout")
        ├── [LND-101] Learning Design Spec (LDS) <-- Canonical Spec produced by @to-learning-spec
        ├── [LND-101] SME Discovery & Gap Brief  <-- Async SME questions & extracted transcript notes
        ├── [LND-101] Initiative Decision Log    <-- Optional local ADRs if complex
        ├── [LND-104] Rise Storyboard — Module 1 <-- Produced by @implement-rise
        ├── [LND-105] Synthesia Script — Demo 1  <-- Produced by @implement-synthesia
        ├── [LND-106] WalkMe Blueprint — Opp Flow<-- Produced by @implement-walkme
        ├── [LND-107] Workshop Run-of-Show       <-- Produced by @implement-workshop
        └── [LND-101] QA & Localization Reports  <-- Produced by @qa-review & @localize-pack
```

> **Page Naming Rule:** Prefix every initiative folder, spec, and storyboard page title with its **Jira Key in brackets** (e.g., `[LND-101] Learning Design Spec — CRM Opportunity Pipeline`). This lets Langdock’s Confluence search locate exact specs and storyboards reliably in one query.

---

## 2. Copy-Ready Template: `00 — L&D Ecosystem Config Index`

Copy the Markdown below into your root Confluence page titled **`00 — L&D Ecosystem Config Index`** and replace bracketed placeholders (`<...>`) with your live URLs/keys once created:

```markdown
# 00 — L&D Ecosystem Config Index (Agent Pointer Map)

> **Purpose:** Canonical configuration map read by Langdock L&D Agents and Instructional Designers. Update this page whenever Confluence space keys, Jira project keys, SharePoint root folders, or supported target languages change.

## 1. System Locations & Keys

| System | Identifier / Key | Canonical Root Location / Convention |
| :--- | :--- | :--- |
| **Confluence Space** | `LND` | `<https://your-org.atlassian.net/wiki/spaces/LND>` |
| **Initiatives Parent Page** | `02 — Training Initiatives` | Page ID: `<CONFLUENCE_PAGE_ID>` |
| **Global Glossary & DNT** | `Global Corporate Glossary & DNT Registry` | Page ID: `<CONFLUENCE_PAGE_ID>` |
| **Jira Project Key** | `LND` | `<https://your-org.atlassian.net/jira/software/c/projects/LND>` |
| **SharePoint Source Hub** | `L&D-Production` | `/Sites/LD-Production/Initiatives/[JIRA-EPIC-KEY]/` |

## 2. SharePoint Initiative Folder Convention

For each new Jira Epic (`[LND-XXX]`), store binary and Office files in SharePoint under:
- `/01-SME-Inputs/` — Raw SME slide decks, SOP PDFs, Teams SME interview transcripts (`.docx`/`.vtt`)
- `/02-Authoring-Packs/` — Magic Import `.docx`/`.md` files for Articulate Rise 360, M365 Copilot `.pptx`/`.docx` source packs
- `/03-Master-Exports/` — Signed-off Master `.pptx`, `.docx`, SCORM packages, Synthesia MP4s, Rise XLIFF exports
- `/04-Localized-Packages/` — Per-language localized exports (`/de-DE/`, `/fr-FR/`, `/es-ES/`, etc.)

## 3. Language & Localization Defaults

- **Master Authoring Language:** `en-US` (or `en-GB` — specify corporate standard: `<en-US>`)
- **Localization Gate:** Strictly **post–Master Sign-Off** (`Jira Status = Master Locked`). Never localize unapproved drafts.
- **Standard Target Languages & Expansion Budgets:**

| Locale | Language | Text Expansion vs. EN | Spoken Duration vs. EN | Key Modality Watchout |
| :--- | :--- | :--- | :--- | :--- |
| `de-DE` | German | +25% to +35% | +15% to +20% | WalkMe balloon width; compound nouns in Rise tabs/buttons; Synthesia scene overflow |
| `fr-FR` | French | +20% to +30% | +15% | WalkMe microcopy & Rise Flashcards/Process headers |
| `es-ES` / `es-419` | Spanish | +20% to +30% | +15% to +20% | Fast syllable cadence in Synthesia avatar voiceovers |
| `pt-BR` | Portuguese (Brazil) | +20% to +25% | +15% | UI term divergence vs. `pt-PT` — enforce Glossary strictly |
| `zh-CN` | Simplified Chinese | -10% to +5% (char width varies) | -5% to +5% | Line-break wrapping in WalkMe & PPTX; font glyph support |
| `ja-JP` | Japanese | -5% to +15% | +10% to +15% | Honorific/formality register (`Desu/Masu`); UI katakana terms |

## 4. Authoring Tool Landscape & Handoff Mode

| Modality | Tool Version / Tier | Agent Output Format (Handoff Contract) |
| :--- | :--- | :--- |
| **Interactive eLearning** | Articulate Rise 360 (with AI Assistant & Magic Import) | Confluence Block Storyboard + Magic-Import `.md`/`.docx` + Rise AI Prompt Pack |
| **AI Video** | Synthesia (Browser Studio, no API) | Confluence Scene Script Table (~135 WPM) + Synthesia AI Assistant & PPTX-Import Prompt Pack |
| **Digital Adoption (DAP)** | WalkMe | Confluence Technical & UX Step Blueprint (URL/Screen rules, UI element hints, capped balloon copy, Goals) |
| **Live / Virtual ILT** | Microsoft PowerPoint, Word & Teams (with M365 Copilot) | Confluence Run-of-Show + Facilitator/Participant Guides + M365 Copilot PPT/Word Prompt Pack |

## 5. Two-Step Commit Governance Rule (Mandatory for All Agents)

Because Langdock Workflows are not active, **no Agent or Skill may create or overwrite a Confluence page or Jira issue silently**:
1. **Preview First:** Output a structured summary/preview of the proposed Confluence update or Jira ticket batch in chat.
2. **Confirm:** Wait for explicit user approval (e.g., *"Publish to Confluence"*, *"Create Jira tickets"*) before executing write actions.
```
