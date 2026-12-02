# Confluence Template: Learning Design Specification (LDS)

Adapted from Matt Pocock’s `/to-spec` skill.

The **Learning Design Specification (LDS)** is the **single contract** connecting stakeholders, SMEs, work items (`@to-work-items`), modality implementation (`@implement-*`), quality assurance (`@qa-review`), and localization (`@localize-pack`).

> **Spec Discipline Rule:** Someone reading this page with **zero memory of prior chat sessions** must be able to build every deliverable, review whether a storyboard is right or wrong, and localize it accurately without guessing.

---

## Copy-Ready Confluence Page Template

```markdown
# [CST-XXX] Learning Design Specification (LDS) — `<Initiative / Program Title>`

| Metadata Field | Value |
| :--- | :--- |
| **Spec Status** | `Draft` \| `In Stakeholder/SME Review` \| `Approved (Locked for Work Item Breakdown)` |
| **Initiative Key** | `<CST-XXX>` (row in `L&D Initiatives`) |
| **Business Sponsor / Approver** | `<Name, Role>` |
| **Lead SME(s)** | `<Name(s)>` |
| **Instructional Designer** | `<Name>` |
| **Lead Language** | `English (en) — Mandatory Lead` |
| **Project Target Languages** | `<None (English Only) \| Select per project from: German (de-DE), Dutch (nl-NL), Swedish (sv-SE), Polish (pl-PL), Czech (cs-CZ), Romanian (ro-RO), Italian (it-IT)>` |
| **Target Launch Date** | `<YYYY-MM-DD>` |
| **Linked Glossary & ADRs** | `<Link to Domain Glossary>` \| `<LD-ADR IDs if any>` |
| **SharePoint Source Folder** | `</Sites/LD-Production/Initiatives/CST-XXX/>` |

---

## 1. Business Problem & Behavioral Outcome (Why Training Exists)

- **Current Operational Pain / Change Driver:** `<What measurable problem, tool rollout, or process change triggered this request?>`
- **Target Business KPI (Kirkpatrick L4):** `<e.g., Reduce rejected CPQ quotes from 28% to <10% within 60 days of rollout.>`
- **Non-Training Dependencies / Out of Scope:** `<What training CANNOT fix — e.g., system permissions, manager coaching, SOP updates, and topics explicitly excluded from this initiative.>`

---

## 2. Audience Persona & Learning Context

| Segment | Headcount & Regions | Prior Knowledge / Tech Comfort | Work Environment & Constraints |
| :--- | :--- | :--- | :--- |
| `<Primary: e.g., Account Executives>` | `<320 across UK, DACH, Benelux, Nordics, CEE & Italy>` | `<Experienced in legacy CRM; new to CPQ bundling>` | `<Time-poor; completes eLearning between client calls (15-min max blocks); desktop Chrome>` |
| `<Secondary: e.g., Sales Managers>` | `<45 across regions>` | `<Approves exceptions; rarely builds quotes>` | `<Needs coaching & approval lens, not step-by-step data entry>` |

---

## 3. Measurable Learning Objectives & Action Map

Every module component and assessment item must trace to at least one numbered Behavioral Objective (`BO-1`, `BO-2`, ...). **Never use non-observable verbs like "understand," "know," or "appreciate."**

| ID | Behavioral Objective (Bloom’s Active Verb + Condition + Criterion) | Common Real-World Mistake Addressed | Assessment / Verification Method |
| :--- | :--- | :--- | :--- |
| `BO-1` | Given a multi-year enterprise renewal scenario, **configure** tiered ramp pricing in CPQ without triggering margin-hold errors. | Reps manually override line-item discounts instead of using Ramp Schedules. | Branching scenario in Rise + WalkMe validation tip on Override field. |
| `BO-2` | When customer terms deviate from standard SLA clauses, **route** the quote to Legal & Deal Desk with required justification fields complete on first submission. | Submitting blank justification notes, causing 3-day approval bounce-backs. | Scenario decision check in Rise + WalkMe Smart Walk-Thru Goal tracking. |

---

## 4. Blended Modality Architecture

> Justify each selected deliverable against the Modality Decision Matrix. Do not duplicate step-by-step click paths across Rise, Synthesia, and WalkMe.

| Deliverable ID | Title | Modality (`Rise` \| `Synthesia` \| `WalkMe` \| `Workshop` \| `Job Aid`) | Learner Task | Learning Path | Target Segment | Est. Seat Time / Length | Traces to Objectives | Embed / Delivery Target |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `DEL-01` | Executive Why & Process Overview | `Synthesia` | Explain why the quote process changed | — (embedded in `DEL-02`) | All | 2m 30s (~340 words) | Context + `BO-1` framing | Embedded inside `DEL-02` Lesson 1 |
| `DEL-02` | Mastering CPQ Judgment & Exceptions | `Rise` | Price and route a non-standard quote | — (standalone, under 15 min) | Account Executives | 15 mins (4 lessons + 2 HTML Code Blocks) | `BO-1`, `BO-2` | LMS (SCORM 1.2 / xAPI) |
| `DEL-03` | First-Time Quote & Approval Guide | `WalkMe` | Submit a quote for approval in the CRM | — | Account Executives | 6-step Smart Walk-Thru + 3 SmartTips | `BO-1`, `BO-2` | Production CRM (Chrome extension) |
| `DEL-04` | Deal Coaching & Approval Clinic | `Workshop` (60m VILT) | Coach a rep through a deal exception | — | Sales Managers | 60 mins live Teams | `BO-1`, `BO-2` (Manager lens) | Live Microsoft Teams + SharePoint workbook |
| `DEL-05` | CPQ Exception & Legal Triage Router | `Job Aid` | Look up the right exception route | — | All | <60s interactive lookup / 1-page print | `BO-2` | SharePoint Hub + linked in `DEL-02` & `DEL-04` |

### 4a. Learning Path & Chunk Map

> Required when self-paced learning for one audience totals more than **15 minutes** [G1]. Split by learner task, not by topic: one e-learning per learner task, max 15 minutes each [G1] (hard ceiling 20 [G2]), each ending at a natural break (recap + "next up") so learners can stop and come back another day. In this example `DEL-02` fits in one 15-minute sitting, so no path is needed. If the sponsor later adds renewals and discount approvals, those become `DEL-06` and `DEL-07` in `PATH-01`, not extra lessons inside `DEL-02`.

| Path ID | Order | Deliverable ID | Learner Task (what they can *do* after this chunk) | Seat Time | Natural Break / Recap at End | Refresher Needed From Earlier Chunk? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `<PATH-01>` | `<1>` | `<DEL-XX>` | `<Learner task>` | `<≤15 min>` | `<Recap + "Next up: ...">` | `<No \| 1-screen refresher on ...>` |
| | | | **Total path time** | `<Sum>` | | |

---

## 5. Component-by-Component Content Outline

### `DEL-01`: `<Title>` (`Synthesia`)
- **Core Message & Hook:**
- **Scene Breakdown (Target Scene Count & Flow):**
- **Visual / Screen Capture Needs:**
- **Localization Notes:** `<e.g., No text baked into background slides; use localized on-screen callouts; 135 WPM English Lead cap [G6] so German/Polish/Romanian/Italian voiceovers fit timing.>`

### `DEL-02`: `<Title>` (`Articulate Rise 360`)
- **Pedagogical Lesson Blueprint:** `<e.g., Worked Example -> Faded Practice -> Independent Sim>`
- **Lesson 1:** `<Title, embedded Synthesia hook + HTML/SVG Process Mental Model>`
- **Lesson 2:** `<Title, Signature HTML Code Block #1: Spot-the-Risk Quote Redline Inspector>`
- **Lesson 3:** `<Title, Signature HTML Code Block #2: What-If Discount vs. Approval SLA Slider + bridge to WalkMe>`
- **Lesson 4 (Assessment / Knowledge Check):** `<Pass mark, retry policy, scenario question count mapped to BOs>`

