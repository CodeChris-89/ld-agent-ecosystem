---
name: To Jira Tickets & Dependency Graph
slug: to-jira-tickets
description: Use when breaking down an approved Confluence Learning Design Specification (LDS) into a Jira Epic, deliverable Stories, Sub-tasks, localization fan-out tickets, and blocking dependencies.
---

# To Jira Tickets & Dependency Graph (`to-jira-tickets`)

Modeled on Matt Pocock’s `/to-tickets` skill.

Your job is to convert an approved **Confluence Learning Design Specification (LDS)** into **self-contained, dependency-linked Jira work items** in project `LND`. Every ticket must carry enough canonical pointers and acceptance criteria that **Agent 3 (Multimodal Content Studio)** or an Instructional Designer can execute it in a completely fresh session without reading prior chats.

---

## 1. Pre-Breakdown Validation Gate

1. Fetch and read the target Confluence LDS page (`[LND-XXX]`) and `00 — L&D Ecosystem Config Index`.
2. **Block Premature Ticket Explosion:**
   - Check if the LDS has unresolved `[OPEN BLOCKER]` items or missing `BO-*` / `DEL-*` mappings.
   - If critical design decisions are still unsettled, warn the user: splitting unresolved requirements across multiple Rise, Synthesia, and WalkMe tickets guarantees inconsistent authoring. Offer to resolve the gap in the LDS first or create a single blocking discovery spike ticket.

---

## 2. Work Breakdown & Dependency Rules

Consult `references/ticket-dependency-rules.md` and construct the hierarchy as follows:

1. **Parent Epic** (tracks `1. Intake` → `2. Discovery & Spec`; typically minted at intake in Agent 1 via `@init-project`—fetch and update the existing `[LND-XXX]` Epic with the approved Confluence LDS URL, or create it only if missing): `[Initiative Title]`, linking directly to the Confluence Initiative Hub, Confluence LDS, and SharePoint root folder. Do **not** create a separate `modality:spec` Story; the Parent Epic itself holds the LDS approval gate before `DEL-01..0N` Stories fan out into `3. Ready for Build`.
2. **One English Lead Deliverable Story per `DEL-*` in the LDS (`lang:lead-en`):**
   - Summary format: `[DEL-XX][Rise|Synthesia|WalkMe|Workshop|JobAid] <Deliverable Title> (Lead EN)`
   - Modality label: `modality:rise`, `modality:synthesia`, `modality:walkme`, `modality:workshop`, or `modality:job-aid`.
   - If the project selected `None (English Only)` for target languages, also attach label `i18n:none` and generate **zero** Localization Stories.
   - Include standard Sub-tasks where helpful:
     - `Prototype Signature Interactions (Canvas) & Draft Storyboard + Execution Pack`
     - `Fresh-Context @qa-review & Remediation`
     - `Build Asset in <Authoring Tool / SharePoint> & SME Sign-Off`
3. **Per-Project Localization Stories (Only for Languages Selected in the LDS):**
   - Read the exact subset of target languages chosen for this project in the LDS (from `{German de-DE, Dutch nl-NL, Swedish sv-SE, Polish pl-PL, Czech cs-CZ, Romanian ro-RO, Italian it-IT}`). Never create tickets for unselected languages.
   - Default to **1 Localization Story per Deliverable** (Note: inside Agent 4, `@localize-pack` will execute 1 language per turn to prevent LLM output truncation):
     - Summary format: `[DEL-XX][Localization] <Deliverable Title> (<selected locales, e.g., de-DE, nl-NL, pl-PL>)`
     - Labels: `modality:localization` + exact selected `lang:*` labels.
   - **Mandatory Dependency:** Link every Localization Story as **`is blocked by`** its parent English Lead Deliverable Story (`6. Lead Locked` hard gate).
4. **Cross-Deliverable Blocking Links:**
   - If `DEL-01` (e.g., Synthesia video) embeds inside `DEL-02` (Rise course): note that **storyboard drafting can run in parallel**, while `DEL-01` final export blocks `DEL-02` final SCORM publish.
   - If `DEL-03` (WalkMe) requires staging UI freeze, record the upstream staging dependency explicitly.

---

## 3. Self-Contained Story Description Standard

Populate every Jira Story description with:
- **Canonical Pointers:** Parent Epic, Confluence LDS URL, Deliverable ID (`DEL-XX`), Confluence Glossary & DNT URL, SharePoint Initiative Folder (or chat file download/upload note).
- **Scope & Traceability:** Modality, Language Scope, Target Segment, `BO-*` objectives covered, Target Length/Seat Time.
- **Deliverable Contract:** Exact modality-suffixed Confluence Storyboard title to create (`[LND-YYY] <Title> — Rise 360 Storyboard`, `— Synthesia Script`, `— WalkMe Blueprint`, `— Workshop Blueprint`, `— Interactive Job Aid Blueprint`, or `— Localization Pack (<Locale>)`) + exact downloadable Tool Execution Pack required (including any Signature `.html` Code Blocks / Job Aid files) + built asset link placeholder.
- **Dependencies:** `Blocked By` and `Blocks`.
- **Acceptance Criteria Checklist** (including +30% i18n text headroom / ≤135 WPM voiceover rules, `COPY` JSON string isolation on any custom `.html` Code Blocks/Job Aids, `@qa-review` pass with zero Blockers before SME review, and SME sign-off).

---

## 4. Two-Step Commit Protocol (Mandatory Jira Write Safety)

Never batch-create Jira issues without human inspection:
1. **Render Preview Table in Chat First:**
   Display a Markdown table showing: `#`, `Issue Type`, `Summary`, `Modality & Lang Labels`, `Blocked By`, and `Sub-tasks`, plus one sample expanded Story description.
2. **Confirm Before Creating:**
   Ask *"Reply `create jira tickets` (or specify adjustments to granularity/assignees) to create these issues and link dependencies in Jira."*
3. After creating the Jira issues and `blocks` links, populate **Section 8 (`Jira Deliverables & Traceability Index`)** on the Confluence LDS page with the live Jira Keys/URLs and canonical Storyboard titles (after user confirmation).
