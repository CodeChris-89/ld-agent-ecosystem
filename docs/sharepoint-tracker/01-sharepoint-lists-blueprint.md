# SharePoint Lists Blueprint: Initiatives & Work Items (`CST`)

The kit tracks work in **two SharePoint lists** instead of Jira. In Matt Pocock's `/to-tickets` workflow, tickets are **self-contained, agent-ready work items** with explicit blocking dependencies, so an implementer (or a fresh Langdock Agent session) can pick up one item, follow its Confluence links, and build without reconstructing past chats. A SharePoint list row does the same job.

Why lists and not Jira: see [`00-why-sharepoint-lists.md`](00-why-sharepoint-lists.md). Langdock's SharePoint integration can create, read and update list items (tested 2026-12-01).

---

## 1. Setup (about 30 minutes)

Create both lists on the L&D SharePoint site (`/Sites/LD-Production`), next to the `Initiatives` document library.

| List | Replaces | One row per |
| :--- | :--- | :--- |
| **`L&D Initiatives`** | Jira Epic | Training initiative (1:1 with a Confluence Initiative Hub and LDS) |
| **`L&D Work Items`** | Jira Story, Sub-task, issue link | Deliverable or learner-task slice (Lead EN), or translation item |

### List 1: `L&D Initiatives`

| Column | Type | Notes |
| :--- | :--- | :--- |
| `Title` | Single line of text | Training name, e.g. `Opportunity & CPQ Rollout Enablement` |
| `Key` | Single line of text (unique) | `CST-001`, `CST-002`, … Set by `@init-project` in Agent 1 (next free number). Prefixes every Confluence page title of the initiative. |
| `Status` | Choice | `To Do`, `In Progress`, `In Review`, `Done` |
| `Owner` | Person | Lead Instructional Designer |
| `Sponsor` | Person | Business sponsor |
| `Lead SME` | Person | |
| `Target launch` | Date | |
| `Languages` | Choice (multiple) | `en` (always) plus any of `de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT`. Only `en` = English only. |
| `Needs SME input` | Yes/No | Raw SME material or answers still pending |
| `Hub (Confluence)` | Hyperlink | Initiative Hub page |
| `Spec (Confluence)` | Hyperlink | Learning Design Spec (LDS) page |
| `Folder (SharePoint)` | Hyperlink | `/Sites/LD-Production/Initiatives/CST-XXX/` |
| `Notes` | Multiple lines of text (append changes) | Intake summary, handoff notes |

### List 2: `L&D Work Items`

| Column | Type | Notes |
| :--- | :--- | :--- |
| `Title` | Single line of text | `[DEL-02][Rise] Raise a Purchase Request (Lead EN)` or `[DEL-02][Localization] … (de-DE, pl-PL)` |
| `Key` | Single line of text (unique) | `CST-XXX-NN`, numbered per initiative: `CST-001-01`, `CST-001-02`, … |
| `Initiative` | Lookup → `L&D Initiatives` (show `Key`) | Replaces the parent Epic |
| `Deliverable ID` | Single line of text | `DEL-02`, or `DEL-02.1` for a slice, or `PATH-01` for a path translation item |
| `Type` | Choice | `Lead EN`, `Translation` |
| `Modality` | Choice | `Rise`, `Synthesia`, `WalkMe`, `Workshop`, `Job aid`, `Localization` |
| `Languages` | Choice (multiple) | `en` on Lead EN items; the selected target locales on translation items |
| `Status` | Choice | `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done` |
| `QA passed` | Yes/No | Set when `@qa-review` returns zero Blockers |
| `Lead locked` | Yes/No | English sign-off gate (see section 2) |
| `Published` | Yes/No | Asset is live (LMS, Synthesia embed, production WalkMe, facilitator kit) |
| `Needs SME input` | Yes/No | Waiting on SME answers |
| `Blocked by` | Lookup → `L&D Work Items` (allow multiple, show `Key`) | Replaces Jira `is blocked by` links |
| `Path` | Single line of text | `path-01` if the item is a chunk of a Learning Path |
| `Path order` | Number | Position in the path |
| `Learner task` | Single line of text | The one job task the learner can do afterwards |
| `Seat time (min)` | Number | Max 15 for [G1] self-paced e-learning (hard cap 20 [G2]) |
| `Assigned to` | Person | |
| `Due` | Date | |
| `Storyboard (Confluence)` | Hyperlink | `[CST-XXX-NN] <Title> — <Modality Suffix>` page |
| `Asset link` | Hyperlink | Review 360, Synthesia, WalkMe editor, SharePoint file |
| `Brief` | Multiple lines of text (plain text) | Self-contained brief (template in section 5) |
| `Handoff notes` | Multiple lines of text (append changes to existing text) | Session handoffs and blocker notes; SharePoint keeps the history |

