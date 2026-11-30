# Automating Jira Issue Creation: Options

**Problem (2026-11-30):** In our Langdock setup, the Jira integration can update Epics and Stories but cannot create them. The `to-jira-tickets` skill needs to create one Epic per training, one English Story per e-learning (status `Refined`), translation Stories (status `Blocked`), and `is blocked by` links between them.

This note compares other ways to create these issues automatically. The kit's design is being adapted to the "update only" limit separately (CSV import, PR #3); this note is about the routes around it.

**Tools we have (2026-11-30):** Langdock, Confluence, Jira and the Microsoft 365 suite (SharePoint, Lists, Power Automate, Excel, Teams). There is **no n8n, Zapier or Make**. We have **no admin rights in Jira**, so we cannot build Jira Automation rules or change Jira settings ourselves; options that need that are marked "needs a Jira admin".

---

## Recommendation in short

1. **First, check why creation is blocked (about 15 minutes).** Langdock's own Integration Directory says the Jira integration can "create or update tickets". So the limit is probably a setting, not the product: a Langdock admin may have switched the create action off, the Jira account behind the connection may lack the *Create work items* permission in project `LND`, or a required field on the Epic/Story screen may make the create call fail. If one of these is the cause, fixing it needs no new tooling.
2. **For the pilot, use one-step bulk create from a Confluence table or CSV (Option D).** No admin is needed. The agent produces the table, a person creates the issues in one step, and the agent then updates them (status, labels, links).
3. **To automate it inside M365, use a SharePoint list as a queue with a Power Automate flow (Option H).** Agent 2 (or the ID) adds one row per Story to a SharePoint list. A Power Automate flow creates each Jira issue, moves it to `Refined` or `Blocked`, and writes the Jira key back to the row. This stays in tools we already have, but the Jira connector is a **Premium** connector, so the flow owner needs a Power Automate Premium licence, and IT must allow the Jira connector.
4. **If a Jira or Atlassian admin will help later:** a Jira Automation rule (Option A) or the Atlassian Rovo MCP server in Langdock (Option B) are the cleanest long-term routes.

---

## Comparison

| Option | Effort to set up | Who must approve or build it | Extra cost | Fit for our team |
| :--- | :--- | :--- | :--- | :--- |
| **0. Fix the existing Langdock Jira create action** | Very low | Langdock admin; Jira admin if a permission is missing | None | Best, if it works |
| **D. Bulk create from Confluence table or CSV import** | None | Nobody (normal user rights) | None | Good now; one manual step per training |
| **H. SharePoint list + Power Automate (Jira connector)** | Medium (one flow, no code) | IT (allow the Premium Jira connector), a Jira account with create rights | Power Automate Premium licence for the flow owner | Good: stays in M365, no code |
| **A. Jira Automation, triggered by an Epic update** | Low to medium (one rule) | **Needs a Jira admin** | Uses Automation steps (see below) | Good, but we cannot build it ourselves |
| **B. Atlassian Rovo MCP server in Langdock** | Low | **Needs an Atlassian org admin**, Langdock admin | None found for the Jira tools; check plan | Good once set up |
| **C. Langdock custom integration (Jira REST API)** | Medium (small JavaScript) | Langdock admin, someone who can write JS, Jira API token | None | Medium: needs one technical person |
| **E. Langdock Workflow with HTTP Request node** | Medium | Langdock admin, Jira API token | Depends on Langdock plan | Medium |
| **F. n8n, Zapier or Make** | – | – | – | **Not available** |
| **G. Script run by a developer** | Medium | Developer, Jira API token | None | Low: depends on one person |

---

## Option details

### 0. Fix the existing Langdock Jira create action

- Langdock's Integration Directory describes the Jira integration as able to "search issues, check statuses, read comments, and create or update tickets" ([source](https://docs.langdock.com/en/using-langdock/integrations/integration-directory.md)). We could not see the exact list of actions in the public docs.
- Things to check, in order:
  1. In Langdock, open the Jira integration in the workspace settings and see whether a create action exists and is enabled, and whether it is enabled on Agent 1 and Agent 2.
  2. In Jira, check that the account used for the Langdock connection has *Create work items* (and *Link work items*) in project `LND`.
  3. Try creating one test Story by hand with only Summary and Issue type. If that fails in Langdock with a field error, a required field (for example a custom field) is missing from the call.
- If the action exists but is locked by policy, ask why. The answer decides between Options A and B.

### H. SharePoint list + Power Automate (recommended way to automate in M365)

**Idea:** a SharePoint list is the hand-off point between Langdock and Jira. Langdock (or a person) writes rows; Power Automate turns each row into a Jira issue.

