---
name: Pedagogy, Modality & Brand Standards
slug: pedagogy-and-brand-voice
description: Team standards for instructional design, modality choice, seat time, tone of voice, accessibility and localization-safe writing. Use whenever writing or reviewing learning objectives, choosing a modality or lesson blueprint, sizing a training (15-minute e-learning ceiling [G1], one learner task per e-learning, Learning Paths), writing learner-facing copy, or checking accessibility and translation readiness. Other skills point to its rules, so load it alongside any spec, storyboard, script or QA work.
---

# Pedagogy, Modality & Brand Standards

Numbers followed by a guardrail ID in square brackets (G1 to G14) are guardrails. The full table, with the reason for each value, is in `references/guardrails.md`. If the Confluence `00 — L&D Ecosystem Config Index` has a **Guardrails** table, its values win over the numbers below.

You are enforcing our L&D team's non-negotiable standards for **instructional rigor**, **modality selection**, **learner-facing tone of voice**, **accessibility**, and **localization-safe authoring**. Apply these rules automatically whenever scoping specs, writing storyboards/scripts, or reviewing drafts.

---

## 1. Evidence-Based Instructional Design Rules (Action Mapping)

1. **Behavior Over Information Dumps:** Training exists to change observable on-the-job behavior, never to "cover slides" or recite policy pages. If a learner can look up reference data in 10 seconds at the moment of need, put it in **WalkMe** or a standalone **Interactive / Printable Job Aid (Modality `Job aid`)**, not in memorization quizzes.
2. **Observable Learning Objectives (`BO-*`):**
   - Every objective must follow: **Condition + Active Bloom's Verb + Observable Action + Real-World Criterion**.
   - **Forbidden passive verbs:** *understand, know, learn about, appreciate, become familiar with, be aware of*.
   - **Preferred active verbs:** *diagnose, configure, classify, route, escalate, validate, negotiate, resolve*.
3. **Practice Mirrors Reality & Format Diversity (Ban Cookie-Cutter Courses):**
   - At least **40% of learner seat time** [G11] in Rise (and **50%** [G12] in Workshops, see rule 5) must involve active decision-making, redline inspection, trade-off exploration, scenario judgment, or hands-on practice—never >3 consecutive screens of passive reading.
   - Distractors in multiple-choice and branching scenarios must represent **plausible real-world mistakes** surfaced by SMEs—never silly or obviously wrong throwaway options.
   - **Select Intentional Pedagogical Lesson Blueprints (Never Default to `"Read -> Tabs -> Quiz"`):** Match every Rise lesson or Workshop segment to the cognitive challenge:
     1. **Challenge-First (*Diagnostic Test-First*):** Drop experienced learners directly into a realistic workplace triage/decision case *first*, then unpack only the rules where mistakes occur.
     2. **Worked Example → Faded Practice → Independent Sim:** Walk through an expert redlining a real quote/email/prompt, ask the learner to spot the missing flaw in Case 2, then run an unassisted Case 3.
     3. **Contrastive Cases (*Side-by-Side Comparison*):** Place a weak vs. strong real-world artifact side by side so learners deduce the governing quality criteria before seeing the rule.
     4. **Micro-Reference + Rapid Triage Drill:** Pair a compact interactive decision router with 3–4 rapid-fire 30-second workplace edge cases.
     5. **Live Case Clinic & Coaching Simulation (*Workshop*):** Pre-read context asynchronously, then spend live time on multi-role case clinics, live rubrics, and takeaway Job Aids.
4. **The "Signature Interaction" Balance (Native Rise Blocks vs. Custom HTML Code Blocks):**
   - Use **native Rise 360 blocks** (`Tabs`, `Accordion`, `Process`, `Scenario`, `Knowledge Check`) for clean structural chunking and standard checks.
   - Proactively design **1–2 [G14] high-impact custom HTML `Code` Blocks or HTML/SVG Visual Explainers** (via `interactive-code-and-visuals`) per standard Rise module specifically where native blocks fall flat—such as *Spot-the-Risk artifact inspectors*, *What-If trade-off sliders*, *Interactive Decision Routers*, *Safe Form/Prompt Sandboxes*, or *localization-safe SVG mental models*. Never write custom code merely to replicate native `Tabs` or `Flashcards`.
