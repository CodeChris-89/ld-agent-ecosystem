---
name: L&D Session Handoff & Status Report
slug: ld-status-and-handoff
description: Use to write a handoff note when pausing or passing on work ("wrap up", "handoff", "save where we are for tomorrow"), appended to the work item's Handoff notes or the initiative's Notes, or to write a sponsor-ready status update for an initiative from the SharePoint lists (L&D Initiatives, L&D Work Items) and Confluence ("status update", "weekly report", "how is CST-XXX doing?"). For the single next step on one item, use whats-next instead.
---

# L&D Session Handoff & Status Report (`ld-status-and-handoff`)

Combines Matt Pocock’s `/handoff` skill (preserving state cleanly across stateless agent sessions and teammates) with executive-ready L&D portfolio status reporting.

---

## Mode A: Session Handoff (`/handoff` Equivalent — Available in All 4 Agents)

Activate Mode A inside **Agent 1, Agent 2, Agent 3, or Agent 4** whenever an Instructional Designer pauses an incomplete discovery, backlog, authoring, or QA/localization session, switches tasks, or hands a deliverable to a peer/builder.

### Required Handoff Output Structure
1. **Canonical Pointers:** Work item key (`CST-XXX-NN`), or the initiative key (`CST-XXX`) before work items exist, + list item link, Confluence LDS URL, Confluence Storyboard/Draft URL (if started), SharePoint folder.
2. **Settled in This Session:** Bullet list of concrete decisions made, sections drafted, or SME inputs integrated (so the next session never re-asks them).
3. **Current State vs. Definition of Done:** What is complete vs. what remains unfinished.
4. **Open Blockers / Pending Human Actions:** Specific questions waiting on SME, Sponsor, Staging UI, or Legal (`[Owner] — [Question/Action]`).
5. **Exact Next-Session Starter Prompt:** A copy-paste 2–3 sentence prompt the next ID (or yourself tomorrow) can paste into Agent 1, 2, 3, or 4 to resume cleanly from Confluence and the SharePoint lists with zero lost context.

*Two-Step Commit:* Show the handoff note in chat first and ask *"Append this handoff to `<key>`?"* before writing to the list. For a work item (`CST-XXX-NN`) append it to `Handoff notes` in `L&D Work Items`. For initiative-level work with no work item yet (intake, discovery, spec), append it to the initiative's `Notes` in `L&D Initiatives`, which has no `Handoff notes` column. Append; never overwrite earlier notes.

---

## Mode B: Stakeholder / Weekly L&D Status Update (Primary Owner: Agent 2)

Activate Mode B when asked for a progress update, sprint summary, or sponsor report on an initiative (`CST-XXX`).

### Grounding & Formatting Rules
1. Read the initiative row in `L&D Initiatives` and its rows in `L&D Work Items` (`Status`, `Blocked by`, `Needs SME input`, `QA passed`, `Lead locked`, `Published`) and check **Confluence** spec/storyboard status first—never guess status from memory.
   - A work item in `Done` means signed off (English Lead items also have `Lead locked` = Yes); the initiative's `Done` means everything is published. If a translation item is still `Blocked` although its English Lead work item is `Done` + `Lead locked`, list it under *Blockers & Decisions* and offer to move it to `To Do` (the optional Power Automate flow usually does this; if it did not, the flow may be off).
2. Format in **under 220 words** using four crisp sections:
   - **Overall Health:** `On Track` | `At Risk` | `Blocked` — 1-sentence executive summary tied to launch date.
   - **Completed This Period:** Bullet list (1 line per deliverable, referencing `DEL-*` / work item key).
   - **In Flight Next:** Bullet list of active build, SME review, or localization items.
   - **Blockers & Decisions Needed from Stakeholders:** `[Owner] — [Decision/Input Needed] — [Impact if delayed past YYYY-MM-DD]`. Write `"None"` if clear.
3. Keep language plain and outcome-focused (avoid internal L&D jargon like *XLIFF*, *Bloom's taxonomy*, or *SCORM wrapper* when writing for business sponsors).

---

## Next Step

Next: After a handoff, the next session pastes the starter prompt into the agent it names. After a status update, chase the owners listed under *Blockers & Decisions*. Not sure where an item stands? Run `@whats-next` with its key.
