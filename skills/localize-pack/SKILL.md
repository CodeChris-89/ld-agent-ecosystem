---
name: Localize Lead-Locked Module Pack
slug: localize-pack
description: Use when translating a signed-off English Lead deliverable (work item Done + Lead locked) into the project's selected languages (German, Dutch, Swedish, Polish, Czech, Romanian, Italian): Rise storyboards and Code Block COPY JSON, Job aid HTML, Synthesia scripts with timing checks, WalkMe multi-language tables, and workshop decks and workbooks, one language per turn. Trigger on "translate", "localize", "German version", "language pack" or a translation work item key. Stops and warns if the English Lead is not locked yet.
---

# Localize Lead-Locked Module Pack (`localize-pack`)

Handles post–sign-off multi-language adaptation from **English (`en` — always our Lead Language)** into the specific subset of target languages selected for a project (**German `de-DE`, Dutch `nl-NL`, Swedish `sv-SE`, Polish `pl-PL`, Czech `cs-CZ`, Romanian `ro-RO`, Italian `it-IT`**) across **Articulate Rise 360 (including custom HTML `Code` Blocks)**, **Interactive / Printable Job Aids (Modality `Job aid`)**, **Synthesia**, **WalkMe**, and **M365 Workshops**.

---

## 1. Hard Pre-Flight Gate: Verify Lead Lock (`Done` + `Lead locked`) & Project Language Scope

1. Check the **translation item** (`Type` = `Translation`), its upstream **English Lead work item** (`Type` = `Lead EN`), the **Confluence Lead Storyboard**, the parent **LDS** (`Project Target Languages`), and the **Confluence Multilingual Glossary & DNT Registry**.
2. **Enforce Lead-Lock & Per-Project Scope Discipline:**
   - Verify **only** the languages explicitly selected for this project in the LDS/work item are generated.
   - If the English Lead Storyboard / work item has **not** passed SME sign-off (`Done` + `Lead locked`), **stop and warn the user**: translating an unapproved English Lead guarantees multi-language rework. Proceed only if explicitly overridden for a pilot test.
3. Confirm for each selected project language (`de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT`):
   - **Target Software UI Posture:** Read Section 6 of the LDS and the Confluence Glossary to confirm whether the underlying software UI is localized in this market (use exact localized UI labels from Glossary) or English-only (keep bold English `"UI String"` as `DNT` + add `[localized meaning]` in brackets on first occurrence only, never inflecting the English string).
   - **Formality & Grammatical Gender Register:** Apply the exact register locked in Section 6 of the LDS / `references/localization-workflows-by-tool.md`, using gender-neutral second-person/infinitive/plural constructions in heavily gendered languages (`pl-PL`, `cs-CZ`, `de-DE`, `ro-RO`, `it-IT`).
4. **Anti-Truncation Rule (Execute One Language per Turn):**
   - When a translation item (`[CST-XXX-NN]`) covers 2 or more selected languages (e.g., `de-DE, nl-NL, pl-PL`), **generate one target language completely per chat turn** (starting with the first requested locale, then prompting *"Reply `next: <locale>` to generate the next language pack"*). Never batch 3+ full localized storyboards into a single LLM response where tables risk token truncation!

---

## 2. Modality-Specific Localization Outputs

Follow the exact format for the deliverable's modality in `references/localization-workflows-by-tool.md`:

- **Articulate Rise 360 (Native Blocks + Custom HTML `Code` Blocks):**
  1. **Translator / Articulate Localization Glossary & DNT Brief** (scoped to the project's selected target languages).
  2. **Localized Native Block Table or XLIFF String Audit** enforcing tab/button/card character ceilings so `de-DE`, `pl-PL`, `ro-RO`, and `it-IT` headers never clip, and verifying clean UTF-8 diacritics.
  3. **Ready-to-Paste Localized `.html` Code Block File(s) (Whenever Appendix HTML Exists):** Because Rise XLIFF does not extract JavaScript strings inside `Code` Blocks, read each Appendix `.html` asset from the Confluence Storyboard, translate **only** its top-of-file `COPY` JSON object (setting `COPY.locale = "<locale>"`, enforcing Glossary/`DNT` rules and UTF-8 diacritics), and export downloadable `[CST-XXX-NN]-[LOCALE]-<BlockID>.html` files in chat (plus Appendix code on the Localization Pack page) ready to paste straight into the duplicated Rise course!
- **Interactive / Printable Job Aid (Modality `Job aid`):**
  1. Read the canonical Appendix `.html` source from `[CST-XXX-NN] <Title> — Interactive Job Aid Blueprint`, translate the `COPY` JSON object (setting `COPY.locale = "<locale>"`), verify `@media print` table headers stay concise under +30% expansion, and export the downloadable `[CST-XXX-NN]-[LOCALE]-Job-Aid.html` file in chat (for SharePoint `/04-Localized-Packages/<Locale>/`).
- **Synthesia Video:**
  1. **Scene-by-Scene Localized Voiceover & Timing Table:** `Scene #` | `Lead EN Duration (s)` | `Localized Spoken Script` | `Est. Spoken Seconds Check` | `Localized Phonetic Overrides` | `Localized On-Screen Text` | `Clean Localized Caption Text`.
  2. **Duration Overflow Auto-Tightening:** If a translated `de-DE`, `pl-PL`, `ro-RO`, or `it-IT` scene exceeds the English Lead scene duration by >18%, tighten phrasing concisely *before* pasting into Synthesia Studio so voiceover never rushes or clips animations!
- **WalkMe DAP:**
  1. **Downloadable WalkMe Multi-Language Table (`[CST-XXX-NN]-[LOCALE]-WalkMe-MultiLang.csv` / `.xlsx` generated in Chat + Markdown):** `Text ID` | `Element Type` | `Lead en` | `Localized Copy` | `Char Count vs. Hard Limit` | `UI Literal Check (DNT vs. Localized Screen Match)`.
- **Workshop (ILT/VILT):**
  1. **Downloadable Localized Slide & Participant Workbook `.docx` Source Packs** (plus localized `.html` Case Board / Takeaway Aid if Appendix HTML is present), generated in Chat via File Creation for SharePoint `/04-Localized-Packages/<Locale>/` + **M365 Copilot Localized Deck/Doc Prompts**, adapting workplace examples culturally while preserving exact `BO-*` behavioral rubrics.

---

## 3. Linguistic Self-Check & Two-Step Commit

Before presenting each language pack, run an internal check confirming **zero untranslated English leaks** (except intentional `DNT` terms), **zero mistranslated Glossary synonyms**, **accurate UTF-8 diacritics** (especially Polish `ą/ę/ł/ś/ż`, Czech `č/ě/ř/ů/ž`, and Romanian comma-below `ș/ț`), and **100% adherence to hard character/duration caps**. Preview in chat/Canvas and wait for confirmation before publishing to **Confluence** as **`[CST-XXX-NN] <Title> — Localization Pack (<Locale>)`** under `02 — Training Initiatives / [CST-XXX] <Initiative Name>`, exporting downloadable files in chat, and updating the translation item in `L&D Work Items`: set `Status` = `In Progress` with the first saved language and add the `Storyboard (Confluence)` link; move it to `In Review` only when every selected language is saved.

---

## Next Step

Next: When every selected language is drafted, move the item to `In Review` for the native-speaker check. Once approved, set `Done`, publish, and set `Published` = Yes. Not sure where an item stands? Run `@whats-next` with its key.