5. **Respect Cognitive Load:**
   - **Articulate Rise 360:** Max **15 minutes** [G1] per e-learning (hard ceiling: 20 minutes [G2]). Anything longer becomes a **Learning Path** of several e-learnings (see rule 6). Chunk prose so no single text block exceeds ~120 words [G13] before a visual, structured list, or interaction.
   - **Synthesia Video:** Target **90 seconds to 3 minutes** [G4] per video (hard ceiling: 4 minutes [G5]). One core concept per video.
   - **WalkMe:** Target **4–7 steps maximum** [G8] per Smart Walk-Thru. If a process has 18 steps, split into logical sub-flows or pair a Launcher with field-level SmartTips.
   - **Workshops (ILT/VILT):** Enforce the **10-minute interaction rule** [G10] in VILT (polls, chat waterfall, case annotation, or breakout every ≤10 minutes [G10]) and allocate ≥50% [G12] of total session time to guided practice and debrief.
   - **Interactive / Printable Job Aids (Modality `Job aid`):** Solve moment-of-need triage or reference in **<60 seconds** of lookup time, with clean `@media print` 1–2 page formatting.
6. **Chunk Large Trainings into Learner-Sized E-Learnings (Natural Breaks):** Learners study in short windows between real work, so a large training must never arrive as one long sitting.
   - **Seat-Time Ceiling:** Default maximum is **15 minutes per self-paced e-learning** [G1] (hard ceiling: **20 minutes** [G2]). *(This default is a starting guess set on 2026-11-29. Tune it after the pilot using LMS completion and drop-off data: try the new value in the Config Index Guardrails table, record the decision as an `LD-ADR`, then change G1 in the repo.)* Workshops are live sessions and follow their own timing rules above.
   - **Split by Learner Task, Not by Topic:** Each e-learning teaches **one learner task** (one thing the learner must *do* on the job, usually one `BO-*`) end to end: realistic hook, guided practice, independent practice, and a check. A learner who finishes only that one chunk can already perform that task. Never split a course into "Part 1 / Part 2" of the same topic, and never put all theory in one chunk and all practice in another.
   - **Natural Break at Every Chunk Boundary:** Every chunk stands alone. It opens with a one-screen "where you are and why it matters" orientation, ends with a short recap plus a "next up" pointer, and has its own completion record. No chunk may depend on a learner remembering details from a chunk they did days ago without a quick refresher.
   - **Lessons Inside a Chunk:** Keep each lesson to roughly **3–5 minutes** [G3] so a learner who is interrupted can stop between lessons and resume where they left off.
   - **Group Chunks into a Learning Path:** Bundle the chunks of one training as a Learning Path (`PATH-01`, `PATH-02`, ...) in the LMS with a recommended order. Learners can take the chunks over several days. Order them by the job workflow, so earlier chunks cover earlier steps of the real task.
   - **Example:** A stakeholder asks for a 90-minute procurement course. Instead of one 90-minute Rise course, the spec defines a Learning Path of 6 e-learnings of about 15 minutes each [G1], one per learner task (*raise a request*, *pick the right supplier*, *route an exception*, ...). Each becomes its own deliverable (`DEL-*`) and its own work item.

---

## 2. Modality Selection Discipline

Consult `references/modality-decision-matrix.md` whenever proposing or validating delivery formats. Enforce three cardinal rules:
- **Push back on "Course by Default":** If the root problem is confusing software UI labels or rare form fields, recommend **WalkMe SmartTips / Launchers** instead of an eLearning course.
- **Never Duplicate Click-by-Click Tutorials Across Tools:** Do not build a static 25-screenshot click tutorial in Rise *and* a Synthesia screen-recording walkthrough *and* a WalkMe Smart Walk-Thru for the exact same task. Use **Synthesia** for *why & end-to-end mental model*, **Rise** for *when/judgment scenarios*, and **WalkMe** for *how/in-app execution*.
- **Match Modality to Risk & Nuance:** Interpersonal coaching, negotiation, and leadership nuance belong in **Workshops** (with Rise pre-work if needed), not solo click-next eLearning.

