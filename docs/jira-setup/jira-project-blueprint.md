# Jira Project & Dependency Blueprint (`LND`)

In Matt Pocock’s `/to-tickets` workflow, tickets are **self-contained, agent-ready work items** with explicit blocking dependencies—so an implementer (or a fresh Langdock Agent session) can pick up a single ticket, follow its Confluence Spec link, and build without reconstructing past chats.

---

## 1. Recommended Jira Project Configuration

- **Project Type:** Jira Software (Company-Managed or Team-Managed Kanban / Scrum)
- **Recommended Project Key:** `LND`
- **Issue Type Hierarchy:**

| Issue Type | L&D Scope | Example Summary |
| :--- | :--- | :--- |
| **Epic** | One Training Initiative / Blended Module Program (created by a person at intake and filled in via `@init-project` in Agent 1, 1:1 with a Confluence Initiative Hub & LDS; moves `To Do` (Intake) → `In Progress` (Discovery & Spec) → `In Review` (LDS approval)) | `Opportunity & CPQ Rollout Enablement` |
| **Story** | One distinct, reviewable deliverable created once the LDS is approved (Rise Module, Synthesia Video, WalkMe Flow, Workshop Kit, or Localization Pack) | `[DEL-02][Rise] Mastering CPQ Judgment & Exceptions (Lead EN)` |
| **Sub-task** | Atomic human or production step inside a Story (SME Sign-Off, Screen Capture, LMS SCORM Upload, WalkMe Staging QA) | `SME Review & Sign-Off in Review 360` |

---

## 2. Jira Statuses & Gates

> **Who creates issues:** the Langdock Jira integration can only **read, update, and comment**. People create issues (the Epic by hand at intake; Stories in one step from the CSV import file Agent 2 generates, see `skills/to-jira-tickets/references/jira-csv-import-guide.md`). Agents then set statuses, labels, links, and descriptions by update.

The `LND` workflow uses only the statuses your Jira allows. Epics and Stories have different status sets, so the gates live in a mix of **statuses** and **labels**:

- **Epic statuses:** `To Do`, `In Progress`, `In Review`, `Done`
- **Story statuses:** `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done`
- **Sub-tasks** follow the Story statuses (usually just `To Do` → `In Progress` → `Done`).

> **Lead Lock gate:** there is no "Lead Locked" status. An English Lead Story is **Lead Locked** when it is `Done` **and** carries the label `lead-locked`. That is the signal that unblocks its Localization Story. On a Story, `Done` means "signed off"; the Epic's `Done` means "everything is live".

### Parent Epic (`[LND-XXX]`, one per training initiative)

```text
[To Do] ──► [In Progress] ──► [In Review] ──► [In Progress] ──► [Done]
 intake      discovery+spec    spec approval     build+translate    all published
```

| Epic Status | Phase | Entry Criteria | Exit Criteria |
| :--- | :--- | :--- | :--- |
| **To Do** | Intake | Raw stakeholder request initialized via `@init-project` in **Agent 1** (checking Confluence/Jira for overlapping modules, having a person create the **Parent Epic (`[LND-XXX]`)** that the agent then fills in, and scaffolding the Confluence `[LND-XXX] <Initiative Title>` hub page)—or logged directly in Jira and backfilled via `@init-project`. | Assigned to an ID to run `@grill-discovery` in Agent 1 (or moved immediately to `In Progress` when kicking off discovery in the same Agent 1 chat). |
| **In Progress** | Discovery & Spec | `@grill-discovery` / `@to-sme-questionnaire` / `@to-learning-spec` active on the Parent Epic. | Confluence **LDS** drafted and sent to Sponsor + Lead SME for approval. |
| **In Review** | Spec Approval | LDS (Spec Status `In Review`) with Sponsor + Lead SME. | LDS approved (per-project target languages, UI posture, and formality registers locked); `@to-jira-tickets` executed in Agent 2 to fan out `DEL-01..0N` Stories as `Refined`. |
| **In Progress** | Build & Translate | Deliverable Stories (and any Localization Stories) are being built, reviewed, and translated. | Every Story under the Epic is `Done`, and every asset is deployed to LMS / Synthesia embed / Production WalkMe / Facilitator SharePoint kit. |
| **Done** | Published | Everything is live; `@retro-improve-ecosystem` logged if applicable. | Initiative complete. |

*(If your Jira does not allow `In Review` → `In Progress` on Epics, keep the Epic in `In Review` until all work is published and track spec approval in the Confluence LDS Spec Status only.)*

### English Lead Story (`lang:lead-en`, one per deliverable or learner-task slice)

