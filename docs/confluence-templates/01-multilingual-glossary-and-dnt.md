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
> Always use the **Canonical Master Term (`en`)** and **never** use entries listed under *Deprecated / Forbidden Synonyms*. During `@localize-pack`, enforce exact target-locale equivalents below.

| Canonical Term (`en`) | Plain-Language Definition (Learner-Facing) | Deprecated / Forbidden Synonyms | Term Type (`Concept` \| `UI-Label` \| `Role`) | `de-DE` | `fr-FR` | `es-ES` | Notes / Screenshot Impact |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `<Qualified Lead>` | A prospect verified by Inside Sales as meeting budget, authority, and timeline criteria. | *Warm prospect, vetted contact, MQL+* | `Concept` | `Qualifizierter Lead` | `Lead qualifié` | `Lead cualificado` | Keep English loanword "Lead" per Sales brand guide. |
| `<Stage Gate>` | Mandatory checklist fields required before moving an opportunity to the next pipeline stage. | *Phase blocker, checkpoint* | `UI-Label` | `Phasen-Gate` | `Jalon d'étape` | `Control de etapa` | Matches localized CRM UI v2026.4 exactly. |
| `<Deal Owner>` | The Account Executive accountable for forecasting and closing the opportunity. | *Sales rep, opportunity lead* | `Role` | `Deal-Verantwortliche:r` | `Responsable de l'opportunité` | `Propietario de la oportunidad` | Use gender-inclusive form in `de-DE` per HR style guide. |

---

## 3. Phonetics & Avatar Pronunciation Dictionary (Synthesia)

Record acronyms, product codenames, or executive names that AI voiceovers mispronounce so `@implement-synthesia` injects accurate phonetic spellings automatically:

| Written On-Screen Text | Spoken Script Spelling / Phonetic Override | Locale(s) Affected |
| :--- | :--- | :--- |
| `<QBR>` | `Q-B-R` (or spell out `Quarterly Business Review` on first mention) | All |
| `<SOX 404>` | `Socks four-oh-four` | `en-US`, `en-GB` |
| `<S/4HANA>` | `S-four HAH-nah` | All |
```
