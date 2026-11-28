# Modality Localization Workflows & Guardrails (`localize-pack` Reference)

## 1. Supported Per-Project Target Languages — Register, UI & Spoken Pacing Matrix

**English (`en`)** is always the Lead Language. Apply the rules below for whichever target languages are selected on the current project:

| Locale | Language | Register Default (Override via Glossary) | UI / Microcopy & Diacritic Rule | Synthesia Spoken Pacing Target |
| :--- | :--- | :--- | :--- | :--- |
| `de-DE` | **German** | Professional `Sie` (or `Du` per brand norm); gender-inclusive role nouns | Split/hyphenate long compound nouns in Rise Tabs & WalkMe Titles (+25–35% expansion) | ≤ 115–125 words/min |
| `nl-NL` | **Dutch** | Modern corporate `je/jij` (or formal `u` for compliance/executive topics) | Watch compound words on buttons/tabs; keep imperative verbs direct (+15–25% expansion) | ≤ 130–140 words/min |
| `sv-SE` | **Swedish** | Direct professional `du` | Concise active imperatives fit balloons cleanly (+5–15% expansion); verify `å/ä/ö` glyphs | ≤ 130–140 words/min |
| `pl-PL` | **Polish** | Direct 2nd-person/infinitive on UI & balloons, or polite `Państwo` in formal prose; avoid gendered singular past tense (*"kliknąłeś/kliknęłaś"*) | Never inflect `DNT` English UI strings—use classifier noun first (e.g., *przycisk **"Submit"***); verify `ą, ć, ę, ł, ń, ó, ś, ź, ż` | ≤ 115–125 words/min |
| `cs-CZ` | **Czech** | Polite plural `Vy` (`vykání`) — also avoids gendered past-participle splits! | Keep `DNT` English UI labels uninflected inside quotes; verify `č, ď, ě, ň, ř, š, ť, ů, ž` | ≤ 120–130 words/min |
| `ro-RO` | **Romanian** | Polite professional `dumneavoastră` (2nd-person plural verb forms) | **Critical encoding check:** Enforce Unicode comma-below `ș` (`U+0219`) and `ț` (`U+021B`), never legacy cedilla `ş`/`ţ`, plus `ă, â, î` | ≤ 125–135 words/min |
| `it-IT` | **Italian** | Direct `tu` / plural `voi` in peer L&D modules (or formal `Lei` if policy requires) | Condense prepositional phrases (`"Fai clic su..."` → `"Seleziona..."`) in WalkMe balloons (+20–30% expansion) | ≤ 130–140 words/min |

---

## 2. Step-by-Step Tool Handoff Patterns (Post–`Lead Locked` Gate)

### A. Articulate Rise 360 (`Duplicate Course` + `XLIFF` or `Articulate Localization`)
1. Duplicate the `Lead Locked` English Rise course (`[LOCALE] Course Title`) or trigger native Articulate Localization for each selected project language.
2. Apply the **Glossary & DNT Brief** first.
3. After importing localized strings, run a 3-minute visual sweep checking: (a) `Tabs` horizontal wrapping, (b) `Flashcard` front/back scrollbars, (c) `Continue` button truncation, (d) diacritic rendering (`pl-PL`, `cs-CZ`, `ro-RO` comma-below `ș/ț`), and (e) embedded `Synthesia` video swapped to the matching localized embed URL.

### B. Synthesia Browser Studio (No-API Localization Flow)
1. Open the `Lead Locked` English video in Synthesia → **Duplicate** for each selected target language (or run Synthesia's **Translate Video** as a layout scaffold, then **overwrite** each scene's script and on-screen text with the glossary-verified `localize-pack` table so `DNT` UI terms and domain glossaries aren't mangled by raw machine translation!).
2. Select the approved native AI Avatar voice for `[LOCALE]`, apply any **Localized Phonetic Overrides**, and download the clean `.srt`/`.vtt` caption file if required by LMS.

### C. WalkMe Multi-Language (`Admin Center` / `Text & Multi-Language`)
1. Export the WalkMe item CSV/XLIFF from WalkMe Multi-Language settings.
2. Populate only the project-selected locale columns from the `localize-pack` table, verifying every balloon stays under **48 chars (Title)** and **150 chars (Body)** in the target language.
3. Preview in staging with browser/app locale switched to `[LOCALE]`.

### D. Workshop Kit (`M365 Copilot` in PowerPoint & Word)
1. Export `[JIRA-KEY]-[LOCALE]-Slide-Outline.docx` and `[JIRA-KEY]-[LOCALE]-Workbook.docx` from Langdock for each selected project language.
2. Open the corporate `.potx` template in PowerPoint and run M365 Copilot `Create presentation from file` in the target language, preserving speaker notes, diacritics, and layout whitespace.
