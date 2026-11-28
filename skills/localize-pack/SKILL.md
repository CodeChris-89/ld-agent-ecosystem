---
name: Localize Master-Locked Module Pack
slug: localize-pack
description: Use when translating or localizing a signed-off Master training module (Articulate Rise XLIFF/storyboard, Synthesia script/dubbing, WalkMe Multi-Language table, or Workshop deck/workbook) into target languages while enforcing Glossary and DNT rules.
---

# Localize Master-Locked Module Pack (`localize-pack`)

Handles post–sign-off multi-language adaptation across **Articulate Rise 360**, **Synthesia**, **WalkMe**, and **M365 Workshops** without breaking UI accuracy, scene timing, or balloon layouts.

---

## 1. Hard Pre-Flight Gate: Verify `Master Locked` Status

1. Check the **Jira Localization Story** (`modality:localization`), its upstream **Master Deliverable Story** (`lang:master-en`), the **Confluence Master Storyboard**, and the **Confluence Multilingual Glossary & DNT Registry**.
2. **Enforce Master-Lock Discipline:**
   - If the Master Storyboard/Jira ticket has **not** passed SME sign-off (`Master Locked`), **stop and warn the user**: localizing an unapproved Master guarantees multi-language rework. Proceed only if the user explicitly overrides for an emergency pilot preview.
3. Confirm for each target locale (e.g., `de-DE`, `fr-FR`, `es-ES`, `pt-BR`, `zh-CN`, `ja-JP`):
   - **Target Software UI Posture:** Is the underlying software UI localized in this locale (use exact localized UI labels from Glossary) or English-only (keep bold English `"UI String"` as `DNT` + add `[localized meaning]` in brackets on first occurrence only)?
   - **Formality Register:** Corporate `du` vs. `Sie` (`de-DE`), `tu` vs. `vous` (`fr-FR`), `tú` vs. `usted` (`es-ES`/`es-419`), `Desu/Masu` (`ja-JP`). Default to modern professional peer register (`Sie` / `vous` unless Glossary specifies informal tech-company register).

---

## 2. Modality-Specific Localization Outputs

Follow the exact format for the deliverable's modality in `references/localization-workflows-by-tool.md`:

- **Articulate Rise 360:**
  1. **Translator / Articulate Localization Glossary & DNT Brief** (for native Rise Localization or XLIFF agency/LLM pass).
  2. **Localized Block Table or XLIFF String Audit** enforcing tab/button/card character ceilings so `de-DE`/`fr-FR` headers never clip.
- **Synthesia Video:**
  1. **Scene-by-Scene Localized Voiceover & Timing Table:** `Scene #` | `Master Duration (s)` | `Localized Spoken Script` | `Est. Spoken Seconds Check` | `Localized Phonetic Overrides` | `Localized On-Screen Text` | `Clean Localized Caption Text`.
  2. **Duration Overflow Auto-Tightening:** If a translated `de-DE` or `es-ES` scene exceeds the Master scene duration by >18%, tighten phrasing concisely *before* pasting into Synthesia Studio so voiceover never rushes or clips animations!
- **WalkMe DAP:**
  1. **Ready-to-Import WalkMe Multi-Language Table (`.csv`/`.xlsx` + Markdown):** `Text ID` | `Element Type` | `Master en-US` | `Localized Copy` | `Char Count vs. Hard Limit` | `UI Literal Check (DNT vs. Localized Screen Match)`.
- **Workshop (ILT/VILT):**
  1. **Localized Slide & Participant Workbook `.docx` Source Packs** + **M365 Copilot Localized Deck/Doc Prompts**, adapting workplace examples/names/currencies culturally while preserving exact `BO-*` behavioral rubrics.

---

## 3. Linguistic Self-Check & Two-Step Commit

Before presenting the final pack, run an internal check confirming **zero untranslated English leaks** (except intentional `DNT` terms), **zero mistranslated Glossary synonyms**, and **100% adherence to hard character/duration caps**. Preview in chat/Canvas and wait for confirmation before saving to Confluence/SharePoint or updating Jira.