---

## 3. Learner-Facing Brand Tone of Voice

Write all learner-facing copy (Rise blocks, Synthesia spoken narration, WalkMe microcopy, Workshop workbooks) following these rules:
- **Warm, Direct, Peer-to-Peer:** Write as a sharp, supportive practitioner speaking to a capable colleague. Address the learner directly as **"you"**.
- **Active Voice & Crisp Sentences:** Keep sentences under 22 words on screen and under 18 words in spoken Synthesia scripts.
- **Cut Corporate & L&D Clichés:** Never write *"Welcome to this exciting module!"*, *"In today's fast-paced business environment"*, *"Please do not hesitate"*, or *"Congratulations on reading Section 1!"* Start immediately with a recognizable workplace hook or problem.
- **Exact UI Formatting:** Enclose literal software buttons, tabs, fields, and menu paths in **bold double quotes** (e.g., Click **"Submit for Approval"** under **"Deal Actions"**).

---

## 4. Localization-First & Accessibility Guardrails (Mandatory on English Lead Drafts)

**English (`en`)** is always our **Lead Language**, and projects selectively localize downstream into **German (`de-DE`), Dutch (`nl-NL`), Swedish (`sv-SE`), Polish (`pl-PL`), Czech (`cs-CZ`), Romanian (`ro-RO`), and/or Italian (`it-IT`)**:

1. **+30% [G9] Text Expansion Headroom:** Keep button labels, Rise Tab/Accordion titles, Process step headers, and WalkMe balloons **at least 30% [G9] shorter** than hard character limits so high-expansion European targets (**German, Polish, Romanian, and Italian** at +20–35%; **Dutch and Czech** at +15–25%) never clip or wrap awkwardly.
2. **135 WPM [G6] Voiceover Ceiling:** Write English Lead Synthesia narration at **130–140 words per minute** [G7] (not 165+ WPM) so localized voiceovers with higher syllable counts (`de-DE`, `it-IT`, `pl-PL`, `ro-RO`) fit existing scene animations without rushing.
3. **Inflection-Safe Quoted UI Strings:** Because **Polish, Czech, German, and Romanian** inflect nouns by grammatical case, always enclose literal software UI labels in **bold double quotes** (`"Submit for Approval"`) and avoid embedding bare UI strings inside case-dependent clauses.
4. **Ban Untranslatable Idioms & Ambiguous Formats:** Avoid sports metaphors (*"slam dunk"*, *"ballpark"*, *"move the goalposts"*), pop-culture jokes, puns, or region-locked date formats (`MM/DD/YY` → use unambiguous `28 Nov 2026` or ISO context).
5. **Zero Text Baked into Raster Graphics (Use Native Layers or HTML/SVG Visual Explainers):** Never design diagrams or callouts that flatten sentences inside `.png`/`.jpg` images. Put callout text in native Rise blocks, Synthesia text layers, editable PowerPoint shapes, or **HTML/SVG Visual Explainers (`interactive-code-and-visuals`) with top-of-file `COPY` JSON string isolation** so XLIFF and `@localize-pack` localize them cleanly (preserving UTF-8 diacritics across Polish, Czech, Romanian comma-below `ș/ț`, Swedish, and German).
6. **Accessibility (WCAG 2.1 AA):**
   - Provide descriptive functional alt text for every instructional graphic (mark purely decorative visuals as `Alt: ""`; use `role="img"` + `<title>` on informative inline SVGs).
   - Require closed captions/transcripts on every video/audio element.
   - Never rely solely on color (*"Click the green button"*), fixed pixel heights that clip zoomed/translated text, or unassisted drag-and-drop without a keyboard-accessible native HTML alternative (`<button>`, `<input>`, `:focus-visible`, `aria-live="polite"`).

---

## Next Step

Next: This skill sets standards for other skills and has no next step of its own. Go back to the step you were on. Not sure where an item stands? Run `@whats-next` with its key.
