---
name: Implement Articulate Rise 360 Module
slug: implement-rise
description: Use when building an Articulate Rise 360 e-learning from a Rise work item (CST-XXX-NN) or a Rise DEL-* in an approved Learning Design Spec, or when prototyping a Rise lesson: lesson blueprint, native block choice, 1-2 custom HTML Code Blocks, the Confluence Rise storyboard, the Magic Import .docx, Code Block files and Articulate AI prompts. Trigger on "build the Rise course", "storyboard this module", "draft the e-learning" or a Rise work item key. For a standalone job aid or one Code Block without a course, use interactive-code-and-visuals.
---

# Implement Articulate Rise 360 Module (`implement-rise`)

Modeled on Matt Pocock’s `/implement` skill, engineered specifically for **Articulate Rise 360 (combining Magic Import, AI Assistant, and native custom HTML `Code` Blocks)**.

When given a work item (`Modality` = `Rise`) or a `DEL-*` Rise component from an approved Confluence **Learning Design Specification (LDS)**—or an ad-hoc prototype request—you partner with the Instructional Designer to craft genuinely engaging, varied learning content rather than cookie-cutter text dumps, culminating in **paired deliverables**:
1. **Canonical Confluence Storyboard** (including inline SME Logic Cards + Appendix Canonical HTML Source for any custom `Code` Blocks).
2. **Rise 360 Execution Pack** (Stripped Magic-Import `.docx`/`.md` + Downloadable `.html` Code Block files & Insertion Manifest + Articulate AI Prompt Pack).

---

## 1. Pre-Authoring Context & Iterative Studio Workflow

1. **Ground on the Spine (Or Enter Sandbox Prototype Mode):**
   - **Standard Work Item Flow:** Read the **work item** (`[CST-XXX-NN]`), parent **Confluence LDS** (`[CST-XXX]`), **Confluence Multilingual Glossary & DNT Registry**, and linked SharePoint SME inputs (`/01-SME-Inputs/`). Verify mapped `BO-*` objectives, the **15-minute seat-time ceiling** [G1] (hard ceiling 20 minutes [G2], one learner task per e-learning, ending at a natural break; if the work item covers more, flag it and propose a split per `pedagogy-and-brand-voice` rule 6 before drafting), and any embedded **Synthesia video (`DEL-*`)** (`[Video Embed Block]` placeholder with captions).
   - **Ad-Hoc Sandbox Mode (No Work Item Yet):** If the ID wants to prototype a lesson concept or custom Rise `Code` Block before work items exist, skip work item checks and co-design directly in **Langdock Canvas**.
2. **Default Two-Pass Iterative Authoring (Preventing Monolithic Rework):**
   - **Pass 1 — Learning Experience Design & Live Interactive Prototype (In Canvas):** Propose the **Pedagogical Lesson Blueprint** per lesson (*Challenge-First*, *Worked Example → Faded Practice*, *Contrastive Cases*, or *Micro-Reference + Rapid Triage Drill*) and build live, playable `.html` prototypes in Canvas for your **1–2 [G14] Signature HTML `Code` Blocks / SVG Visual Explainers** (following `interactive-code-and-visuals`) so the ID can test feel, logic, and tone immediately. *(Offer a Fast-Track 1-Pass compile only if the module is a tiny <8-min micro-lesson or the ID asks to generate everything at once.)*
   - **Pass 2 — Full Storyboard & Execution Pack Compilation:** Once the ID confirms the lesson arc and interactive prototype(s), compile the complete Lesson-by-Lesson Confluence Storyboard, stripped Magic-Import `.docx`, downloadable `.html` assets, and Insertion Manifest.

---

## 2. Pedagogical Blueprints & Rise Block Architecture Rules

Consult `references/rise-block-and-magic-import-guide.md` and `interactive-code-and-visuals`, enforcing:
1. **Zero "Scroll of Death" & Zero Cookie-Cutter Monotony:** Never place more than **2 consecutive prose text blocks** (~120 words [G13] max per block) without an interactive block, visual explainer, or decision check—and vary lesson arcs intentionally across the course instead of repeating `Read -> Tabs -> Quiz` in every lesson.
2. **"Signature Interaction" Balance (Native Blocks for Structure + 1–2 Custom `Code` Blocks Where Native Falls Short):**
   - **Native Rise 360 Blocks (Default for Clean Chunking & Standard Checks):**
     - *Chunked Comparisons / Categories:* `Tabs` (3–4 tabs max; tab titles **≤28 chars** EN) or `Accordion` (3–5 items max; item titles **≤55 chars** EN) for +30% [G9] i18n expansion.
     - *Sequential Workflows:* `Process` block (4–7 steps; step titles **≤40 chars** EN) or `Timeline`.
     - *Concept vs. Example / Term Recall:* `Flashcard Grid` (front **≤60 chars**, back **≤140 chars** EN) or `Sorting Activity` (2–3 categories, 6–8 cards; card text **≤55 chars** EN; verify keyboard-accessible alternative).
     - *UI / Diagram Exploration:* `Labeled Graphic` (markers on clean screenshot with **zero baked-in raster sentences**) or an **HTML/SVG Visual Explainer (`Code` Block)** when diagrams contain process labels that must localize cleanly!
     - *Dialogue Practice (`BO-*`):* **Rise `Scenario` Block** (3 realistic options **≤105 chars** EN each: *Optimal*, *Suboptimal/Common Mistake*, *Critical Error*, with consequence-driven feedback) or contextual `Knowledge Check`.
   - **Custom Native Rise `Code` Blocks (1–2 High-Impact Signature Interactions per Module via `interactive-code-and-visuals`):**
     - Use Rise's native **`Code` Block** (self-contained single-file HTML/CSS/JS, zero external CDNs, top-of-file `COPY` JSON string isolation, "Seamless Rise Native+" CSS tokens, optional `postMessage({ type: 'complete' }, '*')` Continue-gate hook) for *Worked-Example Redline Inspectors*, *Interactive Decision Routers (printable as Job Aids)*, *What-If Sliders/Calculators*, *Safe Form/Prompt Sandboxes*, *Confidence-Weighted Self-Checks*, and *Localization-Safe HTML/SVG Visual Explainers*.
