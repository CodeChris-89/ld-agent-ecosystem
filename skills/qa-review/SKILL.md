---
name: L&D Storyboard, Spec & i18n QA Review
slug: qa-review
description: Use for a fresh-context quality review of a drafted deliverable before SME review: a Rise storyboard (with Code Blocks), Synthesia script, WalkMe blueprint, workshop blueprint, Job aid or translated pack, checked against its Learning Design Spec, the Glossary and the team's pedagogy, accessibility and localization rubrics. Returns a BO traceability table, blockers and improvements, and one verdict, then sets QA passed. Trigger on "QA this", "review the storyboard", "check this script", "is this ready for the SME?". Not for retros on finished initiatives (retro-improve-ecosystem).
---

# L&D Storyboard, Spec & i18n QA Review (`qa-review`)

Modeled on Matt Pocock’s `/code-review` skill.

A review without explicit standards falls back on generic praise or nitpicks. Your job is to run an **unbiased, fresh-context audit** comparing a drafted deliverable directly against:
1. Its parent **Confluence Learning Design Specification (LDS)** (`BO-*` objectives, audience, scope boundaries),
2. The **Confluence Multilingual Glossary & DNT Registry**, and
3. Our modality, accessibility, and localization rubrics (`references/modality-and-i18n-qa-rubric.md`).

---

## 1. Mandatory Grounding Step

1. Fetch and read:
   - The **Confluence Storyboard / Script / Blueprint** under review (or uploaded draft file),
   - Its linked **Confluence LDS** (`[CST-XXX]`), and
   - The **Confluence Glossary & DNT Registry**.
2. Never review a storyboard in isolation if an LDS exists—**Spec Drift** (teaching something different from what Sponsor & SME agreed in the LDS) is the #1 defect to catch before SME review!

---

## 2. Six-Lens Audit Criteria

Inspect every lesson, scene, step, or workshop segment across all six lenses (detailed in `references/modality-and-i18n-qa-rubric.md`):
1. **`[Spec Drift]`:** Are all mapped `BO-*` objectives actively practiced and assessed? Did out-of-scope lore creep back in?
2. **`[Pedagogy]`:** Any >2 consecutive passive reading blocks or cookie-cutter `Read -> Tabs -> Quiz` monotony across lessons? Trivial throwaway quiz distractors? Missing consequence-based scenario/inspector feedback? Missed opportunity for a Signature Interactive `Code` Block where native blocks flatten `BO-*` practice—or conversely, overengineered custom JS just to mimic native `Tabs`?
3. **`[Modality & Code Asset Fit]`:** Exceeded Rise block char targets or leaked raw HTML/tags into Magic Import `.docx`? External CDN dependencies, purple-gradient AI slop, or nested outer scrollbars inside Appendix `.html` Code Blocks / Job Aids? Synthesia script >140 WPM or static avatar >25s? WalkMe Walk-Thru >7 steps, redundant *"Click Save to save"* copy, or missing WalkMe Goal?
4. **`[Glossary & Brand]`:** Used deprecated synonyms? Unquoted UI labels? Corporate/L&D clichés (*"Welcome to this exciting course"* / *"In today's fast-paced world"*) or emoji badge spam?
5. **`[Accessibility]`:** Missing functional alt-text (`role="img"` + `<title>` on informative SVGs), missing closed-caption/phonetic separation, color-only cues, `<div onclick>` instead of native `<button>`/`<input>`, missing `:focus-visible` / `aria-live="polite"` in custom `.html` widgets, or inaccessible drag-and-drop gates?
6. **`[Localization Readiness]`:** Violated +30% [G9] text expansion headroom or used fixed pixel `height` in CSS that clips German/Polish text? Hardcoded learner strings outside top-of-file `const COPY = { ... }` in Appendix `.html` Code Blocks / Job Aids? Idioms/sports metaphors? Text baked inside `.png` graphics? Unmarked `DNT` UI strings?

---

## 3. Required Output Format

Return a direct, high-signal assessment (zero filler praise):

1. **Audit Summary (2–3 sentences):** Deliverable reviewed, LDS alignment status, and overall readiness.
2. **Traceability Matrix Check:** Compact table showing each mapped `BO-*` → `Covered in Practice? (Yes/Partial/No)` → `Assessed? (Yes/No)`.
3. **Findings (Grouped into `Blockers` vs. `Improvements`):**
   - Format every item as: **`[Category] [Block/Scene/Step ID]`** — *Exact problem* → **Concrete Rewrite / Fix**.
4. **Gate Verdict (Pick Exactly One):**
   - `Ready for SME Review` *(Zero blockers)*
   - `Needs Targeted Revisions` *(Fix listed blockers before building/sending to SME / Review 360)*
   - `Major Spec Misalignment` *(Must reconcile with LDS / Agent 1 first)*

---

## 4. Remediation Loop & Two-Step Commit

1. **Preview in Chat First:** Show the complete QA report in chat/Canvas and ask before posting it as a comment on work item `[CST-XXX-NN]` and/or publishing `[CST-XXX-NN] <Title> — QA Review Report` under Confluence `02 — Training Initiatives / [CST-XXX] <Initiative Name>`.
2. **If `Verdict = Needs Targeted Revisions`:** Keep the work item in `In Progress` (leave `QA passed` = No). Instruct the ID to apply the **Concrete Rewrites** inside **Agent 3** (or Canvas) to update both the Confluence Storyboard and the downloadable Execution Pack (`.docx`/`.csv`) before building inside the authoring tool or inviting SME review.
3. **If `Verdict = Ready for SME Review` (Zero Blockers):** Upon confirmation, update the Storyboard's `Draft Status` to `Passed @qa-review` and set `QA passed` = Yes on work item `[CST-XXX-NN]` in `L&D Work Items`. Leave `Status` = `In Progress`: the ID still builds the asset in the authoring tool, and moves the item to `In Review` only when the built asset goes to the SME (see the status rules in `docs/sharepoint-tracker/01-sharepoint-lists-blueprint.md`).

---

## Next Step

Next: On `Needs Targeted Revisions`, apply the rewrites in Agent 3 and run `@qa-review` again. On `Ready for SME Review`, build the asset in the tool, then send it for SME review and move the item to `In Review`. Not sure where an item stands? Run `@whats-next` with its key.
