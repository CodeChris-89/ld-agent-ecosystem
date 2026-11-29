# Jira Project & Dependency Blueprint (`LND`)

In Matt Pocock’s `/to-tickets` workflow, tickets are **self-contained, agent-ready work items** with explicit blocking dependencies—so an implementer (or a fresh Langdock Agent session) can pick up a single ticket, follow its Confluence Spec link, and build without reconstructing past chats.

---

## 1. Recommended Jira Project Configuration

- **Project Type:** Jira Software (Company-Managed or Team-Managed Kanban / Scrum)
- **Recommended Project Key:** `LND`
- **Issue Type Hierarchy:**

| Issue Type | L&D Scope | Example Summary |
| :--- | :--- | :--- |
| **Epic** | One Training Initiative / Blended Module Program (minted at intake via `@init-project` in Agent 1, 1:1 with a Confluence Initiative Hub & LDS; tracks `1. Intake` → `2. Discovery & Spec`) | `Opportunity & CPQ Rollout Enablement` |
| **Story** | One distinct, reviewable deliverable created once the LDS is approved (Rise Module, Synthesia Video, WalkMe Flow, Workshop Kit, or Localization Pack) | `[DEL-02][Rise] Mastering CPQ Judgment & Exceptions (Lead EN)` |
| **Sub-task** | Atomic human or production step inside a Story (SME Sign-Off, Screen Capture, LMS SCORM Upload, WalkMe Staging QA) | `SME Review & Sign-Off in Review 360` |

---

## 2. Kanban Board Workflow & Status Gates

Configure 8 clean columns/statuses so both English Lead production and per-project Post-Lock Localization flow predictably across one board:

```text
[1. Intake] ──► [2. Discovery & Spec] ──► [3. Ready for Build] ──► [4. In Authoring]
                                                                          │
[8. Published] ◄── [7. Localizing] ◄── [6. Lead Locked] ◄── [5. QA & SME Review]
```

| Status | Entry Criteria | Exit Criteria (Definition of Ready / Done) |
| :--- | :--- | :--- |
| **1. Intake** | Raw stakeholder request initialized via `@init-project` in **Agent 1** (checking Confluence/Jira for overlapping modules, minting the **Parent Epic (`[LND-XXX]`)**, and scaffolding the Confluence `[LND-XXX] <Initiative Title>` hub page)—or logged directly in Jira and backfilled via `@init-project`. | Assigned to an ID to run `@grill-discovery` in Agent 1 (or moved immediately to `2. Discovery & Spec` when kicking off discovery in the same Agent 1 chat). |
| **2. Discovery & Spec** | `@grill-discovery` / `@to-sme-questionnaire` active on the Parent Epic (`[LND-XXX]`). | Confluence **LDS** approved by Sponsor + Lead SME (with per-project target languages, UI posture, and formality registers locked); `@to-jira-tickets` executed in Agent 2 to fan out `DEL-01..0N` Stories into `3. Ready for Build`. |
| **3. Ready for Build** | Deliverable Story links to approved Confluence LDS + Glossary; all upstream `is blocked by` issues resolved. | Picked up in **Agent 3 (Multimodal Content Studio)** (1 fresh chat per Story). |
| **4. In Authoring** | Storyboard + Tool Execution Pack drafted in Confluence (and downloaded for SharePoint `/02-Authoring-Packs/`); fresh-context `@qa-review` run in **Agent 4**. If `@qa-review` flags `Blockers`, remediate them in Agent 3/Canvas first before building in Rise/Synthesia/WalkMe/M365 or sending to SMEs. | `@qa-review` passed (`Verdict: Ready for SME Review`, zero Blockers, label `qa-passed` added) and built asset ready for SME inspection. |
| **5. QA & SME Review** | `@qa-review` passed (`qa-passed`); SME/Stakeholder reviewing in Confluence / Review 360 / Staging. | Zero open factual or pedagogical blockers; SME sign-off recorded on ticket. |
| **6. Lead Locked** | **Hard Gate:** English Lead (`en`) asset signed off and exported to `/03-Lead-Exports/`. | Unblocks project-selected `Localization` Stories (`lang:*`); if English-only (`i18n:none`), moves straight to `Published`. |
| **7. Localizing** | `@localize-pack` executed in **Agent 4** (1 language per turn) for the project’s selected languages; XLIFF / dubbing / WalkMe multi-language build & native check in progress. | All project-selected locales verified against Confluence Glossary & DNT rules. |
| **8. Published** | Deployed to LMS / Synthesia embed / Production WalkMe / Facilitator SharePoint kit; `@retro-improve-ecosystem` logged if applicable. | Initiative complete. |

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

1. **Parent Epic LDS Approval Gate:** The **Parent Epic (`[LND-XXX]`)** tracks `1. Intake` → `2. Discovery & Spec`. Individual **English Lead Modality Stories** (`DEL-01`..`DEL-0N`) are only fanned out into `3. Ready for Build` once the Confluence LDS is approved (no separate `modality:spec` Story is created).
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
- [ ] SME factual sign-off recorded (`6. Lead Locked` before any selected localization starts)
```
