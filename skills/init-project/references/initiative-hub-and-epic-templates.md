# Jira Parent Epic & Confluence Initiative Hub Templates (`init-project` Reference)

Use these exact Markdown structures when previewing and setting up a new training initiative via `init-project` (a person creates the Epic with the Summary; the agent adds everything else by update) so downstream skills (`@grill-discovery`, `@to-sme-questionnaire`, `@to-learning-spec`, `@to-jira-tickets`, `@implement-*`, `@qa-review`, `@localize-pack`) find every canonical pointer in a deterministic location.

---

## 1. Jira Parent Epic Template (`Project: LND`, `Issue Type: Epic`)

- **Summary:** `<Initiative Title>` *(clean, topic/outcome-focused title; the person creates the Epic with this Summary, Jira assigns key `LND-XXX`, and Confluence pages will prefix `[LND-XXX]`)*
- **Target Status (set by update):** `In Progress` *(Discovery & Spec — when starting `@grill-discovery` immediately)* **or** `To Do` *(Intake — when logging into backlog for future assignment)*
- **Labels (added by update):** `lang:lead-en` *(add `needs-sme-input` if raw SME docs are pending)*
- **Description (added by update):**

```markdown
## Canonical Initiative Pointers
- **Confluence Initiative Hub:** <Live URL to `[LND-XXX] <Initiative Title>` — populated immediately after page creation>
- **Confluence Learning Design Spec (LDS):** *Pending `@to-learning-spec` approval*
- **Domain Glossary & DNT Registry:** <URL from `00 — L&D Ecosystem Config Index`>
- **SharePoint Initiative Root:** `/Sites/LD-Production/Initiatives/LND-XXX/` *(or direct file upload/download in Langdock Chat)*

## Stakeholder Intake Summary
- **Business Sponsor / Requester:** <Name / Role or `TBD`>
- **Lead SME(s):** <Name(s) or `TBD`>
- **Instructional Designer:** <Name or `Unassigned`>
- **Target Audience (Initial Hypothesis):** <Audience segment(s) or `TBD`>
- **Target Launch / Deadline:** <Date / Quarter or `TBD`>
- **Raw Business Ask & Trigger:** <1–3 neutral sentences capturing what prompted the request without prematurely locking modality>
- **Language Scope:** Mandatory **English Lead (`en`)**; per-project target languages (`None — English Only` or subset of `de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT`) to be locked in the Confluence LDS.

## Discovery & Spec Exit Gate (Before `@to-jira-tickets` Fan-Out)
- [ ] Completed `@grill-discovery` frontier needs analysis in Agent 1
- [ ] Resolved factual/edge-case SME gaps (via `@to-sme-questionnaire` if needed)
- [ ] Published & signed off `[LND-XXX] Learning Design Specification (LDS)` in Confluence
- [ ] Updated Confluence Glossary & `DNT` Registry with new product/domain terms
- [ ] Ready for **Agent 2 (`@to-jira-tickets`)** to fan out `DEL-01..0N` Lead EN + gated Localization Stories (Lead EN as `Refined`, Localization as `Blocked`)
```

---

## 2. Confluence Initiative Hub Parent Page Template

- **Space:** `LND` *(or workspace key from `00 — L&D Ecosystem Config Index`)*
- **Parent Page:** `02 — Training Initiatives`
- **Exact Page Title:** `[LND-XXX] <Initiative Title>`

```markdown
# [LND-XXX] <Initiative Title>

> **Initiative Hub:** Root Confluence parent page for all specifications, SME briefs, modality storyboards, QA audits, and localization packs belonging to Jira Epic **[LND-XXX]**.

## 1. Initiative Metadata & Canonical Links

| Field | Value |
| :--- | :--- |
| **Jira Parent Epic** | [`LND-XXX`](<LIVE_JIRA_EPIC_URL>) |
| **Epic Status** | `To Do` (Intake) \| `In Progress` (Discovery & Spec) \| `In Review` (LDS approval) |
| **Business Sponsor** | `<Name / Role or TBD>` |
| **Lead SME(s)** | `<Name(s) or TBD>` |
| **Instructional Designer** | `<Name or TBD>` |
| **Lead Language** | **English (`en`)** *(Mandatory Lead — signed off (Story `Done` + `lead-locked`) prior to any localization)* |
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
- `/03-Lead-Exports/` — Signed-off English Lead (Story `Done` + `lead-locked`) exports, SCORM packages, Synthesia MP4s, Rise XLIFFs
- `/04-Localized-Packages/` — Post–Lead-Lock localized packages per selected project locale (`/de-DE/`, `/nl-NL/`, etc.)

---

## 4. Canonical Child Artifacts (Populated Across Spine)

Child pages published under this hub follow strict `[JIRA-KEY]` title prefixes:
- **SME Discovery & Gap Brief (`@to-sme-questionnaire`):** `[LND-XXX] SME Discovery & Gap Brief — <Initiative Title>` *(optional / as needed)*
- **Learning Design Specification (`@to-learning-spec`):** `[LND-XXX] Learning Design Specification (LDS) — <Initiative Title>` *(single source of truth governing build, QA & i18n)*
- **Modality Storyboards (`@implement-*` in Agent 3):** `[LND-YYY] <Deliverable Title> — <Rise 360 Storyboard | Interactive Job Aid Blueprint | Synthesia Script | WalkMe Blueprint | Workshop Blueprint>`
- **QA & Localization Packs (`@qa-review` / `@localize-pack` in Agent 4):** `[LND-YYY] <Deliverable Title> — QA Review Report` and `[LND-ZZZ] <Deliverable Title> — Localization Pack (<Locale>)`
```
