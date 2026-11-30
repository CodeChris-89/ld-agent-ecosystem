# L&D Agent & Skill Ecosystem (Langdock + Atlassian + M365)

A spec-driven Instructional Design and Training Operations ecosystem inspired by Matt Pocock’s `mattpocock/skills` spine (`setup` → `grill` → `to-spec` → `to-tickets` → `implement` → `review` → `retro`), engineered specifically for:

- **Control Plane:** Langdock Browser (4 Specialized Agents + 16 Modular `SKILL.md` Bundles + Live Canvas Interactive Prototyping)
- **Spec & Domain Memory:** Confluence (Learning Design Specs, Multilingual Glossaries, Decision Records, Storyboards + Appendix Canonical HTML Assets)
- **Backlog & Dependency Engine:** Jira (Epics → Modality Stories → Lead-Language Sign-Off Gate → Per-Project Localization Fan-Out)
- **Source & Office Assets:** SharePoint + Microsoft 365 Copilot (SME source docs, Teams transcripts, corporate `.pptx`/`.docx` last-mile generation, hosted `.html` Job Aids)
- **Target Authoring Modalities:** Articulate Rise 360 (combining Magic Import, AI Assistant, and zero-CDN custom HTML `Code` Blocks), Interactive / Printable Job Aids (`modality:job-aid`), Synthesia, WalkMe, and Live/Virtual Workshops (ILT/VILT)

---

## Core Architectural Principles

1. **Stateless Skills, Persistent Shared State:** Langdock Skills hold no cross-session memory and no version history. Every durable decision—including Appendix canonical `.html` code for custom interactive blocks—lives in **Confluence** and **Jira**, while this Git repository versions your `SKILL.md` files, Agent instructions, and templates.
2. **Content-First Iterative Studio + Sandbox Prototyping:** Instructional Designers can jump straight into **Agent 3's Sandbox Prototype Mode** in Langdock Canvas to co-design playable HTML simulations, worked examples, decision routers, or SVG visual explainers before Jira tickets even exist—and on active Jira deliverables, Agent 3 runs a **Two-Pass Iterative Flow** (Pass 1: Pedagogical Lesson Blueprints + live Canvas HTML prototypes → Pass 2: Full Storyboard + Execution Pack).
3. **Two-Step Chat Commit (No Workflows Required):** Until Langdock Workflows are enabled, write-capable Skills draft and preview Confluence pages or Jira ticket tables in chat first, executing integration write actions only after explicit L&D confirmation. The Jira integration can only update issues, so new Epics and Stories are created by a person (Stories in one step from a CSV import file that Agent 2 generates); the agents then set statuses, labels, and links by update.
4. **Paired Authoring Outputs (Storyboard + Tool Execution Pack):** Every `/implement-*` flow generates both a reviewable **Confluence Storyboard** (with code-free SME Logic Cards inline + Appendix HTML source for QA/i18n) and a **Tool-Native Execution Pack** (Rise stripped Magic Import `.docx` + zero-CDN `.html` Code Blocks & Insertion Manifest, `@media print` Interactive Job Aid `.html`, Synthesia 135-WPM scene script, WalkMe selector/balloon blueprint, or M365 Copilot PPT/Word prompt pack).
5. **English Lead + Per-Project Localization Gate (Including `COPY`-Isolated HTML):** **English (`en`)** is always the mandatory **Lead Language**—authored, QA’d, and signed off first (`Lead Locked` in Jira). Target translation languages are selected **per project** in the Learning Design Spec from the supported catalog (**German, Dutch, Swedish, Polish, Czech, Romanian, Italian**), governed by the Confluence **Multilingual Glossary & Do-Not-Translate (DNT) Registry**, with custom HTML `Code` Blocks and Job Aids isolating 100% of strings in a top-of-file `COPY` JSON object so `@localize-pack` emits ready-to-paste localized `.html` files automatically.

---

## Repository Structure

```text
ld-agent-ecosystem/
├── README.md
├── onboarding-and-architecture/      # Team Onboarding & Visual Architecture Suite
│   ├── 01-architecture-map.html      # Visual 3-plane system map of Agents, Memory, Tools & Skills
│   └── 03-ecosystem-overview-slides.html # Plain-language slideshow for non-technical viewers
├── scripts/
│   └── validate_and_package.py       # Validates Langdock SKILL.md limits & builds .zip bundles
├── docs/
│   ├── confluence-templates/         # Copy-ready Confluence Space & Page Templates
│   │   ├── 00-space-architecture-and-config-index.md
│   │   ├── 01-multilingual-glossary-and-dnt.md
│   │   ├── 02-learning-design-decisions-adr.md
│   │   ├── 03-sme-discovery-brief.md
│   │   ├── 04-learning-design-spec-lds.md
│   │   └── 05-modality-storyboard-index.md
│   ├── jira-setup/
│   │   └── jira-project-blueprint.md # Jira Issue Hierarchy, Statuses, Labels & Dependency Rules
│   └── rollout/                      # Admin Setup, Pilot Playbook & Future Workflow Upgrade Guide
├── skills/                           # Modular Langdock Skills (SKILL.md + supporting references/)
│   ├── pedagogy-and-brand-voice/
│   ├── domain-glossary-adr/
│   ├── init-project/
│   ├── grill-discovery/
│   ├── to-sme-questionnaire/
│   ├── to-learning-spec/
│   ├── to-jira-tickets/
│   ├── ld-status-and-handoff/
│   ├── implement-rise/
│   ├── interactive-code-and-visuals/
│   ├── implement-synthesia/
│   ├── implement-walkme/
│   ├── implement-workshop/
│   ├── qa-review/
│   ├── localize-pack/
│   └── retro-improve-ecosystem/
├── agents/                           # Complete Langdock Agent Configuration Specs (Agents 1–4)
└── dist/
    └── skills/                       # Generated .zip bundles ready for Langdock "Upload a skill"
```

---

## Validating & Packaging Skills for Langdock

Langdock allows direct upload of standalone `SKILL.md` files (for single-file skills) or `.zip` archives (for skills that bundle `references/` templates and rubrics). Run:

```bash
python3 scripts/validate_and_package.py
```

This checks every skill against Langdock’s documented limits (`name` ≤ 64 chars, `slug` ≤ 100 lowercase/dash chars, `description` ≤ 1,024 chars, `instructions` ≤ 50,000 chars, uncompressed bundle ≤ 20 MB) and outputs upload-ready `.zip` archives into `dist/skills/`.
