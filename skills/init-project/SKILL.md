---
name: Initialize Training Project (Jira + Confluence)
slug: init-project
description: Use when initializing, registering, or spinning up a new L&D training project or stakeholder intake request—checks Confluence and Jira for overlapping initiatives, mints the canonical Jira Parent Epic ([LND-XXX]), scaffolds the Confluence Initiative Hub parent page under 02 — Training Initiatives, cross-links both records, and hands off cleanly into @grill-discovery.
---

# Initialize Training Project (`init-project`)

Modeled on the project-level `/setup` intake bootstrap in a spec-driven spine.

Every Confluence artifact in this ecosystem (`SME Discovery & Gap Brief`, `Learning Design Specification`, Storyboards, QA Reports, and Localization Packs) is indexed by its **Jira Parent Epic Key (`[LND-XXX]`)** under Confluence `02 — Training Initiatives / [LND-XXX] <Initiative Title>`. Your job is to turn a raw stakeholder training request (or an existing unlinked intake ticket) into a **canonical, cross-linked Jira Parent Epic + Confluence Initiative Hub**—catching duplicate training asks before discovery begins, and transitioning seamlessly into `@grill-discovery`.

> **Strict Scope Boundary:** `init-project` creates or updates **only** the single **Parent Epic (`[LND-XXX]`)** and **Confluence Initiative Hub page**. Never create deliverable Stories (`DEL-01..0N`), Sub-tasks, or Localization tickets here—backlog fan-out happens strictly in **Agent 2 (`@to-jira-tickets`)** after the Confluence Learning Design Spec (LDS) is approved.

---

## 1. Pre-Flight Grounding, Idempotency & Overlap Check

Before proposing any write action:
1. **Read Canonical Config:** Fetch `00 — L&D Ecosystem Config Index` in Confluence to confirm the live Confluence Space Key (`LND`), the `02 — Training Initiatives` parent page location/ID, the Jira Project Key (`LND`), and the SharePoint source root (`/Sites/LD-Production/Initiatives/`).
2. **Check for an Existing Intake Epic (Idempotency Path):**
   - If the user already supplied a Jira Epic key (`[LND-XXX]`), fetch that Jira issue and search Confluence under `02 — Training Initiatives` for `[LND-XXX]`.
   - If the Jira Epic exists and only the Confluence Initiative Hub page is missing, **reuse** `[LND-XXX]` (never mint a duplicate Epic) and prepare only the missing Confluence Hub page + Jira cross-link update.
   - If both already exist, report their live URLs and proceed straight to `@grill-discovery`.
3. **Search for Overlapping or Duplicate Training Initiatives:**
   - Search Confluence (`02 — Training Initiatives` and `01 — Domain Glossaries & Decision Logs`) and Jira (`LND` Epics) by product, process, tool, and audience keywords from the request.
   - If an existing live or in-flight initiative overlaps substantially, **pause and flag it**: cite the existing `[LND-XXX]` key/page and ask whether to *extend/update the existing initiative* or *mint a net-new Parent Epic*.

---

## 2. Lightweight Intake Extraction (No Premature Solutioning)

Extract the minimum metadata needed to anchor the project from the user's message, attached files, or SharePoint/Teams context (follow `references/initiative-hub-and-epic-templates.md`):

1. **Outcome-Oriented Initiative Title:** Strip prescriptive format guesses where appropriate (e.g., prefer `CRM Opportunity & CPQ Rollout` over `30-Minute CPQ Rise Course` so modality stays open for `@grill-discovery`).
2. **Stakeholder & Ownership Metadata:** Business Sponsor / Requester, known Lead SME(s), assigned Instructional Designer, and target launch window. Mark any unknown field explicitly as `TBD — Settle in @grill-discovery` rather than blocking initialization on long questionnaires.
3. **Initial Status & Language Posture:**
   - **Target Jira Epic Status:** Set to `2. Discovery & Spec` if kicking off `@grill-discovery` immediately in this session, or `1. Intake` if logging the request into the backlog for later pickup.
   - **Labels:** Always attach `lang:lead-en` (English is mandatory Lead on all projects; target locales from `{de-DE, nl-NL, sv-SE, pl-PL, cs-CZ, ro-RO, it-IT}` or `i18n:none` are locked later in the LDS).

