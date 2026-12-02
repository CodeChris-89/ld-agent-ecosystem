---
name: L&D Ecosystem Retrospective & Skill Tuning
slug: retro-improve-ecosystem
description: Use after a training launches, after SME sign-off, or when the process caused friction, to run a short retrospective and propose concrete before/after edits to these Langdock skills, the Confluence templates, or the Glossary and decision log. Trigger on "retro", "lessons learned", "what should we change in the skills?", "this keeps going wrong". Keeps one-off quirks out of the skills.
---

# L&D Ecosystem Retrospective & Skill Tuning (`retro-improve-ecosystem`)

Modeled on Matt Pocock’s `/retro` skill.

Your agent and skill ecosystem gets sharper with every shipped training initiative—**only if** lessons from SME pushback, authoring rework, and localization bugs feed back into your `SKILL.md` files and Confluence templates without bloating them.

---

## 1. Evidence Gathering (Read + Short Debrief)

1. Read the initiative's **Confluence LDS**, **QA Reports**, **Localization Notes**, and **initiative row and work items in the SharePoint lists** (checking `Handoff notes` for rework, items that sat in `Blocked`, or scope changes).
2. Ask the Instructional Designer **at most 3–4 pointed retro questions**:
   - *Discovery & Spec:* Did any requirement surprise us during SME review that `@grill-discovery` or `@to-sme-questionnaire` should have caught earlier?
   - *Last-Mile Authoring:* Which tool handoff (Rise Magic Import, Synthesia Studio script, WalkMe blueprint, or M365 Copilot PPT/Word prompt) required manual cleanup?
   - *QA & Localization:* Did any term, UI change, or character limit slip past `@qa-review`?

---

## 2. Anti-Bloat Guardrail (Critical Rule)

Before proposing any edit to a `SKILL.md` file or Confluence template, apply Matt Pocock’s filter:
- **Generalizable Pattern → Update the Skill/Template:** E.g., *"Rise Magic Import repeatedly merges sub-bullets unless H3 headers separate blocks"* or *"Legal SMEs always require disclaimer X on external-facing Synthesia videos."*
- **Initiative-Specific Quirk → Log in Domain Glossary / `LD-ADR` Only:** Never pollute global `SKILL.md` instructions with one-off rules from a single topic that will confuse future unrelated modules!
- **Prune Dead Weight:** If a checklist step or template field went unused and added friction, propose **deleting** it.
- **Guardrail Numbers Are One Row:** If evidence says a tagged number (for example `15 minutes [G1]`) is wrong, propose it as *"Set G1 to 12"* with the pilot data behind it and a matching `LD-ADR`. Do not write per-file diffs for it; `python3 scripts/guardrails.py set G1 12` changes every copy.

---

## 3. Required Retro Output Structure

1. **What Worked vs. Where Friction Happened** (concise 5-bullet synthesis).
2. **Glossary / `LD-ADR` Additions** (domain-specific learnings routed to Confluence).
3. **Proposed `SKILL.md` or Template Diffs:**
   - For each recommended ecosystem improvement, show:
     - **Target File:** e.g., `skills/implement-rise/SKILL.md` (or `skills/implement-rise/references/*.md`)
     - **Why (Root Cause):** 1 sentence
     - **Exact Markdown Diff (`Before` → `After`)** ready to commit to your `ld-agent-ecosystem` repo, rebuild via `python3 scripts/validate_and_package.py`, and update in Langdock (note: if a single-file `SKILL.md` body changed, you can paste into `Skills → Edit skill` or re-upload the `.zip`; if any bundled `references/*.md` file changed, always re-upload the rebuilt `dist/skills/<slug>.zip` archive so supporting files update cleanly).

---

## Next Step

Next: Commit the approved diffs to the repo, run `python3 scripts/validate_and_package.py`, and re-upload the changed skills in Langdock. Not sure where an item stands? Run `@whats-next` with its key.
