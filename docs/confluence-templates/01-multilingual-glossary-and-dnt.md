# Confluence Template: Multilingual Domain Glossary & Do-Not-Translate (DNT) Registry

Adapted from Matt Pocock’s `GLOSSARY.md` (`ubiquitous-language`), upgraded for **multimodal corporate L&D and multi-language localization**.

Why this page is critical:
- Prevents SMEs, Rise courses, Synthesia scripts, and WalkMe balloons from calling the same workflow three different names (*"Deal Stage"* vs. *"Opportunity Phase"* vs. *"Pipeline Step"*).
- Explicitly flags **UI literals** as **Do-Not-Translate (`DNT`)** when the target software UI remains in English, or maps the **exact localized UI label** when the software UI itself is localized—eliminating broken WalkMe instructions and confusing Rise screenshots.

---

## Copy-Ready Confluence Page Template

```markdown
# [Domain / Initiative Name] — Multilingual Glossary & DNT Registry

- **Scope:** `<Global Corporate | Product/System Name | Initiative Key [LND-XXX]>`
- **System UI Localization Status:** `<UI is English-only globally | UI is localized per user locale | Mixed (specify)>`
- **Owner / SME Approver:** `<Name>`
- **Last Verified:** `<YYYY-MM-DD>`

---

## 1. Do-Not-Translate (DNT) & Brand Literals

Terms in this table must remain **verbatim** across all target languages (or follow the exact rule noted).

| Term / Acronym | Category | Phonetic Cue (for Synthesia EN / Target) | Rule & Context |
| :--- | :--- | :--- | :--- |
| `<e.g., Opportunity Hub>` | Product Module Name | `op-er-TOO-ni-tee hub` | Keep English product name across all locales; on first mention in Rise/Workshop, add localized descriptor in parentheses. |
| `<e.g., WalkMe>` | Vendor Tool | `WAWK-mee` | Internal L&D term only — never expose "WalkMe" to learners; say "in-app guide" or "on-screen walkthrough." |
| `<e.g., Submit for Approval>` | Unlocalized UI Button | — | **DNT if target app UI is English-only.** Format in bold quotes (`"Submit for Approval"`) followed by bracketed meaning on first use, e.g., `"Submit for Approval" [Zur Genehmigung einreichen]`. |

---

## 2. Canonical Domain & UI Terminology Matrix

> **Rule for Agents (`@grill-discovery`, `@to-learning-spec`, `@implement-*`, `@qa-review`, `@localize-pack`):**
> Always use the **Canonical Lead Term (`en`)** and **never** use entries listed under *Deprecated / Forbidden Synonyms*. In the **Global Glossary**, maintain all 7 supported target languages; in an **Initiative Glossary**, populate only the target languages selected for that project.

| Canonical Lead Term (`en`) | Plain-Language Definition | Deprecated Synonyms | Type (`Concept` \| `UI-Label` \| `Role`) | `de-DE` (German) | `nl-NL` (Dutch) | `sv-SE` (Swedish) | `pl-PL` (Polish) | `cs-CZ` (Czech) | `ro-RO` (Romanian) | `it-IT` (Italian) | Notes / UI Rule |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `<Qualified Lead>` | Prospect verified on budget, authority, and timeline. | *Warm prospect, MQL+* | `Concept` | `Qualifizierter Lead` | `Gekwalificeerde lead` | `Kvalificerad lead` | `Zakwalifikowany lead` | `Kvalifikovaný lead` | `Lead calificat` | `Lead qualificato` | Keep loanword "lead" per Sales style guide. |
| `<Stage Gate>` | Mandatory checklist required before advancing pipeline stage. | *Phase blocker, checkpoint* | `UI-Label` | `Phasen-Gate` | `Fasepoort` | `Fasgrind` | `Bramka etapu` | `Brána fáze` | `Poartă de etapă` | `Varco di fase` | Matches localized CRM UI; use `DNT` if app UI is EN-only. |
| `<Deal Owner>` | Account Executive accountable for forecasting and closing. | *Sales rep, opp lead* | `Role` | `Deal-Verantwortliche:r` | `Deal-eigenaar` | `Affärsansvarig` | `Właściciel szansy` | `Vlastník příležitosti` | `Responsabil oportunitate` | `Titolare trattativa` | Use gender-neutral phrasing in `de-DE`/`pl-PL`/`cs-CZ`. |

---

## 3. Phonetics & Avatar Pronunciation Dictionary (Synthesia)

Record acronyms, product codenames, or executive names that AI voiceovers mispronounce so `@implement-synthesia` and `@localize-pack` inject accurate phonetic spellings automatically:

| Written On-Screen Text | Spoken Script Spelling / Phonetic Override | Language(s) Affected |
| :--- | :--- | :--- |
| `<QBR>` | `Q-B-R` (or spell out `Quarterly Business Review` on first mention) | Lead `en` + selected target locales |
| `<SOX 404>` | `Socks four-oh-four` | Lead `en` |
| `<S/4HANA>` | `S-four HAH-nah` | All (`en`, `de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT`) |
```
