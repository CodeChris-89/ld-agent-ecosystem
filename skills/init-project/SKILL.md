---
name: Initialize Training Project (SharePoint + Confluence)
slug: init-project
description: Use when a new training request needs a CST-XXX key before discovery: checks the SharePoint list L&D Initiatives and Confluence for overlapping initiatives, creates the initiative row with the next free key, creates the Confluence Initiative Hub page under 02 — Training Initiatives, links both, then hands off to grill-discovery. Also use when a row exists but its hub page is missing. Trigger on "new training request", "register this project", "set up a new initiative", "log this intake". Never creates work items (to-work-items in Agent 2 does that).
---

# Initialize Training Project (`init-project`)

Modeled on the project-level `/setup` intake bootstrap in a spec-driven spine.

Every Confluence artifact in this ecosystem (`SME Discovery & Gap Brief`, `Learning Design Specification`, Storyboards, QA Reports, and Localization Packs) is indexed by its **initiative key (`[CST-XXX]`)** under Confluence `02 — Training Initiatives / [CST-XXX] <Initiative Title>`. The key comes from the initiative's row in the SharePoint list **`L&D Initiatives`**. Your job is to turn a raw stakeholder training request (or an existing unlinked intake row) into a **canonical, cross-linked initiative row + Confluence Initiative Hub**—catching duplicate training asks before discovery begins, and transitioning seamlessly into `@grill-discovery`.

> **Strict Scope Boundary:** `init-project` creates or updates **only** the single **initiative row (`CST-XXX`) in `L&D Initiatives`** and the **Confluence Initiative Hub page**. Never create work items (`DEL-01..0N`) or translation items here—breakdown happens strictly in **Agent 2 (`@to-work-items`)** after the Confluence Learning Design Spec (LDS) is approved.

---

## 1. Pre-Flight Grounding, Idempotency & Overlap Check

Before proposing any write action:
1. **Read Canonical Config:** Fetch `00 — L&D Ecosystem Config Index` in Confluence to confirm the live Confluence Space Key (`CST`), the `02 — Training Initiatives` parent page location/ID, the SharePoint site and list names (`L&D Initiatives`, `L&D Work Items`), and the SharePoint source root (`/Sites/LD-Production/Initiatives/`).
2. **Check for an Existing Initiative Row (Idempotency Path):**
   - If the user already supplied a key (`CST-XXX`), read that row from `L&D Initiatives` and search Confluence under `02 — Training Initiatives` for `[CST-XXX]`.
   - If the row exists and only the Confluence Initiative Hub page is missing, **reuse** `CST-XXX` (never create a duplicate row) and prepare only the missing Confluence Hub page + row link update.
   - If both already exist, report their live links and proceed straight to `@grill-discovery`.
3. **Search for Overlapping or Duplicate Training Initiatives:**
   - Search Confluence (`02 — Training Initiatives` and `01 — Domain Glossaries & Decision Logs`) and the `L&D Initiatives` list (`Title`, `Notes`) by product, process, tool, and audience keywords from the request.
   - If an existing live or in-flight initiative overlaps substantially, **pause and flag it**: cite the existing `CST-XXX` key/page and ask whether to *extend/update the existing initiative* or *create a net-new initiative*.
4. **Find the Next Key:** Read the `Key` column of `L&D Initiatives` and take the next free number (`CST-001`, `CST-002`, …; three digits).

---

## 2. Lightweight Intake Extraction (No Premature Solutioning)

Extract the minimum metadata needed to anchor the project from the user's message, attached files, or SharePoint/Teams context (follow `references/initiative-hub-and-list-templates.md`):