```text
[Refined] ──► [In Progress] ──► [In Review] ──► [Done + lead-locked]
                    ▲   │
                    └─ [Blocked] (waiting on SME answers, staging UI, or another Story)
```

| Story Status | Meaning | Entry Criteria | Exit Criteria (Definition of Ready / Done) |
| :--- | :--- | :--- | :--- |
| **Refined** | Ready for Build | Imported from the `@to-jira-tickets` CSV file and set to `Refined` by Agent 2; links to approved Confluence LDS + Glossary; all upstream `is blocked by` issues are `Done`. | Picked up in **Agent 3 (Multimodal Content Studio)** (1 fresh chat per Story). |
| **In Progress** | Authoring + AI QA | Storyboard + Tool Execution Pack drafted in Confluence (and downloaded for SharePoint `/02-Authoring-Packs/`); fresh-context `@qa-review` run in **Agent 4**. If `@qa-review` flags `Blockers`, remediate them in Agent 3/Canvas first before building in Rise/Synthesia/WalkMe/M365 or sending to SMEs. | `@qa-review` passed (`Verdict: Ready for SME Review`, zero Blockers, label `qa-passed` added) and built asset ready for SME inspection. |
| **In Review** | SME / Sponsor Review | `qa-passed`; SME/Stakeholder reviewing in Confluence / Review 360 / Staging. | Zero open factual or pedagogical blockers; SME sign-off recorded on ticket. |
| **Blocked** | Waiting | Work cannot continue: open SME question (add `needs-sme-input`), staging UI not frozen, or an `is blocked by` Story not yet `Done`. Comment what it waits on. | Blocker cleared; move back to the status it came from. |
| **Done** + `lead-locked` | Lead Locked (Hard Gate) | English Lead (`en`) asset signed off and exported to `/03-Lead-Exports/`. Add label `lead-locked`. | Unblocks the project-selected `Localization` Stories (`lang:*`). If English-only (`i18n:none`), the asset is published straight away. |

### Localization Story (`modality:localization`, only for languages selected in the LDS)

```text
[Blocked] ──► [To Do] ──► [In Progress] ──► [In Review] ──► [Done]
 waits for     English      translating      native check     all locales
 Lead Lock     is Done +    (incl. vendor)                    approved
               lead-locked
```

| Story Status | Meaning | Exit Criteria |
| :--- | :--- | :--- |
| **Blocked** | Imported from the `@to-jira-tickets` CSV file and set to `Blocked` by Agent 2; waiting for its English Lead Story to be Lead Locked. | English Lead Story is `Done` + `lead-locked`. Jira does not move it automatically: Agent 2 (or the ID) moves it to `To Do`. |
| **To Do** | Ready to translate. | `@localize-pack` started in **Agent 4**. |
| **In Progress** | `@localize-pack` executed (1 language per turn) for the project's selected languages; XLIFF / dubbing / WalkMe multi-language build in progress (also while an external vendor translates). | Draft translations complete for every selected locale. |
| **In Review** | Native-speaker check against the Confluence Glossary & DNT rules. | All project-selected locales verified. |
| **Done** | Localized assets approved and ready to publish. | — |

---

## 3. Standardized Jira Labels

Because Team-Managed Jira projects vary in custom fields, all Agents and Skills rely on **standardized Jira Labels** (zero admin plugin overhead, 100% compatible with Langdock’s standard Jira integration actions):

- **Modality Labels:** `modality:rise`, `modality:synthesia`, `modality:walkme`, `modality:workshop`, `modality:job-aid`, `modality:localization`
- **Learning Path Labels:** `path:<path-id>` (e.g., `path:path-01`) groups the chunk Stories of one large training split by learner task (max 15 minutes per e-learning)
- **Stage / Readiness Labels:** `needs-sme-input`, `ready-for-agent`, `qa-passed`, `lead-locked`
- **Language Labels (English Always Lead + Per-Project Target Options):**
  - **Mandatory Lead:** `lang:lead-en` (plus `i18n:none` when no translations are selected for the project)
  - **Selectable Target Options (per project):** `lang:de-DE` (German), `lang:nl-NL` (Dutch), `lang:sv-SE` (Swedish), `lang:pl-PL` (Polish), `lang:cs-CZ` (Czech), `lang:ro-RO` (Romanian), `lang:it-IT` (Italian)

---

## 4. Standard Dependency Graph (`blocks` / `is blocked by`)

`@to-jira-tickets` enforces deterministic dependency chains so downstream assets never start against shifting inputs:

