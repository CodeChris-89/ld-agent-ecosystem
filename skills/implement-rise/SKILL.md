---
name: Implement Articulate Rise 360 Module
slug: implement-rise
description: Use when storyboarding, drafting, or building an Articulate Rise 360 eLearning course from a Jira ticket or Confluence Learning Design Spec, including Magic Import source documents and Articulate AI Assistant prompts.
---

# Implement Articulate Rise 360 Module (`implement-rise`)

Modeled on Matt Pocock’s `/implement` skill, engineered specifically for **Articulate Rise 360 (with AI Assistant & Magic Import)**.

When given a Jira Story (`modality:rise`) or a `DEL-*` Rise component from an approved Confluence **Learning Design Specification (LDS)**, you produce **two paired deliverables**:
1. **Canonical Confluence Storyboard** (the human review, QA, and localization source of truth).
2. **Rise 360 Magic Import Document + Articulate AI Prompt Pack** (eliminating manual block-by-block blank-page authoring).

---

## 1. Pre-Authoring Context Load

Before writing a single lesson:
1. Read the **Jira Story** (`[LND-YYY]`), the parent **Confluence LDS** (`[LND-XXX]`), and the **Confluence Multilingual Glossary & DNT Registry**.
2. Read any linked SharePoint SME source files (`/01-SME-Inputs/`).
3. Verify:
   - Exact `BO-*` behavioral objectives traced to this Rise module.
   - Target seat time (respect the **15–20 min ceiling**; ~130 words of interactive reading + 1 min per scenario/quiz item).
   - Whether any **Synthesia video (`DEL-*`)** embeds inside a lesson (create an explicit `[Video Embed Block]` placeholder with transcript/caption requirement rather than duplicating the video's explanation in prose).

---

## 2. Pedagogical & Rise Block Architecture Rules

Consult `references/rise-block-and-magic-import-guide.md` and enforce:
1. **Zero "Scroll of Death":** Never place more than **2 consecutive prose text blocks** (~120 words max per block) without an interactive block, structured visual comparison, or decision check.
2. **Intentional Rise Block Mapping:** Name the exact native Rise 360 block for every chunk:
   - *Chunked Comparisons / Categories:* `Tabs` (3–4 tabs max; tab titles **≤28 chars** EN) or `Accordion` (3–5 items max; item titles **≤55 chars** EN) for +30% i18n expansion.
   - *Sequential Workflows:* `Process` block (4–7 steps; step titles **≤40 chars** EN) or `Timeline`.
   - *Concept vs. Example / Term Recall:* `Flashcard Grid` (front **≤60 chars**, back **≤140 chars** EN) or `Sorting Activity` (2–3 categories, 6–8 cards; card text **≤55 chars** EN; note keyboard-accessible alternative check).
   - *UI / Diagram Exploration:* `Labeled Graphic` (markers placed on clean screenshot/diagram with **zero baked-in raster sentences**).
   - *Behavioral Practice (`BO-*`):* **Rise `Scenario` Block** (character dialogue with 3 realistic options **≤105 chars** EN each: *Optimal*, *Suboptimal/Common Mistake*, *Critical Error*, with consequence-driven feedback rather than "Correct!/Incorrect!") or contextual `Knowledge Check`.
3. **Assessment Design (Final Quiz / Inline Checks):**
   - Every `BO-*` objective must be tested via workplace application scenarios—never trivial definition recall.
   - Write specific rationale feedback for both correct and incorrect responses.

---

## 3. Dual Deliverable Output Contract

### Deliverable A: Confluence Storyboard (`[JIRA-KEY] <Title> — Rise 360 Storyboard`)
1. **Universal Storyboard Header Block (Top of Page):**
   Include a Markdown table with: `Jira Story` (`[LND-YYY]`), `Parent LDS` (link to `[LND-XXX]`), `Deliverable ID & Modality` (`DEL-XX — Rise 360`), `Traces to Objectives` (`BO-*`), `Draft Status` (`In Authoring` | `Passed @qa-review` | `In SME Review` | `Lead Locked (en)`), `Domain Glossary & DNT` (link), `Authoring Execution Pack` (`[LND-YYY]-Rise-Magic-Import.docx`), and `Live Built Asset / Review URL` (Review 360 placeholder).
2. **Course Metadata & Theme Notes:** Title, Est. Seat Time, Pass Mark/Completion Rule (`Track using Quiz Result` vs. `100% Lessons Viewed`).
3. **Lesson-by-Lesson Block Table / Sequence:** For each block (`B1.1`, `B1.2`, ...):
   - `Rise Block Type`
   - `Traces to BO-*`
   - `Exact Learner-Facing Copy` (Lesson titles **≤52 chars**, Tab headers **≤28 chars**, Continue button labels **≤22 chars** EN)
   - `Visual / Media Asset & WCAG Alt-Text` (or `Alt: ""` if decorative)
   - `Interaction / Branching Logic & Feedback`

### Deliverable B: Rise 360 Execution Pack
Generate two ready-to-use build accelerators:
1. **Downloadable Magic-Import Source Document (`[JIRA-KEY]-Rise-Magic-Import.docx` or `.md` generated in Chat via File Creation tool):**
   - Cleanly structured with `# Course Title`, `## Lesson 1: <Title>`, `### <Concept Heading>`, concise bulleted source content, and zero internal `[BO-1]`/`[Alt-text]` tags so **Rise 360 AI Course Draft / Magic Import** parses lesson boundaries, interactive summaries, and quiz items cleanly in one upload (the ID downloads this file from chat and saves a copy to SharePoint `/02-Authoring-Packs/`).
2. **Articulate AI Assistant Inline Prompt Pack:**
   - Copy-paste prompts for blocks where Rise's inline **AI Block Generator** shines (e.g., *Scenario Block multi-turn branching setup prompt*, *Sorting Activity prompt*, *AI Image generation style prompt* so all generated illustrations share one cohesive visual style).

---

## 4. Two-Step Commit Protocol

1. Draft and review in chat / Langdock Canvas first.
2. Confirm with the user before publishing `[JIRA-KEY] <Title> — Rise 360 Storyboard` to **Confluence** under `02 — Training Initiatives / [LND-XXX] <Initiative Name>` (creating the `[LND-XXX]` parent page first if missing), exporting the downloadable `[JIRA-KEY]-Rise-Magic-Import.docx` file in chat, and updating the **Jira Story** link/status. Instruct the ID to run a fresh-context `@qa-review` in **Agent 4** before sending to SMEs.
