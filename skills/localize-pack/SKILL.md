---
name: Localize Lead-Locked Module Pack
slug: localize-pack
description: Use when translating or localizing a signed-off English Lead training module (Articulate Rise XLIFF/storyboard, Synthesia script/dubbing, WalkMe Multi-Language table, or Workshop deck/workbook) into a project's selected languages (German, Dutch, Swedish, Polish, Czech, Romanian, Italian).
---

# Localize Lead-Locked Module Pack (`localize-pack`)

Handles post–sign-off multi-language adaptation from **English (`en` — always our Lead Language)** into the specific subset of target languages selected for a project (**German `de-DE`, Dutch `nl-NL`, Swedish `sv-SE`, Polish `pl-PL`, Czech `cs-CZ`, Romanian `ro-RO`, Italian `it-IT`**) across **Articulate Rise 360**, **Synthesia**, **WalkMe**, and **M365 Workshops**.

---

## 1. Hard Pre-Flight Gate: Verify `Lead Locked` Status & Project Language Scope

1. Check the **Jira Localization Story** (`modality:localization`), its upstream **English Lead Deliverable Story** (`lang:lead-en`), the **Confluence Lead Storyboard**, the parent **LDS** (`Project Target Languages`), and the **Confluence Multilingual Glossary & DNT Registry**.
2. **Enforce Lead-Lock & Per-Project Scope Discipline:**
   - Verify **only** the languages explicitly selected for this project in the LDS/Jira Story are generated.
   - If the English Lead Storyboard/Jira ticket has **not** passed SME sign-off (`6. Lead Locked`), **stop and warn the user**: translating an unapproved English Lead guarantees multi-language rework. Proceed only if explicitly overridden for a pilot test.
3. Confirm for each selected project language (`de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT`):
   - **Target Software UI Posture:** Read Section 6 of the LDS and the Confluence Glossary to confirm whether the underlying software UI is localized in this market (use exact localized UI labels from Glossary) or English-only (keep bold English `"UI String"` as `DNT` + add `[localized meaning]` in brackets on first occurrence only, never inflecting the English string).
   - **Formality & Grammatical Gender Register:** Apply the exact register locked in Section 6 of the LDS / `references/localization-workflows-by-tool.md`, using gender-neutral second-person/infinitive/plural constructions in heavily gendered languages (`pl-PL`, `cs-CZ`, `de-DE`, `ro-RO`, `it-IT`).
4. **Anti-Truncation Rule (Execute One Language per Turn):**
   - When a Localization Story (`[LND-ZZZ]`) covers 2 or more selected languages (e.g., `de-DE, nl-NL, pl-PL`), **generate one target language completely per chat turn** (starting with the first requested locale, then prompting *"Reply `next: <locale>` to generate the next language pack"*). Never batch 3+ full localized storyboards into a single LLM response where tables risk token truncation!

---

## 2. Modality-Specific Localization Outputs

Follow the exact format for the deliverable's modality in `references/localization-workflows-by-tool.md`:

- **Articulate Rise 360:**
  1. **Translator / Articulate Localization Glossary & DNT Brief** (scoped to the project's selected target languages).
  2. **Localized Block Table or XLIFF String Audit** enforcing tab/button/card character ceilings so `de-DE`, `pl-PL`, `ro-RO`, and `it-IT` headers never clip, and verifying clean UTF-8 diacritics.
- **Synthesia Video:**
  1. **Scene-by-Scene Localized Voiceover & Timing Table:** `Scene #` | `Lead EN Duration (s)` | `Localized Spoken Script` | `Est. Spoken Seconds Check` | `Localized Phonetic Overrides` | `Localized On-Screen Text` | `Clean Localized Caption Text`.
  2. **Duration Overflow Auto-Tightening:** If a translated `de-DE`, `pl-PL`, `ro-RO`, or `it-IT` scene exceeds the English Lead scene duration by >18%, tighten phrasing concisely *before* pasting into Synthesia Studio so voiceover never rushes or clips animations!
- **WalkMe DAP:**
  1. **Downloadable WalkMe Multi-Language Table (`[JIRA-KEY]-[LOCALE]-WalkMe-MultiLang.csv` / `.xlsx` generated in Chat + Markdown):** `Text ID` | `Element Type` | `Lead en` | `Localized Copy` | `Char Count vs. Hard Limit` | `UI Literal Check (DNT vs. Localized Screen Match)`.
- **Workshop (ILT/VILT):**
  1. **Downloadable Localized Slide & Participant Workbook `.docx` Source Packs** (generated in Chat via File Creation for the ID to download and save to SharePoint `/04-Localized-Packages/<Locale>/`) + **M365 Copilot Localized Deck/Doc Prompts**, adapting workplace examples culturally while preserving exact `BO-*` behavioral rubrics.

---

## 3. Linguistic Self-Check & Two-Step Commit

Before presenting each language pack, run an internal check confirming **zero untranslated English leaks** (except intentional `DNT` terms), **zero mistranslated Glossary synonyms**, **accurate UTF-8 diacritics** (especially Polish `ą/ę/ł/ś/ż`, Czech `č/ě/ř/ů/ž`, and Romanian comma-below `ș/ț`), and **100% adherence to hard character/duration caps**. Preview in chat/Canvas and wait for confirmation before publishing to **Confluence** as **`[LND-ZZZ] <Title> — Localization Pack (<Locale>)`** under `02 — Training Initiatives / [LND-XXX] <Initiative Name>`, exporting downloadable files in chat, and updating Jira.