1. **Parent Epic LDS Approval Gate:** The **Parent Epic (`[LND-XXX]`)** moves `To Do` (Intake) → `In Progress` (Discovery & Spec) → `In Review` (LDS approval). Individual **English Lead Modality Stories** (`DEL-01`..`DEL-0N`) are only fanned out as `Refined` Stories once the Confluence LDS is approved (no separate `modality:spec` Story is created).
2. **Embedded Media Rule:** If a **Synthesia Video (`DEL-01`)** is embedded inside an **Articulate Rise Course (`DEL-02`)**:
   - *Storyboard drafting* for `DEL-01` and `DEL-02` can run **in parallel** once the LDS is locked!
   - However, `DEL-01` final MP4/embed sub-task `blocks` `DEL-02` final SCORM publish sub-task.
3. **Staging UI Rule (WalkMe):** Staging environment stability / UI freeze `blocks` WalkMe DOM element capture, though `@implement-walkme` UX/microcopy blueprinting can run as soon as UI screens/wireframes are known.
4. **Lead-Lock Localization Rule (Strict & Per-Project):** Only create Localization Stories for the specific languages selected in the project’s LDS (from `{German, Dutch, Swedish, Polish, Czech, Romanian, Italian}`). Every **English Lead Modality Story (`lang:lead-en`)** `blocks` its corresponding **Localization Story (`modality:localization`)** until the Lead ticket reaches **`6. Lead Locked`**.

---

## 5. Agent-Ready Jira Story Description Template

Every Story generated by `@to-jira-tickets` uses this exact Markdown structure so **Agent 3** or **Agent 4** can execute from the Jira Ticket Key alone:

```markdown
## Context & Canonical Pointers
- **Parent Epic:** [LND-XXX] <Initiative Title>
- **Confluence LDS URL:** <Link to Approved Learning Design Spec>
- **Deliverable ID in LDS:** <e.g., DEL-02>
- **Domain Glossary & DNT URL:** <Link to Confluence Glossary>
- **SharePoint Source Folder:** </Sites/LD-Production/Initiatives/LND-XXX/> (or upload/download files directly in Langdock Chat)

## Scope & Behavioral Alignment
- **Modality:** <Articulate Rise 360 | Interactive Job Aid | Synthesia | WalkMe | Workshop | Localization Pack>
- **Language Scope:** <Lead EN (lang:lead-en) | Selected Target Locales from de-DE, nl-NL, sv-SE, pl-PL, cs-CZ, ro-RO, it-IT>
- **Target Audience:** <Segment from LDS>
- **Traces to Objectives:** <BO-1, BO-2>
- **Learner Task:** <The one job task the learner can do after this e-learning>
- **Learning Path & Order:** <e.g., PATH-01, chunk 2 of 6 | None>
- **Target Seat Time / Length:** <e.g., 15 mins / 4 lessons + 2 Signature HTML Code Blocks (max 15 min for self-paced e-learning)>

## Deliverable Contract (What Agent + ID Produce)
1. **Confluence Storyboard / Blueprint Page:** `[LND-YYY] <Deliverable Title> — <Rise 360 Storyboard | Interactive Job Aid Blueprint | Synthesia Script | WalkMe Blueprint | Workshop Blueprint | Localization Pack (<Locale>)>`
2. **Tool-Native Execution Pack:** <e.g., Downloadable [LND-YYY]-Rise-Magic-Import.docx + zero-CDN [LND-YYY]-B*.*.html Code Blocks & Insertion Manifest + Rise AI Prompt Pack uploaded to SharePoint /02-Authoring-Packs/>
3. **Built Asset:** <e.g., Articulate Rise 360 course + Review 360 link | SharePoint HTML Job Aid>

## Dependencies
- **Blocked By:** <Issue Keys, if any>
- **Blocks:** <Downstream Issue Keys, e.g., Localization Pack LND-ZZZ>

## Acceptance Criteria & QA Gate
- [ ] All `BO-*` objectives mapped in LDS are practiced via varied pedagogical formats (not passive text dumps)
- [ ] Seat time within 15 minutes, one learner task, and ends at a natural break (recap + "next up") with its own completion
- [ ] Terminology & UI strings match Confluence Glossary & DNT Registry (and any custom `.html` Code Blocks/Job Aids isolate 100% of strings in top-of-file `COPY` JSON)
- [ ] Localization headroom respected (+30% char buffer on UI/buttons/balloons; <=135 WPM for voiceover)
- [ ] Passed fresh-context `@qa-review` audit in Agent 4 (`qa-passed` with zero Blockers before SME review)
- [ ] SME factual sign-off recorded (Story `Done` + label `lead-locked` before any selected localization starts)
```
