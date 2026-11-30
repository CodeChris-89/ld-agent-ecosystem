# Jira CSV Import File (Create by Person, Update by Agent)

The Langdock Jira integration can **read, update, and comment on** existing issues, but it **cannot create** Epics, Stories, or Sub-tasks. So the agents never create issues. Instead:

1. The agent writes a **ready-to-import CSV file** (`[LND-XXX]-jira-import.csv`) with every Story, its labels, description, parent Epic, and `blocks` links.
2. A person imports it once with Jira's built-in **CSV importer** (about 2 minutes).
3. The agent finds the new issues, checks them, and does everything else through **updates**: statuses, missing labels or links, description fixes, comments, and the LDS traceability table.

---

## 1. File Format

One row per issue. UTF-8, comma-separated, every field in double quotes, double quotes inside a field doubled (`""`). Use one `Labels` column per label (Jira's importer treats repeated column names as multiple values).

| Column | Value | Notes |
| :--- | :--- | :--- |
| `Issue Id` | Row number (`1`, `2`, `3` …) | Temporary id that only exists inside this file. Used for links and sub-task parents. |
| `Issue Type` | `Story` or `Sub-task` | Never `Epic`: the Epic already exists (created at intake). |
| `Summary` | e.g. `[DEL-02][Rise] Mastering CPQ Judgment (Lead EN)` | Keep the `[DEL-XX]` prefix: the agent matches imported issues by it. |
| `Parent` | Epic key `LND-XXX` for Stories; the Story's `Issue Id` for Sub-tasks | Map to **Parent** (or **Epic Link** on older company-managed projects). |
| `Description` | The full agent-ready Story description | Markdown as plain text is fine. |
| `Labels` (repeat) | `lang:lead-en`, `modality:rise`, `path:path-01`, `ready-for-agent` … | One label per column. |
| `Blocks` | `Issue Id` of the issue this one blocks (e.g. the Localization Story) | Map to the link type **Blocks**. Leave empty if none. |

**Status is not in the file.** Imported issues land in the workflow's first status. The agent sets the starting status afterwards (English Lead Stories → `Refined`, Localization Stories → `Blocked`).

**Sub-tasks are optional.** By default, put the production steps (draft + execution pack, `@qa-review` + fixes, build + SME sign-off) as a checklist in the Story description, which keeps the import small. Add `Sub-task` rows only if the team tracks those steps as separate issues.

### Example

```csv
"Issue Id","Issue Type","Summary","Parent","Description","Labels","Labels","Labels","Blocks"
"1","Story","[DEL-01][Synthesia] Overview Video (Lead EN)","LND-101","## Context & Canonical Pointers ...","lang:lead-en","modality:synthesia","ready-for-agent","3"
"2","Story","[DEL-02][Rise] Mastering CPQ Judgment (Lead EN)","LND-101","## Context & Canonical Pointers ...","lang:lead-en","modality:rise","ready-for-agent","4"
"3","Story","[DEL-01][Localization] Overview Video (de-DE, pl-PL)","LND-101","## Context & Canonical Pointers ...","modality:localization","lang:de-DE","lang:pl-PL",""
"4","Story","[DEL-02][Localization] Mastering CPQ Judgment (de-DE, pl-PL)","LND-101","## Context & Canonical Pointers ...","modality:localization","lang:de-DE","lang:pl-PL",""
```

*(Pad rows with empty `Labels` cells when a row has fewer labels than the widest row.)*

---

## 2. Import Steps for the Person (give these in chat with the file)

1. Download `[LND-XXX]-jira-import.csv` from the chat.
2. In Jira, open the issue search (**Filters → View all issues**), then **⋯ → Import issues from CSV** (admins can also use **Settings → System → External System Import → CSV**).
3. Choose project `LND`. Map the columns: `Issue Id` → *Issue Id*, `Issue Type` → *Issue Type*, `Summary` → *Summary*, `Parent` → *Parent* (or *Epic Link*), `Description` → *Description*, `Labels` → *Labels*, `Blocks` → *Link "Blocks"*.
4. Run the import and reply in chat: **`imported`**.

If the CSV importer is not available to the person, they create the Stories by hand from the preview table (Summary + labels only is enough); the agent fills in descriptions and links by update afterwards.

---

## 3. What the Agent Does After Import (Updates Only)

1. **Find the new issues:** search Jira for issues under Epic `[LND-XXX]` and match them to `DEL-*` rows by the summary prefix.
2. **Check and repair by update:** compare each issue to the preview. Fix missing labels or description text with `Update issue`. If a `blocks` link is missing and the integration cannot add links, write `Blocked by: LND-YYY` at the top of the description instead, so the gate stays visible.
3. **Set starting statuses:** English Lead Stories → `Refined`; Localization Stories → `Blocked`. Move the Epic to `In Progress` (build phase).
4. **Report:** list the live keys, anything that did not import, and anything the agent could not fix.
5. **Fill the LDS:** after confirmation, populate Section 8 (`Jira Deliverables & Traceability Index`) on the Confluence LDS page with the live keys.

Never ask the person to create an issue that already exists: search first, so re-running the skill does not produce duplicates. If some rows already exist, leave them out of a new import file.
