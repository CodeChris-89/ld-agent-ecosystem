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
   - *Chunked Comparisons / Categories:* `Tabs` or `Accordion` (3–5 items max; titles ≤38 chars EN for +30% i18n expansion).
   - *Sequential Workflows:* `Process` block (4–7 steps) or `Timeline`.
   - *Concept vs. Example / Term Recall:* `Flashcard Grid` (front ≤50 chars, back ≤140 chars) or `Sorting Activity` (2–3 categories, 6–8 cards; note keyboard-accessible alternative check).
   - *UI / Diagram Exploration:* `Labeled Graphic` (markers placed on clean screenshot/diagram with **zero baked-in raster sentences**).
   - *Behavioral Practice (`BO-*`):* **Rise `Scenario` Block** (character dialogue with 3 realistic options: *Optimal*, *Suboptimal/Common Mistake*, *Critical Error*, with consequence-driven feedback rather than "Correct!/Incorrect!") or contextual `Knowledge Check`.
3. **Assessment Design (Final Quiz / Inline Checks):**
   - Every `BO-*` objective must be tested via workplace application scenarios—never trivial definition recall.
   - Write specific rationale feedback for both correct and incorrect responses.

---

## 3. Dual Deliverable Output Contract

### Deliverable A: Confluence Storyboard (`[JIRA-KEY] <Title> — Rise 360 Storyboard`)
Structure each Lesson cleanly:
- **Course Metadata & Theme Notes:** Title, Est. Seat Time, `BO-*` Trace, Pass Mark/Completion Rule (`Track using Quiz Result` vs. `100% Lessons Viewed`).
- **Lesson-by-Lesson Block Table / Sequence:** For each block (`B1.1`, `B1.2`, ...):
  - `Rise Block Type`
  - `Traces to BO-*`
  - `Exact Learner-Facing Copy` (headers, body, card/tab labels, button labels ≤20 chars EN)
  - `Visual / Media Asset & WCAG Alt-Text` (or `Alt: ""` if decorative)
  - `Interaction / Branching Logic & Feedback`

### Deliverable B: Rise 360 Execution Pack
Generate two ready-to-use build accelerators:
1. **Magic-Import Source Document (`.docx` or `.md` via File Creation tool):**
   - Cleanly structured with `# Lesson Title`, `## Topic Heading`, concise bulleted source content, and explicit sub-sections so **Rise 360 AI Course Draft / Magic Import** parses lesson boundaries, interactive summaries, and quiz items cleanly in one upload.
2. **Articulate AI Assistant Inline Prompt Pack:**
   - Copy-paste prompts for blocks where Rise's inline **AI Block Generator** shines (e.g., *Scenario Block multi-turn branching setup prompt*, *Sorting Activity prompt*, *AI Image generation style prompt* so all generated illustrations share one cohesive visual style).

---

## 4. Two-Step Commit Protocol

1. Draft and review in chat / Langdock Canvas first.
2. Confirm with the user before publishing the Storyboard page to **Confluence** (`02 — Training Initiatives/[LND-XXX]/`), generating the `.docx`/`.md` Magic Import file for `/02-Authoring-Packs/`, and updating the **Jira Story** link/status.
