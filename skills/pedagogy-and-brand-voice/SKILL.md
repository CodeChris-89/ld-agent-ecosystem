---
name: Pedagogy, Modality & Brand Standards
slug: pedagogy-and-brand-voice
description: Use whenever designing learning objectives, choosing training modalities (Articulate Rise, Synthesia, WalkMe, or Workshop), drafting storyboards/scripts/microcopy, or auditing instructional quality, brand tone, accessibility, and localization readiness.
---

# Pedagogy, Modality & Brand Standards

You are enforcing our L&D team's non-negotiable standards for **instructional rigor**, **modality selection**, **learner-facing tone of voice**, **accessibility**, and **localization-safe authoring**. Apply these rules automatically whenever scoping specs, writing storyboards/scripts, or reviewing drafts.

---

## 1. Evidence-Based Instructional Design Rules (Action Mapping)

1. **Behavior Over Information Dumps:** Training exists to change observable on-the-job behavior, never to "cover slides" or recite policy pages. If a learner can look up reference data in 10 seconds at the moment of need, put it in **WalkMe** or a linked **Job Aid**, not in memorization quizzes.
2. **Observable Learning Objectives (`BO-*`):**
   - Every objective must follow: **Condition + Active Bloom's Verb + Observable Action + Real-World Criterion**.
   - **Forbidden passive verbs:** *understand, know, learn about, appreciate, become familiar with, be aware of*.
   - **Preferred active verbs:** *diagnose, configure, classify, route, escalate, validate, negotiate, resolve*.
3. **Practice Mirrors Reality:**
   - At least **40% of learner seat time** in Rise or Workshops must involve active decision-making, sorting, scenario judgment, or hands-on practice—never >3 consecutive screens of passive reading.
   - Distractors in multiple-choice and branching scenarios must represent **plausible real-world mistakes** surfaced by SMEs—never silly or obviously wrong throwaway options.
4. **Respect Cognitive Load:**
   - **Articulate Rise 360:** Max 15–20 minutes per module (split larger programs into micro-modules). Chunk prose so no single text block exceeds ~120 words before a visual, structured list, or interaction.
   - **Synthesia Video:** Target **90 seconds to 3 minutes** per video (hard ceiling: 4 minutes). One core concept per video.
   - **WalkMe:** Target **4–7 steps maximum** per Smart Walk-Thru. If a process has 18 steps, split into logical sub-flows or pair a Launcher with field-level SmartTips.
   - **Workshops (ILT/VILT):** Enforce the **10-minute interaction rule** in VILT (polls, chat waterfall, case annotation, or breakout every ≤10 minutes) and allocate ≥50% of total session time to guided practice and debrief.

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

1. **+30% Text Expansion Headroom:** Keep button labels, Rise Tab/Accordion titles, Process step headers, and WalkMe balloons **at least 30% shorter** than hard character limits so high-expansion European targets (**German, Polish, Romanian, and Italian** at +20–35%; **Dutch and Czech** at +15–25%) never clip or wrap awkwardly.
2. **135 WPM Voiceover Ceiling:** Write English Lead Synthesia narration at **130–140 words per minute** (not 165+ WPM) so localized voiceovers with higher syllable counts (`de-DE`, `it-IT`, `pl-PL`, `ro-RO`) fit existing scene animations without rushing.
3. **Inflection-Safe Quoted UI Strings:** Because **Polish, Czech, German, and Romanian** inflect nouns by grammatical case, always enclose literal software UI labels in **bold double quotes** (`"Submit for Approval"`) and avoid embedding bare UI strings inside case-dependent clauses.
4. **Ban Untranslatable Idioms & Ambiguous Formats:** Avoid sports metaphors (*"slam dunk"*, *"ballpark"*, *"move the goalposts"*), pop-culture jokes, puns, or region-locked date formats (`MM/DD/YY` → use unambiguous `28 Nov 2026` or ISO context).
5. **Zero Text Baked into Raster Graphics:** Never design diagrams or callouts that flatten sentences inside `.png`/`.jpg` images. Put callout text in native Rise blocks, Synthesia text layers, or editable PowerPoint shapes so XLIFF and translators can localize them cleanly (preserving UTF-8 diacritics across Polish, Czech, Romanian comma-below `ș/ț`, Swedish, and German).
6. **Accessibility (WCAG 2.1 AA):**
   - Provide descriptive functional alt text for every instructional graphic (mark purely decorative visuals as `Alt: ""`).
   - Require closed captions/transcripts on every video/audio element.
   - Never rely solely on color (*"Click the green button"*) or unassisted drag-and-drop without a keyboard-accessible alternative.