### Views

- **Board** (board view grouped by `Status`), filtered to open items. This is the team's daily board.
- **My items**: `Assigned to` = [Me], `Status` ≠ `Done`.
- **Blocked**: `Status` = `Blocked`, showing `Blocked by` and `Needs SME input`.
- **By initiative**: grouped by `Initiative`, sorted by `Path` and `Path order`.
- **Translations waiting**: `Type` = `Translation` and `Status` = `Blocked`.

### Permissions

The Langdock SharePoint connection uses each ID's own sign-in, so every ID needs **Edit** permission on both lists. Sponsors and SMEs can get **Read**.

---

## 2. Statuses & Gates

Initiatives and work items have different status sets. Gates live in a mix of the `Status` column and Yes/No columns:

- **Initiative statuses:** `To Do`, `In Progress`, `In Review`, `Done`
- **Work item statuses:** `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done`

> **Lead Lock gate:** there is no "Lead Locked" status. An English Lead item is **Lead Locked** when `Status` = `Done` **and** `Lead locked` = Yes. That is the signal that unblocks its translation item. On a work item, `Done` means "signed off"; the initiative's `Done` means "everything is live".

### Initiative (`CST-XXX`, one per training)

```text
[To Do] ──► [In Progress] ──► [In Review] ──► [In Progress] ──► [Done]
 intake      discovery+spec    spec approval     build+translate    all published
```

| Initiative Status | Phase | Entry Criteria | Exit Criteria |
| :--- | :--- | :--- | :--- |
| **To Do** | Intake | Request initialized via `@init-project` in **Agent 1** (checking Confluence and the lists for overlapping trainings, creating the `L&D Initiatives` row `CST-XXX`, and scaffolding the Confluence `[CST-XXX] <Initiative Title>` hub page). | Assigned to an ID to run `@grill-discovery` (or moved straight to `In Progress` when discovery starts in the same chat). |
| **In Progress** | Discovery & Spec | `@grill-discovery` / `@to-sme-questionnaire` / `@to-learning-spec` active. | Confluence **LDS** drafted and sent to Sponsor + Lead SME. |
| **In Review** | Spec Approval | LDS (Spec Status `In Review`) with Sponsor + Lead SME. | LDS approved (target languages, UI posture and formality locked); `@to-work-items` run in Agent 2 to create the work items as `Refined`. |
| **In Progress** | Build & Translate | Work items are being built, reviewed and translated. | Every work item of the initiative is `Done` and `Published` = Yes. |
| **Done** | Published | Everything is live; `@retro-improve-ecosystem` logged if useful. | Initiative complete. |

### English Lead item (`Type` = `Lead EN`, one per deliverable or learner-task slice)

```text
[Refined] ──► [In Progress] ──► [In Review] ──► [Done + Lead locked]
                    ▲   │
                    └─ [Blocked] (waiting on SME answers, staging UI, or another item)
```

