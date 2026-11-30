# Automating Jira Issue Creation: Options

**Problem (2026-11-30):** In our Langdock setup, the Jira integration can update Epics and Stories but cannot create them. The `to-jira-tickets` skill needs to create one Epic per training, one English Story per e-learning (status `Refined`), translation Stories (status `Blocked`), and `is blocked by` links between them.

This note compares other ways to create these issues automatically. The kit's design is being adapted to the "update only" limit separately; this note is about the routes around it.

---

## Recommendation in short

1. **First, check why creation is blocked (about 15 minutes).** Langdock's own Integration Directory says the Jira integration can "create or update tickets". So the limit is probably a setting, not the product: a Langdock admin may have switched the create action off, the Jira account behind the connection may lack the *Create work items* permission in project `LND`, or a required field on the Epic/Story screen may make the create call fail. If one of these is the cause, fixing it needs no new tooling.
2. **If creation must stay off in Langdock, use Jira Automation triggered by an update (Option A).** Langdock only updates the Epic (for example, adds the label `backlog-approved` and writes the story list into a field). A Jira Automation rule then creates the Stories, sets their status and links them. This uses exactly the permission we already have, runs inside Jira, and needs no code. It needs a Jira project admin to build one rule.
3. **For the pilot, or as a fallback, use one-click bulk create from Confluence or CSV (Option D).** The agent produces the table, a person creates the issues in one step, and the agent then updates them.
4. **Longer term, connect the Atlassian Rovo MCP server to Langdock (Option B)** if the Atlassian org admin approves it. It gives the agents create, link and transition tools directly, and the two-step "preview, then confirm" protocol stays as it is.

---

## Comparison

| Option | Effort to set up | Who must approve or build it | Extra cost | Fit for a non-developer team |
| :--- | :--- | :--- | :--- | :--- |
| **0. Fix the existing Langdock Jira create action** | Very low | Langdock admin, Jira project admin | None | Best, if it works |
| **A. Jira Automation, triggered by an Epic update** | Low to medium (one rule) | Jira project admin | Uses Automation steps (see below) | Good: no code, all in Jira |
| **B. Atlassian Rovo MCP server in Langdock** | Low | Atlassian org admin (allow Langdock), Langdock admin | None found for the Jira tools; check plan | Good once set up |
| **C. Langdock custom integration (Jira REST API)** | Medium (small JavaScript) | Langdock admin, someone who can write JS, Jira API token | None | Medium: needs one technical person to build and maintain |
| **D. Bulk create from Confluence table or CSV import** | None | Nobody (uses normal user rights) | None | Good for low volume; one manual click per training |
| **E. Langdock Workflow with HTTP Request node** | Medium | Langdock admin, Jira API token | Depends on Langdock plan | Medium |
| **F. n8n, Zapier or Make** | Medium | IT/security (new tool, new data flow) | Subscription | Low: another tool to own |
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

### A. Jira Automation, triggered by an Epic update (recommended if 0 fails)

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

- All three have Jira "create issue" actions and can receive a webhook from Langdock.
- They add a new tool, a new subscription and a new place where training data flows, which usually needs IT and data-protection approval. Only worth it if the company already uses one of them.

### G. Script run by a developer

- A small Python script reads the preview JSON and calls the Jira REST API.
- Cheapest to build, but it depends on one person running it, so it does not fit a non-developer team.

---

## What stays the same in every option

- The `to-jira-tickets` preview table and the `create jira tickets` confirmation stay. Only the step after confirmation changes.
- Allowed statuses do not change: Stories `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done`; Epics `To Do`, `In Progress`, `In Review`, `Done`. Any option must create issues in the first workflow status and then transition them to `Refined` or `Blocked`.
- Translation Stories still unblock by hand (or by a later rule) when the English Story is `Done` + `lead-locked`.

## Suggested next step

Ask the Langdock admin and the Jira admin the three questions in Option 0. Their answers decide between Option 0 (fix a setting), Option A (Jira Automation), and Option B (Rovo MCP). Use Option D for the pilot until then.
