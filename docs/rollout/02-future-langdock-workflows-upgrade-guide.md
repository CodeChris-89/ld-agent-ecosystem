# Future Upgrade Guide: Adding Langdock Workflows (Phase 2 Automation)

Right now, your ecosystem operates with **zero Langdock Workflows** using our **Two-Step Chat Commit Protocol**. Because every Skill already uses deterministic Confluence titles, standardized SharePoint list columns (`Type`, `Modality`, `Languages`, `Status`, `Blocked by`), and structured Markdown schemas, upgrading when Langdock Workflows become available requires **zero redesign of your Skills or Confluence templates**.

> **Golden Rule:** Keep creative, pedagogical, and judgment-heavy tasks (`grill-discovery`, `to-learning-spec`, `implement-*`, `qa-review`) inside **interactive Agent + Skill chats**. Promote **only** repetitive multi-system plumbing into **Langdock Workflows**!

---

## Top 3 High-ROI Workflows to Build When Unlocked

### Workflow 1: `Publish Work Items from Approved LDS` (Attached to Agent 2 on `Needs approval`)
- **Problem Solved:** Eliminates slow sequential chat tool calls when creating 8–12 work items with `Blocked by` lookups one by one.
- **Trigger:** Agent-callable Workflow attached to **Agent 2 (`L&D Delivery & Backlog Lead`)** configured to **`Needs approval`**.
- **Steps:**
  1. Receive structured JSON array of approved work items from `to-work-items`.
  2. Create the English Lead items in `L&D Work Items`, then the selected per-project translation items.
  3. Set the `Blocked by` lookups deterministically and move the initiative row to `In Progress`.
  4. Append the live Work Items & Traceability Index back onto the Confluence LDS page and create `/Sites/LD-Production/Initiatives/[LND-XXX]/` subfolders (`01-SME-Inputs` .. `04-Localized-Packages`) in SharePoint.

### Workflow 2: `Lead-Lock Localization Unblocker` (SharePoint List Trigger)
- **Problem Solved:** Automatically prepares localization drafts for the project’s selected target languages the moment an SME signs off an English Lead deliverable.
- **Trigger:** **SharePoint list trigger** (or the Power Automate flow in `docs/sharepoint-tracker/01-sharepoint-lists-blueprint.md`, section 6) — a `Lead EN` item in `L&D Work Items` is set to **`Done`** with `Lead locked` = Yes.
- **Steps:**
  1. Find linked downstream work items (`Type` = `Translation`) whose `Blocked by` contains this item (if none, i.e., an English-only project, exit cleanly).
  2. Fetch the signed-off Confluence English Lead Storyboard + linked Confluence Glossary & DNT Registry.
  3. Run an AI Node loaded with `localize-pack` instructions to generate draft localization tables in Confluence for the item's `Languages` (`[Draft — Ready for ID Review]`).
  4. Transition the translation item from `Blocked` to `To Do` and notify the assigned ID in Teams/Outlook.

### Workflow 3: `Self-Service Stakeholder Training Intake` (Forms / SharePoint List Trigger — Zero Copilot Studio Cost!)
- **Problem Solved:** While Instructional Designers already initialize projects interactively in **Agent 1 (`@init-project`)**, this workflow gives external business stakeholders a zero-touch intake form in Microsoft Forms—plus automatic SharePoint folder provisioning—without buying **Copilot Studio**.
- **Trigger:** New Microsoft Forms submission or a new row in `L&D Initiatives` (status `To Do`).
- **Steps:**
  1. Scaffold the Confluence Initiative Hub under `02 — Training Initiatives/[LND-XXX]`, cross-link the new initiative row, and provision `/Initiatives/[LND-XXX]/01-SME-Inputs..04-Localized-Packages/` folders in SharePoint.
  2. Search Confluence for existing training modules on overlapping topics (flagging potential duplicates automatically!).
  3. Append an initial Triage Brief to the new initiative row's `Notes` (status `To Do`) ready for the assigned ID to open in **Agent 1 (`@grill-discovery`)**.

---

## Re-Evaluating Paid Microsoft Add-Ons Later

| Paid Add-On | Keep Skipping Unless... |
| :--- | :--- |
| **Copilot Cowork** | Workshop volume exceeds ~20 new decks/month **and** manual 5-minute M365 Copilot `Create presentation from file` runs become a measurable bottleneck. |
| **Copilot Studio** | You decide to ship **learner-facing AI Role-Play / Performance Support Coaches inside Microsoft Teams** for thousands of employees (a learner product, separate from your L&D authoring spine). |