| Status | Meaning | Entry Criteria | Exit Criteria (Definition of Ready / Done) |
| :--- | :--- | :--- | :--- |
| **Refined** | Ready for Build | Created by `@to-work-items` from the approved LDS; links to LDS + Glossary; every `Blocked by` item is `Done`. | Picked up in **Agent 3 (Multimodal Content Studio)** (one fresh chat per item). |
| **In Progress** | Authoring + AI QA | Storyboard + Tool Execution Pack drafted in Confluence (and saved to SharePoint `/02-Authoring-Packs/`); fresh-context `@qa-review` run in **Agent 4**. Blockers are fixed in Agent 3/Canvas before building in Rise/Synthesia/WalkMe/M365 or sending to SMEs. | `@qa-review` passed (`Verdict: Ready for SME Review`, zero Blockers, `QA passed` = Yes) and the built asset is ready for SME inspection. |
| **In Review** | SME / Sponsor Review | `QA passed` = Yes; SME reviewing in Confluence / Review 360 / staging. | No open factual or pedagogical blockers; SME sign-off noted in `Handoff notes`. |
| **Blocked** | Waiting | Open SME question (`Needs SME input` = Yes), staging UI not frozen, or a `Blocked by` item not yet `Done`. Note what it waits on in `Handoff notes`. | Blocker cleared; move back to the status it came from. |
| **Done** + `Lead locked` | Lead Locked (Hard Gate) | English asset signed off and exported to `/03-Lead-Exports/`. Set `Lead locked` = Yes. | Unblocks the translation items. If English only, publish straight away and set `Published` = Yes. |

### Translation item (`Type` = `Translation`, only for languages selected in the LDS)

```text
[Blocked] ──► [To Do] ──► [In Progress] ──► [In Review] ──► [Done]
 waits for     English      translating      native check     all locales
 Lead Lock     is Done +    (incl. vendor)                    approved
               Lead locked
```

| Status | Meaning | Exit Criteria |
| :--- | :--- | :--- |
| **Blocked** | Created by `@to-work-items`; waits for every `Blocked by` English item to be Lead Locked. | All `Blocked by` items are `Done` + `Lead locked`. The optional flow in section 6 moves it to `To Do`; without the flow, Agent 2 (or the ID) does it. |
| **To Do** | Ready to translate. | `@localize-pack` started in **Agent 4**. |
| **In Progress** | `@localize-pack` run (one language per turn); XLIFF / dubbing / WalkMe multi-language build in progress (also while a vendor translates). | Draft translations complete for every selected locale. |
| **In Review** | Native-speaker check against the Confluence Glossary & DNT rules. | All selected locales verified. |
| **Done** | Localized assets approved; set `Published` = Yes once live. | — |

---

## 3. Column Conventions (replacing Jira labels)

| Old Jira label | List column |
| :--- | :--- |
| `modality:*` | `Modality` |
| `lang:lead-en`, `lang:<locale>` | `Languages` (`en` on Lead EN items; locales on translation items) |
| `i18n:none` | Initiative `Languages` = `en` only, and no translation items |
| `path:<path-id>` | `Path` + `Path order` |
| `needs-sme-input` | `Needs SME input` = Yes |
| `qa-passed` | `QA passed` = Yes |
| `lead-locked` | `Lead locked` = Yes |
| `published` | `Published` = Yes |
| Sub-tasks | Checklist in the `Brief` (section 5) |
| Comments | `Handoff notes` (append) |
| `blocks` / `is blocked by` | `Blocked by` lookup (set on the downstream item only) |

---

## 4. Standard Dependency Graph (`Blocked by`)

`@to-work-items` sets `Blocked by` so downstream work never starts against shifting inputs:

1. **LDS Approval Gate:** The initiative moves `To Do` → `In Progress` → `In Review`. Lead EN work items (`DEL-01`..`DEL-0N`) are only created, as `Refined`, once the Confluence LDS is approved.
2. **Embedded Media Rule:** If a **Synthesia video (`DEL-01`)** is embedded inside a **Rise course (`DEL-02`)**, storyboard drafting for both runs **in parallel**; the `DEL-02` brief notes that its final SCORM publish waits for the `DEL-01` final export. Set `Blocked by` = `DEL-01` on `DEL-02` only if the team wants the board to show it.
3. **Staging UI Rule (WalkMe):** Staging stability / UI freeze must come before WalkMe element capture; note it in the brief. `@implement-walkme` microcopy blueprinting can start as soon as the screens are known.
4. **Lead-Lock Translation Rule (per project):** Create translation items only for the languages selected in the LDS (from German, Dutch, Swedish, Polish, Czech, Romanian, Italian). Every translation item has `Blocked by` = its English Lead item(s) and starts as `Blocked` until they are `Done` + `Lead locked`.

