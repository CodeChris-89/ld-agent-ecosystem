# Do We Need Jira? A First-Principles Check

**Question (2026-11-30):** Langdock can only update Jira issues, not create them, and we have no Jira admin rights. Before building workarounds, do we need Jira at all for this kit?

**Tools we have:** Langdock, Confluence, Jira (no admin), Microsoft 365 (SharePoint, Lists, Planner, Excel, Teams, Outlook, Power Automate standard connectors). No n8n, Zapier or Make.

---

## 1. What job does Jira do in the kit?

Reading the skills and agents (`to-jira-tickets`, `ld-status-and-handoff`, `init-project`, `localize-pack`, Agents 1–4), Jira does eight jobs:

| # | Job | Who needs it | How it works today |
| :--- | :--- | :--- | :--- |
| J1 | **Break the spec into work items**: one per e-learning slice, plus translation items | Agent 2, IDs | Epic + one Story per `DEL-*` or learner task |
| J2 | **Hold a self-contained brief per item**, so a fresh agent session can start from the item alone | Agent 3, Agent 4 | Story description with links to the spec, glossary, storyboard, acceptance criteria |
| J3 | **Track status**: ready, building, in review, signed off, published | IDs, lead | Statuses `Refined` → `In Progress` → `In Review` → `Done` |
| J4 | **Gate translations** until the English version is signed off | Agent 4, IDs | Translation Story `Blocked` until English Story is `Done` + `lead-locked` (a person or agent unblocks it; Jira does not do it automatically) |
| J5 | **Show who does what and by when** | IDs, lead | Assignee, due date |
| J6 | **Give an overview** across all trainings, and feed status reports | Lead, sponsors | Board, JQL search, `ld-status-and-handoff` Mode B |
| J7 | **Trace** spec → item → finished asset | Everyone | Jira keys in section 8 of the Confluence spec |
| J8 | **Keep a handoff log** between sessions and people | Agents, IDs | Comments on the Story |

Two observations:

- **J2 already lives mostly in Confluence.** Every slice gets its own Confluence storyboard page, and the brief is mostly links to Confluence pages. The tracker item only needs to point to that page.
- **None of J1–J8 needs anything only Jira can do.** No sprints, no velocity, no developer integrations, no automatic workflow rules (we cannot build those anyway). What we use is a list of items with a status, an owner, a few labels, a link and comments.

The one thing that could make Jira necessary is **not technical**: whether people outside our L&D team (managers, a PMO, other teams) expect to see our work in Jira, or whether the company requires Jira for tracking. **That is the deciding question.**

---

## 2. Which tool can do these jobs?

The key constraint is J1: the agents must be able to **create** items. From Langdock's Integration Directory ([source](https://docs.langdock.com/en/using-langdock/integrations/integration-directory.md)):

- **Planner:** "Browse plans, track task statuses, and add or update tasks." → can create.
- **Confluence:** "Search content, read pages and comments, and create or update pages." → can create.
- **SharePoint:** "Search documents, read page content, manage lists, and upload files." → "manage lists" may or may not include adding list items; **needs a test**.
- **Excel:** "manage tables, update cells" → can add rows to a table in an existing workbook.
- **Jira:** says "create or update tickets", but in our setup only update works.

| Job | Jira (as today) | Microsoft Planner | SharePoint list (Microsoft Lists) | Confluence only |
| :--- | :--- | :--- | :--- | :--- |
| J1 Create items from spec | ❌ Agent cannot create (CSV import by hand) | ✅ Agent adds tasks | ❓ Needs test; otherwise paste rows from Excel | ✅ Agent creates pages |
| J2 Brief per item | ✅ | ✅ Notes + link to storyboard page | ✅ Columns + link | ✅ The storyboard page is the item |
| J3 Status | ✅ Fixed statuses | ✅ One bucket per status (board view) | ✅ Status column, board view | ⚠️ Status in a page-properties table; no board |
| J4 Translation gate | ⚠️ Manual unblock | ⚠️ Manual (agent checks); dependencies only in Planner Premium | ✅ Can be automatic with a free Power Automate flow (SharePoint connector is Standard) | ⚠️ Manual |
| J5 Owner and due date | ✅ | ✅ Assignee, due date, Teams/Outlook reminders | ✅ Person and date columns, alerts | ⚠️ Only @mentions and Confluence tasks |
| J6 Overview and reports | ✅ | ⚠️ Per plan; fine for one team | ✅ Views, filters, export to Excel/Power BI | ⚠️ Page Properties Report table |
| J7 Traceability | ✅ | ✅ Link to spec and storyboard | ✅ | ✅ Native page tree |
| J8 Handoff log | ✅ Comments | ⚠️ Use task notes (Planner comments are limited) | ⚠️ Comments on items, or a notes column | ✅ Page comments |
| Extra licences or admin | None | None (included in M365) | None | None |

*(Planner and Lists capabilities are from general product knowledge; check the Planner comments and dependency features on our tenant.)*

---

## 3. Recommendation

**If nobody outside the L&D team needs our work in Jira, switch the tracker to Microsoft Planner** and keep everything else as it is.

- It solves the root problem: Langdock can create and update Planner tasks, so `to-jira-tickets` can create the backlog itself again, still with the two-step "preview, then confirm" protocol.
- It is already in M365, needs no admin and no extra licence, and gives the team a board with owners, due dates and Teams notifications.
- Map our flow to buckets: `Refined` (ready to build), `In Progress`, `In Review`, `Blocked`, `Done`. One plan per training (or one plan for the team with a label per training). Labels for modality and language. The task notes hold the short brief and the link to the Confluence storyboard page.
- The translation gate stays as it is today: the agent checks and moves the translation task when the English one is done and locked.

**Choose a SharePoint list instead** if we want richer fields (path, learner task, seat time, lead-locked) and an automatic translation unblock with a free Power Automate flow. First test whether Langdock's SharePoint integration can add list items. If it cannot, the agent creates the rows in an Excel table and the ID pastes them in, which is still one manual step.

**Keep Jira** only if the company or stakeholders expect it. Then use the CSV import from PR #3 for creation and let the agents update issues.

**Confluence alone** is possible (each storyboard page is the item, a Page Properties Report on the spec page is the tracker), but it has no board, owners or reminders, so it fits a solo ID better than a team.

---

## 4. What changes if we switch to Planner

- Rename `to-jira-tickets` to something like `to-work-items`, and replace "Jira Story" with "Planner task" across skills and agents. The breakdown logic (vertical slices, 15-minute cap, translation items, two-step commit) stays.
- `ld-status-and-handoff` reads Planner and writes handoff notes into the task notes or the Confluence storyboard page.
- The `LND-XXX` keys used in Confluence page titles need a replacement ID, for example `LND-2026-01` set by the agent at intake.
- `docs/jira-setup/` becomes a Planner setup guide.

## 5. Next step

Answer one question: **does anyone outside the L&D team need to see this work in Jira?** If no, test that a Langdock agent can create a Planner task in a test plan (5 minutes), then plan the switch.