### `DEL-03`: `<Title>` (`WalkMe`)
- **Target URL / Application Screen(s):**
- **Mechanism Mix:** `<Smart Walk-Thru | Launcher | SmartTips | ShoutOut>`
- **Trigger & Segmentation Rule:** `<Who sees it and when?>`
- **Completion Goal Metric:** `<Exact event proving behavioral completion>`

### `DEL-04`: `<Title>` (`Workshop — ILT/VILT`)
- **Format & Group Size:** `<e.g., Virtual Teams, max 20 participants, 2 breakout rooms>`
- **High-Level Arc:** `<Hook (5m) -> Case Walkthrough (15m) -> Breakout Practice (25m) -> Debrief & Action Commitment (15m)>`
- **M365 Deliverables Needed:** `<Slide deck (.pptx), Facilitator Guide (.docx), Participant Case Pack (.docx)>`

---

## 6. Localization, Accessibility & Compliance Contract

- **Accessibility Bar:** WCAG 2.1 AA — alt text on non-decorative visuals, closed captions/transcripts on all Synthesia media, keyboard-accessible Rise blocks (avoid drag-and-drop-only gates without accessible alternatives), color-contrast compliance.
- **Per-Project Localization Strategy (Strictly Post–`Lead Locked` English Sign-Off):**
  - **Selected Target Languages for This Project:** `<None (English Only) | List subset from: German, Dutch, Swedish, Polish, Czech, Romanian, Italian>`
  - **System UI Localization Status (`Localized UI` vs. `English-Only DNT`):** `<e.g., CRM UI is localized in DE/NL/PL/IT -> map exact UI labels from Glossary; or UI is English-only globally -> apply bold DNT + bracketed translation on first use.>`
  - **Formality & Grammatical Gender Register per Selected Language:** `<e.g., de-DE: formal Sie (gender-neutral role nouns); nl-NL: je/jij; pl-PL: 2nd-person imperative/infinitive on UI & Państwo in prose; cs-CZ: plural Vy; ro-RO: dumneavoastră (comma-below ș/ț); it-IT: direct tu/voi; sv-SE: du.>`
  - **Media & Code Localization Method:** `<e.g., Rise native blocks via XLIFF/Articulate Localization + custom HTML Code Blocks & Job Aids via top-of-file COPY JSON translation into localized .html files; Synthesia via script translation + localized avatar voice; WalkMe via Multi-Language export table; Workshop via M365 Copilot localized PPTX/DOCX.>`