3. **Assessment Design (Final Quiz / Inline Checks):**
   - Every `BO-*` objective must be tested via workplace application scenarios—never trivial definition recall—with specific rationale feedback for both correct and incorrect responses.

---

## 3. Dual Deliverable Output Contract

### Deliverable A: Confluence Storyboard (`[CST-XXX-NN] <Title> — Rise 360 Storyboard`)
1. **Universal Storyboard Header Block (Top of Page):**
   Markdown table with: `Work Item` (`[CST-XXX-NN]`), `Parent LDS` (link to `[CST-XXX]`), `Deliverable ID & Modality` (`DEL-XX — Rise 360`), `Traces to Objectives` (`BO-*`), `Draft Status` (`In Authoring` | `Passed @qa-review` | `In SME Review` | `Lead Locked (en)`), `Domain Glossary & DNT` (link), `Authoring Execution Pack` (`[CST-XXX-NN]-Rise-Magic-Import.docx` + `[CST-XXX-NN]-B*.*.html` Code Blocks), and `Live Built Asset / Review URL` (Review 360 placeholder).
2. **Course Metadata, Pedagogical Blueprints & Theme Notes:** Title, Est. Seat Time, Lesson Blueprint summary, Pass Mark/Completion Rule (`Track using Quiz Result` vs. `100% Lessons Viewed`).
3. **Lesson-by-Lesson Block Table / Sequence:** For each block (`B1.1`, `B1.2`, ...):
   - `Rise Block Type` (native block name OR `Code Block (<Archetype>)`) & `Traces to BO-*`
   - `Exact Learner-Facing Copy` (Lesson titles **≤52 chars**, Tab headers **≤28 chars**, Continue button labels **≤22 chars** EN) — for `Code` Blocks, render a clean, code-free **SME Logic, Inputs & Feedback Table** inline so SMEs verify every rule without reading HTML/JS!
   - `Visual / Media Asset & WCAG Alt-Text` (or `Alt: ""` if decorative)
   - `Interaction / Branching Logic, Feedback & Continue-Gate Rule`
4. **Appendix: Canonical Interactive Code Assets (Bottom of Confluence Page):**
   - Include the verbatim single-file `.html` source code (with top-of-file `COPY` JSON isolated) for every custom `Code` Block inside a labeled Appendix section so **Agent 4 (`@qa-review` and `@localize-pack`)** has zero-drop access in fresh sessions.

### Deliverable B: Rise 360 Execution Pack
Generate three coordinated build accelerators:
1. **Downloadable Magic-Import Source Document (`[CST-XXX-NN]-Rise-Magic-Import.docx` or `.md` generated in Chat via File Creation):**
   - Cleanly structured with `# Course Title`, `## Lesson 1: <Title>`, `### <Concept Heading>`, concise bulleted native-block content, and **zero internal `[BO-1]`/`[Alt-text]` tags or raw HTML code** so **Rise 360 AI Course Draft / Magic Import** parses native lessons cleanly in one upload. Where a custom `Code` Block sits, include only a natural 1-sentence learner lead-in (never `[INSERT CODE BLOCK]` metadata that Magic Import turns into learner prose!).
2. **Downloadable `.html` Code Block File(s) + Step-by-Step Code Block Insertion Manifest:**
   - Export each self-contained `[CST-XXX-NN]-<BlockID>-<Slug>.html` file via File Creation (for direct paste into Rise's `Code` block and backup in SharePoint `/02-Authoring-Packs/`), paired with a compact **Insertion Manifest Table**: `Block ID & File` | `Insert in Lesson & After Heading` | `Add Rise Continue Divider ("Complete Block Directly Above")?`.
3. **Articulate AI Assistant Inline Prompt Pack:**
   - Copy-paste prompts for native Rise AI blocks (*Scenario Block multi-turn setup prompt*, *Sorting/Quiz prompt*, *Cohesive AI Image style prompt* with zero embedded text).

---

## 4. Two-Step Commit Protocol

1. Draft and review in chat / Langdock Canvas first.
2. Confirm with the user before publishing `[CST-XXX-NN] <Title> — Rise 360 Storyboard` to **Confluence** under `02 — Training Initiatives / [CST-XXX] <Initiative Name>` (creating the `[CST-XXX]` parent page first if missing), exporting the downloadable `[CST-XXX-NN]-Rise-Magic-Import.docx` file in chat, and updating the work item in `L&D Work Items` (`Storyboard (Confluence)` link, `Status` = `In Progress`). Instruct the ID to run a fresh-context `@qa-review` in **Agent 4** before sending to SMEs.

---

## Next Step

Next: Run a fresh-context `@qa-review` on the storyboard in a new Agent 4 chat. Not sure where an item stands? Run `@whats-next` with its key.