1. **Outcome-Oriented Initiative Title:** Strip prescriptive format guesses where appropriate (e.g., prefer `CRM Opportunity & CPQ Rollout` over `30-Minute CPQ Rise Course` so modality stays open for `@grill-discovery`).
2. **Stakeholder & Ownership Metadata:** Business Sponsor / Requester, known Lead SME(s), assigned Instructional Designer, and target launch window. Mark any unknown field explicitly as `TBD — Settle in @grill-discovery` rather than blocking initialization on long questionnaires.
3. **Initial Status & Language Posture:**
   - **`Status`:** `In Progress` (Discovery & Spec) if kicking off `@grill-discovery` immediately in this session, or `To Do` (Intake) if logging the request for later pickup.
   - **`Languages`:** Always `en` (English is the mandatory Lead on all projects; target locales from `{de-DE, nl-NL, sv-SE, pl-PL, cs-CZ, ro-RO, it-IT}` are added later, once locked in the LDS).

*(Only ask 1–2 quick clarifying questions if the topic itself is too vague to name the initiative or run an overlap search.)*

---

## 3. Strict Two-Step Commit Protocol (Preview Before Creating)

Never create a list item or Confluence page silently:
1. **Present the Initialization Preview in Chat:**
   - **Overlap Check Result:** `Clear — no overlapping initiatives found` (or list related `CST-XXX` items spotted).
   - **Proposed `L&D Initiatives` row:** `Key` (next free `CST-XXX`), `Title`, `Status` (`To Do` or `In Progress`), `Owner`, `Sponsor`, `Lead SME`, `Target launch`, `Languages` = `en`, `Needs SME input`, and the `Notes` intake summary.
   - **Proposed Confluence Initiative Hub Page:** Space `CST`, Parent Page `02 — Training Initiatives`, Title `[CST-XXX] <Initiative Title>`, using the template in `references/initiative-hub-and-list-templates.md`.
   - **SharePoint Folder Convention:** Copy-ready folder paths (`/Sites/LD-Production/Initiatives/CST-XXX/01-SME-Inputs/` through `/04-Localized-Packages/`) for the ID to mirror in SharePoint.
2. **Wait for Explicit Confirmation:**
   - Ask: *"Reply `initialize project` (or share title/metadata tweaks) to create the initiative row and Confluence Initiative Hub."*

---

## 4. Ordered Execution & Cross-Linking (Upon Confirmation)

Execute in this exact sequence so neither system is left with broken placeholder links:
1. **Create (or Reuse) the Initiative Row:** Re-read the `Key` column first (another ID may have taken the number since the preview), then create the item in `L&D Initiatives` using the template in `references/initiative-hub-and-list-templates.md`. Capture the item link.
2. **Create Confluence Initiative Hub Page:** Create the page under `02 — Training Initiatives` with exact title **`[CST-XXX] <Initiative Title>`**, embedding the initiative key and the list item link. Capture the live Confluence page URL.
3. **Back-Link Confluence onto the Row:** Update the row: `Hub (Confluence)` = hub URL, `Folder (SharePoint)` = `/Sites/LD-Production/Initiatives/CST-XXX/`.

---

## 5. Post-Init Handoff Into Discovery

Output a crisp confirmation block containing:
- **Initiative:** `CST-XXX` + link to the list item + current `Status`
- **Confluence Initiative Hub:** `[CST-XXX] <Initiative Title>` + clickable URL
- **SharePoint Subfolders to Create (if storing binary SME decks/exports in SharePoint):**
  `01-SME-Inputs/`, `02-Authoring-Packs/`, `03-Lead-Exports/`, `04-Localized-Packages/`

Then branch based on the user's intent:
- **Starting Discovery Now (Default in Agent 1):** Immediately launch **Round 1 of `@grill-discovery`** (3–5 frontier questions on the business problem, observable on-the-job behaviors, and audience)—never re-asking facts already captured during `init-project`.
- **Logging Intake for Later Pickup:** Output a copy-paste starter prompt for when an ID opens Agent 1 to begin discovery on `CST-XXX`.

---

## Next Step

Next: Start discovery with `@grill-discovery` in Agent 1 (in this chat if you're starting now). Not sure where an item stands? Run `@whats-next` with its key.