1. Create a SharePoint list `LND Backlog Queue` with columns: `Epic key`, `Summary`, `Issue type` (Epic/Story), `Target status` (`Refined` or `Blocked`), `Labels`, `Description`, `Blocked by (row)`, `Jira key` (empty), `State` (`New` / `Created` / `Error`).
2. After the ID types `create jira tickets`, Agent 2 adds one row per issue. If Langdock's SharePoint integration cannot add list items, Agent 2 produces the same rows as a CSV or Excel table and the ID pastes them into the list (Lists accepts paste from Excel). *(Whether Langdock can write SharePoint list items is not verified; check in the Langdock SharePoint integration.)*
3. A Power Automate flow, triggered by *When an item is created* on that list:
   - *Create a new issue (V3)* in project `LND` (Epic or Story, with parent Epic, summary, labels, description).
   - *Performs an issue transition* to the row's `Target status`. New issues start in the workflow's first status, so this step moves them to `Refined` or `Blocked`.
   - Writes the new Jira key and `State = Created` back to the row. On failure, writes `State = Error` and posts in Teams.
4. Agent 2 reads the list (or searches Jira) to get the new keys, adds the `is blocked by` links by update, and fills section 8 of the Confluence spec.

**What it needs:**
- The Jira connector is **Premium** in Power Automate ([source](https://learn.microsoft.com/en-us/connectors/jira/)), so the flow owner needs a Power Automate Premium (or per-flow) licence. Check whether our M365 tenant already has one.
- IT's data policy (DLP) must allow the Jira connector.
- A Jira connection that can create issues: an API token or OAuth sign-in for a Jira account with *Create work items* in `LND`. Ideally a shared service account, not a personal one.

**Limits to know:**
- The connector has no action for issue links, so links are added afterwards by Langdock's update rights (or by hand).
- Create only supports simple field types (text, number, date). If `LND` has a required field of another type, the create step fails until the field is optional or set in Jira.
- 100 calls per minute per connection, which is plenty for one training at a time.

**Pros:** no code, all in M365, every issue creation is logged in the list and the flow history, and the ID can still review rows before they are picked up (for example, have the flow trigger only when `State` is changed to `Approved`).
**Cons:** Premium licence; one more flow to own; links are a second step.

### A. Jira Automation, triggered by an Epic update (needs a Jira admin)

**Idea:** Langdock keeps doing only what it can do, which is updating. Jira creates the issues itself.

1. A person creates the Epic by hand at intake (one issue per training, which is a small manual step), or Option D creates it.
2. After the spec is approved, Agent 2 shows the preview table as today. On `create jira tickets`, it **updates the Epic**: it writes the story list into a text field (one line per Story, for example `DEL-01 | Rise | Raise a Purchase Request | modality:rise | path:path-01`) and adds the label `backlog-approved`.
3. A Jira Automation rule in project `LND`:
   - Trigger: *Work item updated* or *Field value changed* (label `backlog-approved` added) on an Epic.
   - Advanced branch: *For each* line of the story list (smart value such as `{{issue.<field>.split("\n")}}`).
   - Inside the branch: *Create work item* (Story, parent = trigger Epic, summary and labels from the line), then *Transition work item* to `Refined`.
   - Second branch for translation Stories: create, transition to `Blocked`, then *Link work items* (`is blocked by` the English Story).
   - Finally remove the `backlog-approved` label so the rule cannot run twice.
4. Agent 2 then reads the new keys with search and writes them back to the Confluence spec (section 8), as today.

**Pros:** no code; no new credentials; everything is auditable in Jira's audit log; the rule can be reused by every training.
**Cons:** someone with Jira project admin rights must build and test the rule; parsing a text list with smart values is fiddly to set up once; new issues start in the workflow's first status, so the rule must transition them.

**Cost:** Jira Cloud Automation is moving to usage billing on 3 December 2026. Monthly included steps are 150 per site on Free, 400 per user on Standard, 750 per user on Premium, 1000 per user on Enterprise, pooled across the org. Extra steps cost $0.50 per 1,000 if pay-as-you-go is on ([source](https://support.atlassian.com/cloud-automation/docs/how-is-my-usage-calculated/)). A training with 6 Stories and 2 translation Stories uses roughly a few dozen steps, so this is small, but check with the Jira admin that other rules are not already using the allowance.

**Variant:** Jira Automation also has an *Incoming webhook* trigger. Langdock could call it from a Workflow or custom action with a JSON body. This avoids the text field but needs the webhook URL to be stored as a secret in Langdock. *(Not verified against the current Jira docs; check during setup.)*

### B. Atlassian Rovo MCP server in Langdock

- Atlassian's remote MCP server is generally available. Its Jira tools include `createJiraIssue`, `editJiraIssue`, `transitionJiraIssue`, `createJiraIssueLink`, `createJiraIssueRemoteIssueLink` (for the Confluence link) and `getJiraIssueTypeMetaWithFields` (to find required fields) ([source](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/supported-tools/)). That covers everything `to-jira-tickets` does.
- Langdock can connect remote MCP servers (Streamable HTTP or SSE) with OAuth 2.0 or an API key, up to 60 tools per integration, and each tool can be set to ask for confirmation before it runs ([source](https://docs.langdock.com/en/using-langdock/guides/integrations/mcp/mcp.md)).
- **Approval needed:** Atlassian org admins control which AI client domains may connect and which tool groups are on ([GA announcement](https://community.atlassian.com/forums/Atlassian-Remote-MCP-Server/Announcing-GA-of-the-Atlassian-Rovo-MCP-server/ba-p/3186690)). API-token access needs an admin to enable it. Delete and project-admin tools are off by default, which is what we want.
- **Fit:** the skills need almost no change. Turn on "requires confirmation" for `createJiraIssue` and `createJiraIssueLink` so the existing two-step protocol is enforced by the tool too.
- **Open questions:** whether our Atlassian org admin allows Langdock as a client, and whether our plan has any restriction. The public pages we read did not list a cost for the Jira tools.

### C. Langdock custom integration calling the Jira REST API

- Langdock lets you build your own integration with JavaScript actions (`ld.request`), using an API key or OAuth 2.0; agents and workflows can call these actions ([source](https://docs.langdock.com/en/using-langdock/guides/integrations/create-integrations.md)). Langdock also has an Integration Builder agent that drafts the code.
- One action `createLndBacklog` would take the approved JSON from `to-jira-tickets`, call Jira's create endpoint (single or bulk create, up to 50 issues per call), set statuses with the transitions endpoint, and create links.
- **Pros:** fast, deterministic, one call per training.
- **Cons:** someone has to write and maintain the code; it needs a Jira API token, ideally for a service account, which security may need to approve; Langdock's sandbox does not allow external libraries.

### D. Bulk create from a Confluence table or CSV import

- **Confluence:** Jira Cloud and Confluence Cloud let a user select a table on a Confluence page and create one Jira issue per row. *(This feature exists in Confluence Cloud; check it is available on our site.)* The LDS already has a deliverables table, so the agent can write a "to create" table and the ID creates all Stories in one step. Links back to the page are added automatically.
- **CSV:** the agent writes a CSV (Summary, Issue Type, Parent, Labels, Description). A user with create rights imports it with Jira's CSV importer. The admin-level importer can also map status and links; the user-level importer is simpler.
- After creation, Agent 2 updates the new issues (status, labels, links, description) with the update rights it already has.
- **Pros:** no setup, no new permissions, good enough for a 2-week pilot.
- **Cons:** one manual step per training; status and links may need a second pass by the agent.

### E. Langdock Workflow with an HTTP Request node

- Langdock Workflows have an HTTP Request node (GET/POST/PUT/PATCH/DELETE, JSON body, headers for auth) and an Action node with an optional "Requires confirmation" pause ([HTTP node](https://docs.langdock.com/en/using-langdock/workflows/nodes/http-request-node.md), [Action node](https://docs.langdock.com/en/using-langdock/workflows/nodes/action-node.md)).
- This is the "Workflow 1: Publish Jira Backlog from Approved LDS" already planned in `docs/rollout/02-future-langdock-workflows-upgrade-guide.md`, done with direct REST calls instead of the Jira integration.
- Same token question as Option C, plus Workflows must be available on our Langdock plan.

### F. n8n, Zapier or Make

- Not available in our company. Power Automate (Option H) covers the same job inside M365.

### G. Script run by a developer

- A small Python script reads the preview JSON and calls the Jira REST API.
- Cheapest to build, but it depends on one person running it, so it does not fit a non-developer team.

---

## What stays the same in every option

- The `to-jira-tickets` preview table and the `create jira tickets` confirmation stay. Only the step after confirmation changes.
- Allowed statuses do not change: Stories `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done`; Epics `To Do`, `In Progress`, `In Review`, `Done`. Any option must create issues in the first workflow status and then transition them to `Refined` or `Blocked`.
- Translation Stories still unblock by hand (or by a later rule) when the English Story is `Done` + `lead-locked`.

## Suggested next step

1. Ask the Langdock admin and the Jira admin the three questions in Option 0.
2. Ask IT whether our tenant has Power Automate Premium and whether the Jira connector is allowed. If yes, build Option H.
3. Use Option D (CSV or Confluence table) for the pilot until then.
