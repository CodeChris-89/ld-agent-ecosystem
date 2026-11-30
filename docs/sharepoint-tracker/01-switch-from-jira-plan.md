# Plan: Track L&D Work in SharePoint Lists Instead of Jira

**Decision (2026-11-30, Christian):** Nobody outside the L&D team needs this work in Jira. We move work tracking to SharePoint lists. Background: `docs/jira-setup/do-we-need-jira.md`.

**Status:** plan only. Nothing in the skills or agents changes until step 1 (the Langdock test) passes.

---

## Step 1: Test that Langdock can write list items (Christian, about 10 minutes)

Langdock's directory says the SharePoint integration can "manage lists", but not whether that includes adding and editing list items. Test it before we change anything.

1. In a test SharePoint site, create a list `Langdock Test` with columns `Title` (text) and `Status` (choice: `To Do`, `Done`).
2. In Langdock, open the SharePoint integration settings and note the names of all list-related actions (for example "Create list item", "Update list item", "Get list items"). If a list action is switched off, note that too.
3. In a Langdock chat with SharePoint enabled, ask:
   - "Add an item to the list `Langdock Test` with Title `Test 1` and Status `To Do`."
   - "Change the Status of `Test 1` to `Done`."
   - "List all items in `Langdock Test` where Status is `Done`."
4. Report back which of the three worked.

| Result | What we do |
| :--- | :--- |
| All three work | Go ahead with the plan below. |
| Read and update work, create does not | Same plan, but Agent 2 writes the new rows as an Excel table and the ID pastes them into the list (Lists grid view accepts paste from Excel). One manual step per training. |
| Only read works | Stop. Compare with Microsoft Planner (Langdock says it can "add or update tasks") before going further. |

---

## Step 2: Set up two lists (one site, about 30 minutes)

Create both lists on the L&D SharePoint site (`/Sites/LD-Production`).

### List 1: `L&D Initiatives` (replaces the Jira Epic)

| Column | Type | Notes |
| :--- | :--- | :--- |
| `Title` | Text | Training name |
| `Key` | Text | `LND-001`, `LND-002`, … Set by Agent 1 at intake (next free number). Used in Confluence page titles instead of the Jira key. |
| `Status` | Choice | `To Do`, `In Progress`, `In Review`, `Done` (same as the Epic statuses today) |
| `Owner` | Person | Lead ID |
| `Sponsor` | Person | |
| `Target launch` | Date | |
| `Languages` | Choice (multiple) | `en` (always) plus `de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT` |
| `Spec (Confluence)` | Hyperlink | LDS page |
| `Hub (Confluence)` | Hyperlink | Initiative hub page |
| `Folder (SharePoint)` | Hyperlink | Initiative folder |

### List 2: `L&D Work Items` (replaces Stories)

| Column | Type | Notes |
| :--- | :--- | :--- |
| `Title` | Text | Same summary format as today, e.g. `[DEL-02.1][Rise] Raise a Purchase Request (Lead EN)` |
| `Key` | Text | `LND-001-01`, `LND-001-02`, … |
| `Initiative` | Lookup → `L&D Initiatives` | Replaces the Epic link |
| `Type` | Choice | `Deliverable (Lead EN)`, `Translation` |
| `Status` | Choice | `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done` |
| `Lead locked` | Yes/No | English sign-off gate (replaces the `lead-locked` label) |
| `Published` | Yes/No | Replaces the `published` label |
| `Modality` | Choice | `Rise`, `Synthesia`, `WalkMe`, `Workshop`, `Job aid`, `Localization` |
| `Languages` | Choice (multiple) | `en` for lead items; target locales for translation items |
| `Path` | Text | `path-01` if part of a Learning Path |
| `Path order` | Number | |
| `Learner task` | Text | |
| `Seat time (min)` | Number | Max 15 for self-paced e-learning |
| `Blocked by` | Lookup → `L&D Work Items` (multiple) | Replaces the `is blocked by` link |
| `Assigned to` | Person | |
| `Due` | Date | |
| `Storyboard (Confluence)` | Hyperlink | The self-contained brief lives here |
| `Asset link` | Hyperlink | Built asset (Rise, Synthesia, …) |
| `Needs SME input` | Yes/No | Replaces the `needs-sme-input` label |
| `Brief` | Multiple lines of text | Short version of today's Story description: pointers, acceptance criteria |
| `Handoff notes` | Multiple lines of text (append changes) | Replaces handoff comments; keeps a history |

