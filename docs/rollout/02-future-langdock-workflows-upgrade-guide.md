# Future Upgrade Guide: Adding Langdock Workflows (Phase 2 Automation)

Right now, your ecosystem operates with **zero Langdock Workflows** using our **Two-Step Chat Commit Protocol**. Because every Skill already uses deterministic Confluence titles, standardized Jira labels (`modality:*`, `lang:*`), and structured Markdown schemas, upgrading when Langdock Workflows become available requires **zero redesign of your Skills or Confluence templates**.

> **Golden Rule:** Keep creative, pedagogical, and judgment-heavy tasks (`grill-discovery`, `to-learning-spec`, `implement-*`, `qa-review`) inside **interactive Agent + Skill chats**. Promote **only** repetitive multi-system plumbing into **Langdock Workflows**!

---

## Top 3 High-ROI Workflows to Build When Unlocked

### Workflow 1: `Publish Jira Backlog from Approved LDS` (Attached to Agent 2 on `Needs approval`)
- **Problem Solved:** Eliminates slow sequential chat tool calls when creating an Epic + 6 Stories + 12 Sub-tasks + 8 `blocks` issue links.
- **Prerequisite:** A Jira connection that can **create** issues. The standard Langdock Jira integration can only update them, so until then this step stays a manual CSV import (see `skills/to-jira-tickets/references/jira-csv-import-guide.md`).
- **Trigger:** Agent-callable Workflow attached to **Agent 2 (`L&D Delivery & Backlog Lead`)** configured to **`Needs approval`**.
- **Steps:**
  1. Receive structured JSON array of approved tickets & links from `to-jira-tickets`.
  2. Create Parent Epic (if new) and batch-create English Lead + selected per-project Localization Stories in Jira `LND`.
  3. Create `blocks / is blocked by` links deterministically.
  4. Append the live Jira Deliverable Table back onto the Confluence LDS page and create `/Sites/LD-Production/Initiatives/[LND-XXX]/` subfolders (`01-SME-Inputs` .. `04-Localized-Packages`) in SharePoint.

### Workflow 2: `Lead-Lock Localization Unblocker` (Jira Integration Trigger)
- **Problem Solved:** Automatically prepares localization drafts for the project’s selected target languages the moment an SME signs off an English Lead deliverable.
- **Trigger:** **Jira Integration Trigger** — Story with label `lang:lead-en` transitions to **`Done`** with label `lead-locked`.
- **Steps:**
  1. Find linked downstream Jira Stories (`modality:localization`) blocked by this Story (if none—i.e., `i18n:none` English-only project—exit cleanly).
  2. Fetch the signed-off Confluence English Lead Storyboard + linked Confluence Glossary & DNT Registry.
  3. Run an AI Node loaded with `localize-pack` instructions to generate draft localization tables in Confluence for the ticket’s `lang:*` target locales (`[Draft — Ready for ID Review]`).
  4. Transition the Jira Localization Story from `Blocked` to `To Do` and notify the assigned ID in Teams/Outlook.

### Workflow 3: `Self-Service Stakeholder Training Intake` (Forms / Jira Trigger — Zero Copilot Studio Cost!)
- **Problem Solved:** While Instructional Designers already initialize projects interactively in **Agent 1 (`@init-project`)**, this workflow gives external business stakeholders a zero-touch intake form in Microsoft Forms or Jira Service Management—plus automatic SharePoint folder provisioning—without buying **Copilot Studio**.
- **Trigger:** New Microsoft Forms submission or external stakeholder Jira Epic created (status `To Do`).
- **Steps:**
  1. Scaffold the Confluence Initiative Hub under `02 — Training Initiatives/[LND-XXX]`, cross-link the new Jira Epic, and provision `/Initiatives/[LND-XXX]/01-SME-Inputs..04-Localized-Packages/` folders in SharePoint.
  2. Search Confluence for existing training modules on overlapping topics (flagging potential duplicates automatically!).
  3. Post an initial Triage Brief comment on the new Jira Epic (status `To Do`) ready for the assigned ID to open in **Agent 1 (`@grill-discovery`)**.

---

## Re-Evaluating Paid Microsoft Add-Ons Later

| Paid Add-On | Keep Skipping Unless... |
| :--- | :--- |
| **Copilot Cowork** | Workshop volume exceeds ~20 new decks/month **and** manual 5-minute M365 Copilot `Create presentation from file` runs become a measurable bottleneck. |
| **Copilot Studio** | You decide to ship **learner-facing AI Role-Play / Performance Support Coaches inside Microsoft Teams** for thousands of employees (a learner product, separate from your L&D authoring spine). |