- **Compliance / Legal Sign-Off Required?** `<No | Yes — Reviewer Name & Gate>`

---

## 7. Definition of Done & Approval Sign-Off

- [ ] Learning Objectives (`BO-*`) verified as observable behaviors, not passive topics
- [ ] Domain terms, UI localization posture (`DNT` vs. localized), and formality registers added to Confluence Glossary & Section 6
- [ ] Stakeholder Sponsor approved scope & modality architecture (`<Name / Date>`)
- [ ] Lead SME approved factual outline & assessment criteria (`<Name / Date>`)

---

## 8. Work Items & Traceability Index (Populated by Agent 2 `@to-work-items`)

| Deliverable ID | Modality / Type | Work Item Key & Title | Language Scope | Blocked By (Lead Lock: `Done` + `Lead locked`) | Canonical Confluence Storyboard / Pack Title |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DEL-01` | `Synthesia` | `<CST-001-01 [DEL-01][Synthesia] Executive Why & Process Overview (Lead EN)>` | `en` | `Initiative CST-001: LDS Approved` | `[CST-001-01] Executive Why & Process Overview — Synthesia Script` |
| `DEL-02` | `Rise 360` | `<CST-001-02 [DEL-02][Rise] Mastering CPQ Judgment & Exceptions (Lead EN)>` | `en` | `Initiative CST-001: LDS Approved` | `[CST-001-02] Mastering CPQ Judgment & Exceptions — Rise 360 Storyboard` |
| `DEL-02-LOC` | `Localization` | `<CST-001-05 [DEL-02][Localization] Mastering CPQ Judgment (de-DE, pl-PL)>` | `de-DE`, `pl-PL` | `Blocked by CST-001-02 (Done + Lead locked)` | `[CST-001-05] Mastering CPQ Judgment — Localization Pack (<Locale>)` |
```
