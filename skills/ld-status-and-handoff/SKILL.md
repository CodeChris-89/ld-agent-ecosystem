---
name: L&D Session Handoff & Status Report
slug: ld-status-and-handoff
description: Use when wrapping up a work session for another colleague or future chat ("handoff"), logging progress and open blockers on a Jira ticket, or generating a weekly L&D stakeholder status update from Jira and Confluence.
---

# L&D Session Handoff & Status Report (`ld-status-and-handoff`)

Combines Matt Pocock’s `/handoff` skill (preserving state cleanly across stateless agent sessions and teammates) with executive-ready L&D portfolio status reporting.

---

## Mode A: Session Handoff (`/handoff` Equivalent — Available in All 4 Agents)

Activate Mode A inside **Agent 1, Agent 2, Agent 3, or Agent 4** whenever an Instructional Designer pauses an incomplete discovery, backlog, authoring, or QA/localization session, switches tasks, or hands a deliverable to a peer/builder.

### Required Handoff Output Structure
1. **Canonical Pointers:** Jira Key + URL, Confluence LDS URL, Confluence Storyboard/Draft URL (if started), SharePoint folder.
2. **Settled in This Session:** Bullet list of concrete decisions made, sections drafted, or SME inputs integrated (so the next session never re-asks them).
3. **Current State vs. Definition of Done:** What is complete vs. what remains unfinished.
4. **Open Blockers / Pending Human Actions:** Specific questions waiting on SME, Sponsor, Staging UI, or Legal (`[Owner] — [Question/Action]`).
5. **Exact Next-Session Starter Prompt:** A copy-paste 2–3 sentence prompt the next ID (or yourself tomorrow) can paste into Agent 1, 2, 3, or 4 to resume cleanly from Confluence/Jira with zero lost context.

*Two-Step Commit:* Show the handoff note in chat first and ask *"Post this handoff as a comment on `<JIRA-KEY>`?"* before writing to Jira.

---

## Mode B: Stakeholder / Weekly L&D Status Update (Primary Owner: Agent 2)

Activate Mode B when asked for a progress update, sprint summary, or sponsor report on an initiative or Epic (`[LND-XXX]`).

### Grounding & Formatting Rules
1. Query live **Jira** issues under the Epic (statuses, blockers, labels) and check **Confluence** spec/storyboard status first—never guess status from memory.
   - A Story in `Done` means signed off (English Lead Stories also carry `lead-locked`); the Epic's `Done` means everything is published. If a Localization Story is still `Blocked` although its English Lead Story is `Done` + `lead-locked`, list it under *Blockers & Decisions* and offer to move it to `To Do`.
2. Format in **under 220 words** using four crisp sections:
   - **Overall Health:** `On Track` | `At Risk` | `Blocked` — 1-sentence executive summary tied to launch date.
   - **Completed This Period:** Bullet list (1 line per deliverable, referencing `DEL-*` / Jira Key).
   - **In Flight Next:** Bullet list of active build, SME review, or localization items.
   - **Blockers & Decisions Needed from Stakeholders:** `[Owner] — [Decision/Input Needed] — [Impact if delayed past YYYY-MM-DD]`. Write `"None"` if clear.
3. Keep language plain and outcome-focused (avoid internal L&D jargon like *XLIFF*, *Bloom's taxonomy*, or *SCORM wrapper* when writing for business sponsors).
