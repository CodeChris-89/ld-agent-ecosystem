# Design Guardrails

The numbers behind our design rules live here, once. Skills, agent prompts and docs repeat a number where they use it, so each skill still works on its own. Every repeated number carries its ID, for example `15 minutes [G1]`, so it can be found and checked.

## How the numbers stay in sync

- `python3 scripts/guardrails.py check` reads this table and compares every `[G…]` tag in `skills/`, `agents/` and `docs/`. It fails when a tagged number differs from the table. `scripts/validate_and_package.py` runs the same check before packaging.
- `python3 scripts/guardrails.py set G1 12` changes the value here and in every tagged place. Review the diff, then commit.
- The packager copies this file into the `pedagogy-and-brand-voice` bundle as `references/guardrails.md`, so Langdock has the full table.

## How to tune a number

1. **Try it live first.** During the pilot, change the value in the Guardrails table on the Confluence page `00 — L&D Ecosystem Config Index`. Agents read that table, and its values win over the numbers written in skills. No re-upload is needed.
2. **Decide.** When the pilot data supports the change (see *Tune when*), record it as an `LD-ADR` with `@domain-glossary-adr`.
3. **Make it the default.** Run `scripts/guardrails.py set`, put the ADR ID in the *Decision* column, commit, rebuild and re-upload the changed skills. `@retro-improve-ecosystem` proposes changes as "set G1 to 12" rather than as edits to many files.

QA thresholds in `skills/qa-review/references/modality-and-i18n-qa-rubric.md` (for example "flag above 142 WPM") are deliberate tolerances just past a guardrail. They are not tagged. Check them by hand when you change a guardrail.

## Guardrails

| ID | Guardrail | Value | Unit | Why | Tune when | Decision |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| G1 | Default max seat time per self-paced e-learning | 15 | minutes | Learners study in short windows between real work; one sitting should finish one learner task. | LMS data shows drop-off before the end of most e-learnings, or near-full completion at longer lengths. | Starting guess, 2026-11-29 |
| G2 | Hard ceiling per self-paced e-learning | 20 | minutes | Above this, split by learner task; no exceptions without an `LD-ADR`. | Together with G1. | Starting guess, 2026-11-29 |
| G3 | Lesson length inside an e-learning | 3–5 | minutes | An interrupted learner can stop between lessons and resume. | Resume data shows learners stop mid-lesson. | — |
| G4 | Target max length per Synthesia video | 3 | minutes | One concept per video; attention drops on passive video. | Video analytics show viewers leaving before the end. | — |
| G5 | Hard ceiling per Synthesia video | 4 | minutes | Longer videos become passive lectures. | Together with G4. | — |
| G6 | English narration pace target | 135 | words per minute | Translated voiceover runs 10–20% longer and must still fit the scenes. | Localized videos keep overrunning (lower it) or always end early (raise it). | — |
| G7 | English narration pace range | 130–140 | words per minute | The working band around G6. | Together with G6. | — |
| G8 | Steps per WalkMe Smart Walk-Thru | 4–7 | steps | Longer flows break and get abandoned; split into milestone flows. | WalkMe analytics show drop-off by step. | — |
| G9 | Text expansion headroom for translation | 30 | percent | German, Polish, Romanian and Italian run 20–35% longer than English. | Localized builds clip text (raise it) or never come close (lower it). | — |
| G10 | Max time between learner actions in a VILT | 10 | minutes | Remote attention drops fast without an action. | Session feedback or poll response rates. | — |
| G11 | Min active practice share in Rise | 40 | percent of seat time | Practice, not reading, changes behavior. | QA findings or learner feedback on passive content. | — |
| G12 | Min active practice share in workshops | 50 | percent of session time | Live time is the most expensive seat time. | Facilitator feedback. | — |
| G13 | Max words per prose block before a visual or interaction | 120 | words | Prevents scrolling walls of text. | Rise analytics or QA findings. | — |
| G14 | Custom HTML Code Blocks or SVG visuals per Rise module | 1–2 | blocks | Enough for the key practice moment; more costs build and translation time. | Build-time or QA data. | — |
