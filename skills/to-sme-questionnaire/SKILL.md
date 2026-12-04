---
name: SME Discovery & Gap Questionnaire
slug: to-sme-questionnaire
description: Use when open questions that only a subject matter expert can answer block the spec: turns discovery gaps, SOPs, decks and Teams transcripts into a 15-minute async SME Discovery & Gap Brief of 7-10 questions, or a 25-minute live interview guide. Trigger on "questions for the SME", "SME brief", "interview guide", "what do we still need from the expert?".
---

# SME Discovery & Gap Questionnaire (`to-sme-questionnaire`)

Adapted from Matt Pocock’s `/to-questionnaire` skill and Action Mapping.

Subject Matter Experts are chronically short on time. Handing an SME a blank page (*"Tell us what goes in the training"*) produces unfocused slide dumps. This skill turns open gaps from `@grill-discovery` and raw source materials into a **15-minute async SME Discovery & Gap Brief** (or a time-boxed 25-minute live interview script).

---

## 1. Preparation Rules

1. Read all available source context first: `@grill-discovery` notes, SharePoint SOPs/decks, Teams transcripts, and the Confluence Domain Glossary.
2. Separate **what we can already infer** (put into a quick `[Confirm / Correct]` block) from **true factual or behavioral gaps** that only the SME can answer.
3. Cap async questionnaires at **7–10 high-leverage questions total** so an SME can finish in one sitting.

---

## 2. Required Output Structure (`[CST-XXX] SME Discovery & Gap Brief`)

Format the document cleanly using these four sections:

### Section 1: Header & Pre-Filled Baseline (Verify Only — 2 Mins)
- Target SME(s), Instructional Designer, Due Date, Estimated Time (`~15 mins`).
- **Baseline Summary (`[Confirmed]` or inline edit):** 3–4 bullets summarizing target learner role, trigger moment, and system/process context extracted from existing docs.

### Section 2: Action & Mistake Elicitation (5 Mins)
Ask tailored versions of these behavioral questions (adapted to the specific topic—never generic boilerplate):
1. **Observable Job Performance:** What 2–3 concrete actions distinguish someone doing `<specific workflow>` right vs. struggling 30 days after launch?
2. **Plausible Mistakes (Scenario Fuel):** What are the top 2–3 tempting mistakes people make on `<specific workflow>`, and what breaks downstream when they make them?
3. **Memorize vs. In-App Support:** Which rules must be recalled immediately under time pressure vs. looked up via an on-screen WalkMe tip or reference?

### Section 3: Targeted Domain, UI & Localization Gaps (5 Mins)
Numbered, concrete questions closing exact gaps found in source docs—for example:
- Exact decision thresholds, exception routing, or approval rules.
- Regional/locale variations across the project’s selected target markets (*"Does this process or UI label differ across our selected markets [Germany, Netherlands, Sweden, Poland, Czechia, Romania, Italy], or is the software UI English-only?"*).
- Access to staging/sandbox environments or sample records for WalkMe element targeting and clean screen captures.

### Section 4: Realistic Scenario Seed (3 Mins)
Prompt the SME for **one real, non-obvious edge case** (Situation → Tempting Wrong Choice → Right Choice & Why) to anchor Rise branching scenarios or Workshop cases.

*(Optional Mode — Live Interview Guide: If the user asks for a **live SME call script**, add minute-by-minute timeboxes `[00:00–03:00]`, `[03:00–12:00]`, etc., and red-flag redirect phrases for keeping SMEs out of encyclopedic tangents.)*

---

## 3. Delivery & Two-Step Commit

1. Present the complete draft in chat (or Langdock Canvas).
2. Ask whether the user wants to:
   - **Publish to Confluence** as `[CST-XXX] SME Discovery & Gap Brief — <Title>` under parent page `02 — Training Initiatives / [CST-XXX] <Initiative Name>` (if the `[CST-XXX] <Initiative Name>` parent page does not exist yet under `02 — Training Initiatives`, create that parent page first upon confirmation), **and/or**
   - **Generate a downloadable `.docx` / `.md` file** in chat (via Langdock File Creation) to send directly to the SME in Teams/Outlook and save to SharePoint `/01-SME-Inputs/`.

---

## Next Step

Next: Send the brief to the Lead SME and set `Needs SME input` = Yes on the initiative. When the answers arrive, draft the spec with `@to-learning-spec` in Agent 1. Not sure where an item stands? Run `@whats-next` with its key.
