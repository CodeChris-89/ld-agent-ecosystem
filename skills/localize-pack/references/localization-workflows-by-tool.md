# Modality Localization Workflows & Guardrails (`localize-pack` Reference)

## 1. Locale Expansion & Spoken Pacing Reference

| Locale | Register Default (Override via Glossary) | Hard UI / Balloon Ceiling Rule | Synthesia Spoken Pacing Target |
| :--- | :--- | :--- | :--- |
| `de-DE` | Professional `Sie` (or `Du` if corporate norm); gender-inclusive per HR guide | Hyphenate/split long compound nouns in Rise Tabs & WalkMe Titles | ≤ 115–125 words/min (long compound words) |
| `fr-FR` | Professional `vous`; typographical non-breaking space before `: ; ? !` | Watch `"Cliquez sur..."` verbosity — use concise infinitive (`Sélectionner...`) on buttons/headers | ≤ 135–145 words/min |
| `es-ES` / `es-419` | `tú` (internal peers) or `usted` (formal); neutralize regionalisms across EMEA/LATAM | Keep inverted `¿` `¡` punctuation; condense subordinate clauses in WalkMe balloons | ≤ 140–150 words/min |
| `pt-BR` | `você` | Distinguish `pt-BR` enterprise UI labels from `pt-PT` | ≤ 135–145 words/min |
| `zh-CN` | Professional `您` / `你` per brand norm | Zero mid-concept line breaks on short slide chips; keep `DNT` Latin acronyms spaced cleanly | ~190–210 Chinese chars/min |
| `ja-JP` | Polite `Desu/Masu` (`です/ます`) | Verify exact Katakana software UI strings against live localized app | ~280–310 Mora (chars)/min |

---

## 2. Step-by-Step Tool Handoff Patterns

### A. Articulate Rise 360 (`Duplicate Course` + `XLIFF` or `Articulate Localization`)
1. Duplicate the `Master Locked` Rise course (`[LOCALE] Course Title`) or trigger native Articulate Localization.
2. Apply the **Glossary & DNT Brief** first.
3. After importing localized strings, run a 3-minute visual sweep checking: (a) `Tabs` horizontal wrapping, (b) `Flashcard` front/back scrollbars, (c) `Continue` button truncation, and (d) embedded `Synthesia` video swapped to localized embed URL.

### B. Synthesia Browser Studio (No-API Localization Flow)
1. Open the `Master Locked` video in Synthesia → **Duplicate** (or use Synthesia's **Translate Video** feature as a base scaffold, then **overwrite** each scene's script and on-screen text with the glossary-verified `localize-pack` table so `DNT` UI terms and domain glossaries aren't mangled by generic machine translation!).
2. Select the approved native AI Avatar voice for `[LOCALE]`, apply any **Localized Phonetic Overrides**, and download the clean `.srt`/`.vtt` caption file if required by LMS.

### C. WalkMe Multi-Language (`Admin Center` / `Text & Multi-Language`)
1. Export the WalkMe item CSV/XLIFF from WalkMe Multi-Language settings.
2. Populate target locale columns from the `localize-pack` table, verifying every balloon stays under **48 chars (Title)** and **150 chars (Body)** in the target language.
3. Preview in staging with browser/app locale switched to `[LOCALE]`.

### D. Workshop Kit (`M365 Copilot` in PowerPoint & Word)
1. Export `[JIRA-KEY]-[LOCALE]-Slide-Outline.docx` and `[JIRA-KEY]-[LOCALE]-Workbook.docx` from Langdock.
2. Open the corporate `.potx` template in PowerPoint and run M365 Copilot `Create presentation from file` in the target language, preserving speaker notes and layout whitespace.
