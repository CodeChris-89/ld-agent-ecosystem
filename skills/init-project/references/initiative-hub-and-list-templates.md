# Initiative Row & Confluence Initiative Hub Templates (`init-project` Reference)

Use these exact structures when previewing and creating a new training initiative via `init-project` so downstream skills (`@grill-discovery`, `@to-sme-questionnaire`, `@to-learning-spec`, `@to-work-items`, `@implement-*`, `@qa-review`, `@localize-pack`) find every canonical pointer in a deterministic location.

---

## 1. Initiative Row Template (SharePoint list `L&D Initiatives`)

| Column | Value |
| :--- | :--- |
| `Title` | `<Initiative Title>` *(clean, topic/outcome-focused title)* |
| `Key` | Next free `LND-XXX` (three digits). Confluence pages prefix `[LND-XXX]`; work items use `LND-XXX-NN`. |
| `Status` | `In Progress` *(Discovery & Spec — when starting `@grill-discovery` immediately)* **or** `To Do` *(Intake — logged for later pickup)* |
| `Owner` | Instructional Designer, or empty if unassigned |
| `Sponsor` | Business Sponsor / Requester, or empty if `TBD` |
| `Lead SME` | Lead SME, or empty if `TBD` |
| `Target launch` | Date, or empty if `TBD` |
| `Languages` | `en` *(target locales are added once locked in the LDS)* |
| `Needs SME input` | Yes if raw SME docs are pending |
| `Hub (Confluence)` | Live URL to `[LND-XXX] <Initiative Title>` — set right after page creation |
| `Spec (Confluence)` | Empty until `@to-learning-spec` publishes the LDS |
| `Folder (SharePoint)` | `/Sites/LD-Production/Initiatives/LND-XXX/` |
| `Notes` | Intake summary (below) |

**`Notes` intake summary:**

```markdown
Intake (<date>, <ID name>)
- Raw business ask & trigger: <1–3 neutral sentences capturing what prompted the request without locking modality>
- Target audience (initial hypothesis): <segment(s) or TBD>
- Language scope: English Lead (en) mandatory; target languages (None — English Only, or a subset of de-DE, nl-NL, sv-SE, pl-PL, cs-CZ, ro-RO, it-IT) to be locked in the LDS.
- Glossary & DNT: <URL from 00 — L&D Ecosystem Config Index>

Discovery & Spec exit gate (before @to-work-items):
- [ ] @grill-discovery needs analysis done in Agent 1
- [ ] SME gaps resolved (via @to-sme-questionnaire if needed)
- [ ] [LND-XXX] Learning Design Specification (LDS) published & signed off in Confluence
- [ ] Glossary & DNT Registry updated with new terms
- [ ] Ready for Agent 2 (@to-work-items) to create Lead EN items (Refined) + gated translation items (Blocked)
```

---

## 2. Confluence Initiative Hub Parent Page Template

- **Space:** `LND` *(or workspace key from `00 — L&D Ecosystem Config Index`)*
- **Parent Page:** `02 — Training Initiatives`
- **Exact Page Title:** `[LND-XXX] <Initiative Title>`

```markdown
# [LND-XXX] <Initiative Title>

> **Initiative Hub:** Root Confluence parent page for all specifications, SME briefs, modality storyboards, QA audits, and localization packs belonging to initiative **LND-XXX**.

## 1. Initiative Metadata & Canonical Links

| Field | Value |
| :--- | :--- |
| **Initiative (SharePoint list)** | [`LND-XXX`](<LIVE_LIST_ITEM_URL>) in `L&D Initiatives` |
| **Work Items** | `L&D Work Items`, view *By initiative*, filtered to `LND-XXX` (<LIST_VIEW_URL>) |
| **Initiative Status** | `To Do` (Intake) \| `In Progress` (Discovery & Spec) \| `In Review` (LDS approval) — live value in the list |
| **Business Sponsor** | `<Name / Role or TBD>` |
| **Lead SME(s)** | `<Name(s) or TBD>` |
| **Instructional Designer** | `<Name or TBD>` |
| **Lead Language** | **English (`en`)** *(Mandatory Lead — signed off (`Done` + `Lead locked`) before any translation)* |
| **Project Target Languages** | `TBD in @grill-discovery / LDS` *(Selectable from: `None — English Only`, `de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT`)* |
| **Target Launch Window** | `<Date / Quarter or TBD>` |
| **Domain Glossary & DNT** | `<Link to Global / Domain Glossary under 01 — Domain Glossaries & Decision Logs>` |

---

## 2. Raw Intake Context & Overlap Check

- **Trigger / Stakeholder Request:** <Concise summary of the business trigger, system/process change, or performance gap reported at intake>
- **Known Source Inputs:** <Links/filenames of initial SME slide decks, SOPs, or Teams transcripts, if provided>
- **Related / Existing Training Checked:** <`None found` or links to adjacent `[LND-YYY]` initiatives surfaced during overlap check>

---

## 3. SharePoint Folder Convention (For Binary & Office Assets)

If storing raw SME binaries and exported packages in SharePoint, create the following folder tree under `/Sites/LD-Production/Initiatives/LND-XXX/`:
- `/01-SME-Inputs/` — Raw SME slide decks, SOP PDFs, Teams interview transcripts (`.docx`/`.vtt`)
- `/02-Authoring-Packs/` — Stripped Rise Magic-Import `.docx`, zero-CDN `.html` Code Blocks & Job Aids, WalkMe `.csv`, M365 Copilot `.docx` outlines
- `/03-Lead-Exports/` — Signed-off English Lead (`Done` + `Lead locked`) exports, SCORM packages, Synthesia MP4s, Rise XLIFFs
- `/04-Localized-Packages/` — Post–Lead-Lock localized packages per selected project locale (`/de-DE/`, `/nl-NL/`, etc.)

---

## 4. Canonical Child Artifacts (Populated Across Spine)

Child pages published under this hub follow strict key prefixes (`[LND-XXX]` for initiative-level pages, `[LND-XXX-NN]` for work-item pages):
- **SME Discovery & Gap Brief (`@to-sme-questionnaire`):** `[LND-XXX] SME Discovery & Gap Brief — <Initiative Title>` *(optional / as needed)*
- **Learning Design Specification (`@to-learning-spec`):** `[LND-XXX] Learning Design Specification (LDS) — <Initiative Title>` *(single source of truth governing build, QA & i18n)*
- **Modality Storyboards (`@implement-*` in Agent 3):** `[LND-XXX-NN] <Deliverable Title> — <Rise 360 Storyboard | Interactive Job Aid Blueprint | Synthesia Script | WalkMe Blueprint | Workshop Blueprint>`
- **QA & Localization Packs (`@qa-review` / `@localize-pack` in Agent 4):** `[LND-XXX-NN] <Deliverable Title> — QA Review Report` and `[LND-XXX-NN] <Deliverable Title> — Localization Pack (<Locale>)` (the translation item's key)
```