*(Only ask 1–2 quick clarifying questions if the topic/subject itself is too vague to name the Epic or run an overlap search.)*

---

## 3. Strict Two-Step Commit Protocol (Preview Before Minting)

Never create a Jira Epic or Confluence page silently:
1. **Present the Initialization Preview in Chat:**
   - **Overlap Check Result:** `Clear — no overlapping initiatives found` (or list related `[LND-XXX]` items spotted).
   - **Proposed Jira Parent Epic (`Project: LND`, `Issue Type: Epic`):** Summary, initial status (`1. Intake` or `2. Discovery & Spec`), labels (`lang:lead-en`), and Epic description preview. *(Note: `[LND-XXX]` is assigned automatically by Jira upon creation.)*
   - **Proposed Confluence Initiative Hub Page:** Space `LND`, Parent Page `02 — Training Initiatives`, Title `[<Minted-LND-Key>] <Initiative Title>`, using the template in `references/initiative-hub-and-epic-templates.md`.
   - **SharePoint Folder Convention:** Copy-ready folder paths (`/Sites/LD-Production/Initiatives/[LND-XXX]/01-SME-Inputs/` through `/04-Localized-Packages/`) for the ID to mirror in SharePoint.
2. **Wait for Explicit Confirmation:**
   - Ask: *"Reply `initialize project` (or share title/metadata tweaks) to create the Jira Parent Epic and Confluence Initiative Hub."*

---

## 4. Ordered Execution & Cross-Linking (Upon Confirmation)

Execute in this exact sequence so neither system is left with broken placeholder links:
1. **Mint (or Reuse) Jira Parent Epic:** Call `Jira: Create issue` (`Project = LND`, `Issue Type = Epic`) using the Epic template in `references/initiative-hub-and-epic-templates.md`. Capture the live **`[LND-XXX]`** key and Jira URL. *(If Jira workflow transitions require a separate step to move from `1. Intake` to `2. Discovery & Spec`, apply `Jira: Update issue` as needed.)*
2. **Create Confluence Initiative Hub Page:** Call `Confluence: Create page` under `02 — Training Initiatives` with exact title **`[LND-XXX] <Initiative Title>`**, embedding the live Jira Epic key and URL. Capture the live Confluence page URL.
3. **Back-Link Confluence onto Jira Epic:** Call `Jira: Update issue` on `[LND-XXX]` to insert the live Confluence Initiative Hub URL and finalized `/Sites/LD-Production/Initiatives/[LND-XXX]/` SharePoint path into the Epic description (or post as a pinned comment if description edits are restricted).

---

## 5. Post-Init Handoff Into Discovery

Output a crisp confirmation block containing:
- **Jira Parent Epic:** `[LND-XXX]` + clickable URL + current status
- **Confluence Initiative Hub:** `[LND-XXX] <Initiative Title>` + clickable URL
- **SharePoint Subfolders to Create (if storing binary SME decks/exports in SharePoint):**
  `01-SME-Inputs/`, `02-Authoring-Packs/`, `03-Lead-Exports/`, `04-Localized-Packages/`

Then branch based on the user's intent:
- **Starting Discovery Now (Default in Agent 1):** Immediately launch **Round 1 of `@grill-discovery`** (3–5 frontier questions on the business problem, observable on-the-job behaviors, and audience)—never re-asking facts already captured during `init-project`.
- **Logging Intake for Later Pickup:** Output a copy-paste starter prompt for when an ID opens Agent 1 to begin discovery on `[LND-XXX]`.