---

## 5. Agent-Ready Brief Template (`Brief` column)

Every work item created by `@to-work-items` gets this brief, so **Agent 3** or **Agent 4** can work from the item key alone. Keep it short; the details live on the linked Confluence pages.

```markdown
## Context & Canonical Pointers
- Initiative: CST-XXX <Initiative Title>
- Confluence LDS: <URL>
- Deliverable ID in LDS: <DEL-02>
- Glossary & DNT: <URL>
- SharePoint folder: /Sites/LD-Production/Initiatives/CST-XXX/

## Scope
- Modality: <Rise 360 | Interactive Job Aid | Synthesia | WalkMe | Workshop | Localization Pack>
- Languages: <en | selected target locales>
- Audience: <Segment from LDS>
- Objectives: <BO-1, BO-2>
- Learner task: <the one job task the learner can do afterwards>
- Learning Path & order: <path-01, chunk 2 of 6 | none>
- Seat time: <e.g., 12 min (max 15 for self-paced e-learning)>

## Deliverable Contract
1. Confluence page: [CST-XXX-NN] <Title> — <Rise 360 Storyboard | Interactive Job Aid Blueprint | Synthesia Script | WalkMe Blueprint | Workshop Blueprint | Localization Pack (<Locale>)>
2. Tool Execution Pack: <e.g., CST-XXX-NN-Rise-Magic-Import.docx + CST-XXX-NN-B*.html Code Blocks & Insertion Manifest, saved to /02-Authoring-Packs/>
3. Built asset: <Rise course + Review 360 link | SharePoint HTML Job Aid | …> → put the link in `Asset link`

## Dependencies
- Blocked by: <keys or none>   (also set in the `Blocked by` column)
- Blocks: <downstream keys, e.g., translation item CST-XXX-07>

## Steps
- [ ] Prototype signature interactions (Canvas) & draft Storyboard + Execution Pack (Agent 3)
- [ ] Fresh-context @qa-review & remediation (Agent 4) → `QA passed` = Yes
- [ ] Build asset in <authoring tool> & SME sign-off → `Done` + `Lead locked` = Yes

## Acceptance Criteria
- [ ] Every mapped BO-* objective is practiced (no passive info dumps)
- [ ] Seat time within 15 minutes [G1], one learner task, ends at a natural break (recap + "next up") with its own completion
- [ ] Terms and UI strings match the Glossary & DNT Registry; custom .html Code Blocks / Job Aids keep 100% of strings in a top-of-file COPY JSON object
- [ ] Localization headroom: +30% [G9] characters on UI/buttons/balloons; ≤135 WPM [G6] voiceover
- [ ] Fresh-context @qa-review passed with zero Blockers before SME review
- [ ] SME sign-off recorded before any translation starts
```

---

## 6. Optional Flow: Unblock Translations Automatically

Only **Standard** Power Automate connectors are needed (SharePoint, Microsoft Teams), so no Premium licence.

Flow `CST — Unblock translations when English is locked`:

1. **Trigger:** *When an item or a file is modified* on `L&D Work Items`.
2. **Condition:** `Type` = `Lead EN`, `Status` = `Done`, `Lead locked` = Yes.
3. **Get items** on `L&D Work Items` with filter `Type eq 'Translation' and Status eq 'Blocked'`.
4. **Apply to each** item whose `Blocked by` contains the trigger item: if every item in its `Blocked by` is `Done` + `Lead locked`, **Update item** `Status` = `To Do`, then **Post message in a chat or channel** to `Assigned to`.

Without the flow, `@ld-status-and-handoff` lists translation items that are still `Blocked` although their English items are Lead Locked, and offers to move them.
