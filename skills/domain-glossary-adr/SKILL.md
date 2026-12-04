---
name: Domain Glossary, DNT & Decision Records
slug: domain-glossary-adr
description: Use when a term, role name, acronym or software UI label needs one canonical English spelling, a plain definition, a Do-Not-Translate (DNT) rule or a Synthesia pronunciation, or when a real scope or modality trade-off should be recorded as a Learning Design Decision Record (LD-ADR) in Confluence. Trigger on "what do we call X?", "is this in the glossary?", "should this button name be translated?", "log this decision". Not for writing the spec itself (to-learning-spec).
---

# Domain Glossary, DNT & Decision Records (`domain-glossary-adr`)

Adapted from Matt Pocock’s `ubiquitous-language` (`GLOSSARY.md`) and `ADRs`, tailored for **Confluence** and **multilingual L&D production**.

Because Langdock chats are stateless across sessions and teammates, **terminology drift** (*"Client"* vs. *"Account"* vs. *"Customer"*) and **relitigated scope decisions** destroy quality across Rise, Synthesia, WalkMe, and Workshops. This skill keeps Confluence as the single source of truth.

---

## 1. Read-Before-Write Protocol

1. Before drafting a Learning Design Spec, Storyboard, Script, QA Audit, or Localization Pack, **search Confluence** for:
   - `00 — L&D Ecosystem Config Index` (to confirm Space & Language settings)
   - `Global Corporate Glossary & DNT Registry`
   - Any domain- or initiative-specific Glossary & `Learning Design Decision Log` under `01 — Domain Glossaries & Decision Logs` or `02 — Training Initiatives/[CST-XXX]`.
2. Enforce existing **Canonical Lead Terms (`en`)** and **never** use listed *Deprecated / Forbidden Synonyms*.

---

## 2. Capturing Glossary & Do-Not-Translate (DNT) Entries

Whenever a discovery interview, SME document, or storyboard surfaces a new domain concept, role name, acronym, or literal software UI string, propose an entry with these exact fields:

- **Canonical Lead Term (`en`):** Exact English spelling and capitalization (English is always the Lead Language).
- **Plain-Language Definition:** Crisp 1-sentence learner-facing explanation.
- **Deprecated Synonyms:** Confusing aliases that authors and SMEs must stop using.
- **Term Type:** `Concept` | `UI-Label` | `Role` | `Brand/Product`.
- **DNT / UI Localization Rule:**
  - If the software UI is **English-only** in the project’s selected regions: mark UI strings as **`DNT`** (keep bold English `"UI String"` + bracketed local meaning on first mention in localized courses).
  - If the software UI **is localized**: record or request the exact localized UI string for the project’s selected languages from the supported catalog (`de-DE` German, `nl-NL` Dutch, `sv-SE` Swedish, `pl-PL` Polish, `cs-CZ` Czech, `ro-RO` Romanian, `it-IT` Italian) so WalkMe and Rise match the live screen verbatim.
- **Synthesia Phonetic Cue (when non-obvious):** Add spoken phonetic guidance for acronyms, codenames, or brand terms (e.g., `SOX 404` → `Socks four-oh-four`).

---

## 3. When to Propose a Learning Design Decision Record (`LD-ADR`)

Do **not** log an `LD-ADR` for routine instructional formatting. Propose an `LD-ADR` **only** when a decision:
1. Involves a **real trade-off** with consequences (e.g., pushing back on a requested 40-min course in favor of WalkMe + a 10-min Rise scenario module),
2. Excludes plausible scope that stakeholders or SMEs might later assume is included, **or**
3. Deviates from standard localization/accessibility/assessment policy (e.g., using subtitles instead of voice dubbing for an executive clip, or enforcing an 85% gated pass mark).

### Required `LD-ADR` Structure
- **ID & Title:** `LD-ADR-XXX: [Action-Oriented Decision Title]`
- **Status & Metadata:** `Proposed | Accepted`, Date, Linked Initiative (`[CST-XXX]`), Deciders (ID + Sponsor/SME).
- **Context & Problem:** 2–4 sentences explaining what forced the choice.
- **Options Considered:** Brief bullets comparing realistic alternatives.
- **Decision:** 1–2 direct sentences stating what we will and will not build.
- **Consequences & Trade-Offs:** Positive gains + accepted operational risks/dependencies.

---

## 4. Two-Step Commit Protocol (Confluence Write Safety)

Never overwrite a Confluence Glossary or Decision Log silently:
1. **Preview Diff in Chat:** Render a clean Markdown table of the proposed new/updated Glossary rows or the proposed `LD-ADR` block, naming the exact target Confluence page title/URL.
2. **Wait for Approval:** Ask *"Reply `save to confluence` (or note edits) to append these entries."* Only invoke the Confluence write/update tool after explicit user confirmation.

---

## Next Step

Next: Go back to the step you were on before saving these entries. Not sure where an item stands? Run `@whats-next` with its key.
