---
name: L&D Storyboard, Spec & i18n QA Review
slug: qa-review
description: Use when reviewing, auditing, or QA-checking a storyboard, Synthesia script, WalkMe blueprint, Workshop run-of-show, or translated module against its Confluence Learning Design Spec, pedagogical standards, glossary, accessibility, and localization rules.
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
   - Its linked **Confluence LDS** (`[LND-XXX]`), and
   - The **Confluence Glossary & DNT Registry**.
2. Never review a storyboard in isolation if an LDS exists—**Spec Drift** (teaching something different from what Sponsor & SME agreed in the LDS) is the #1 defect to catch before SME review!

---

## 2. Six-Lens Audit Criteria

Inspect every lesson, scene, step, or workshop segment across all six lenses (detailed in `references/modality-and-i18n-qa-rubric.md`):
1. **`[Spec Drift]`:** Are all mapped `BO-*` objectives actively practiced and assessed? Did out-of-scope lore creep back in?
2. **`[Pedagogy]`:** Any >3 consecutive passive reading screens? Trivial throwaway quiz distractors? Missing consequence-based scenario feedback? Lecture-heavy workshop segments violating the 10-minute VILT interaction rule?
3. **`[Modality Fit]`:** Exceeded Rise block char targets? Synthesia script >140 WPM or static avatar >25s? WalkMe Walk-Thru >7 steps, redundant *"Click Save to save"* copy, or missing WalkMe Goal?
4. **`[Glossary & Brand]`:** Used deprecated synonyms? Unquoted UI labels? Corporate/L&D clichés (*"Welcome to this exciting course"* / *"In today's fast-paced world"*)?
5. **`[Accessibility]`:** Missing functional alt-text, missing closed-caption/phonetic separation, color-only cues, or inaccessible drag-and-drop gates?
6. **`[Localization Readiness]`:** Violated +30% text expansion headroom on headers/buttons/balloons? Idioms/sports metaphors? Text baked inside `.png` graphics? Unmarked `DNT` UI strings?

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

1. **Preview in Chat First:** Show the complete QA report in chat/Canvas and ask before posting it as a comment on Jira Story `[LND-YYY]` and/or publishing `[LND-YYY] <Title> — QA Review Report` under Confluence `02 — Training Initiatives / [LND-XXX] <Initiative Name>`.
2. **If `Verdict = Needs Targeted Revisions`:** Keep the Jira Story in `4. In Authoring` (do **not** add `qa-passed`). Instruct the ID to apply the **Concrete Rewrites** inside **Agent 3** (or Canvas) to update both the Confluence Storyboard and the downloadable Execution Pack (`.docx`/`.csv`) before building inside the authoring tool or inviting SME review.
3. **If `Verdict = Ready for SME Review` (Zero Blockers):** Upon confirmation, update the Storyboard's `Draft Status` to `Passed @qa-review`, add label `qa-passed` to Jira Story `[LND-YYY]`, and transition the Story to `5. QA & SME Review`.