**Views:** a board view grouped by `Status`; "My items" (Assigned to = me); "Blocked"; one view per initiative.

---

## Step 3: Automatic translation unblock (optional, about 30 minutes)

Jira did not do this automatically; with a SharePoint list we can, using only **Standard** Power Automate connectors (SharePoint, Teams), so no Premium licence is needed.

Flow `Unblock translations when English is locked`:

1. Trigger: *When an item is created or modified* in `L&D Work Items`.
2. Condition: `Type` = `Deliverable (Lead EN)`, `Status` = `Done`, `Lead locked` = Yes.
3. *Get items* in `L&D Work Items` where `Type` = `Translation` and `Status` = `Blocked` and `Blocked by` contains this item.
4. For each: if all of its `Blocked by` items are `Done` + `Lead locked`, set `Status` = `To Do` and post a Teams message to `Assigned to`.

Until this flow exists, the agents keep doing the check by hand, as they do today.

---

## Step 4: Change the kit (one PR, after step 1 passes)

The breakdown logic stays the same: vertical learner-task slices, 15-minute cap, translation items per deliverable or path, the two-step "preview, then confirm" protocol. Only the target system and names change.

| Area | Files | Change |
| :--- | :--- | :--- |
| Backlog skill | `skills/to-jira-tickets/` (rename to `to-work-items`), `references/ticket-dependency-rules.md` | Create rows in `L&D Work Items` instead of Stories; `Blocked by` lookup instead of issue links; columns instead of labels |
| Intake | `skills/init-project/SKILL.md`, `references/initiative-hub-and-epic-templates.md` | Create a row in `L&D Initiatives` with the next `LND-NNN` key instead of a Jira Epic |
| Status and handoff | `skills/ld-status-and-handoff/SKILL.md` | Read status from the lists; write handoff notes to `Handoff notes` |
| Build and QA skills | `implement-rise`, `implement-synthesia`, `implement-walkme`, `implement-workshop`, `interactive-code-and-visuals`, `qa-review`, `localize-pack` | "Jira Story" → "work item"; status updates go to the list |
| Spec skills | `to-learning-spec` (+ `lds-schema.md`), `grill-discovery`, `domain-glossary-adr`, `pedagogy-and-brand-voice`, `retro-improve-ecosystem` | Wording only |
| Agents | `agents/01`–`04` | Replace the Jira integration actions with SharePoint list actions (exact names from step 1) |
| Confluence templates | `docs/confluence-templates/00`, `02`, `04`, `05` | Section 8 of the spec lists work item keys and links to the list |
| Setup docs | `docs/jira-setup/` → `docs/sharepoint-tracker/`, `docs/rollout/01` and `02`, `README.md` | New setup guide for the two lists and the flow |
| Overview | `onboarding-and-architecture/01-architecture-map.html` | Replace Jira with SharePoint lists in the map |

**PR #3** (making the kit work with an update-only Jira) and the Jira automation note in PR #4 become unnecessary once this lands. Close PR #3 rather than merging it, or merge it only if the pilot starts before the switch.

---

## Open questions

- Which SharePoint site should hold the lists? (Assumed: the L&D production site.)
- Does the team want one board for all trainings (default in this plan) or one list per training?
- Do existing Jira `LND` issues need to move over, or do we start fresh with the next training?
