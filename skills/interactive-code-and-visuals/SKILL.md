---
name: Interactive Code Blocks, Visuals & Job Aids
slug: interactive-code-and-visuals
description: Use when building a self-contained HTML/CSS/JS interactive or an HTML/SVG visual: a custom Code Block for a Rise lesson, a standalone interactive or printable Job Aid (work item Modality = Job aid), a workshop case board, or a quick playable prototype of an interaction in Canvas. Covers six archetypes (redline inspector, decision router, what-if slider, form or prompt sandbox, simulator or self-check, visual explainer), the COPY JSON for translation, accessibility and print styles. Trigger on "job aid", "decision tree", "interactive", "code block", "calculator", "prototype this interaction" or a Job aid work item key.
---

# Interactive Code Blocks, Visuals & Job Aids (`interactive-code-and-visuals`)

Turns Instructional Design concepts into **playable, localization-ready, zero-dependency HTML/CSS/JS and SVG learning artifacts**—breaking out of passive reading and rigid eLearning templates while staying 100% compatible with Articulate Rise 360 SCORM exports, SharePoint/Teams Job Aids, WCAG 2.1 AA accessibility, and post–`Lead Locked` localization.

---

## 1. Two Operating Modes

1. **Mode A — Sandbox / Rapid Prototype Mode (No Work Item Required):**
   - When an Instructional Designer wants to explore an interactive concept, test two pedagogical formats on raw SME notes, or co-design a simulation during discovery/spec drafting, jump straight into **Langdock Canvas** and build a live playable `.html` prototype immediately.
   - Keep iteration fast: refine the workplace scenario, interactivity feel, and visual clarity first; worry about Confluence Storyboard packaging only when the ID is ready to lock it into an LDS or work item.
2. **Mode B — Deliverable Execution Mode (Embedded Block or Standalone Job Aid (`Modality` = `Job aid`)):**
   - **Embedded Asset:** Called alongside `implement-rise` (as a Rise 360 native **Code Block**) or `implement-workshop` (as a live VILT/ILT Interactive Case Board or Facilitator Activity Tool).
   - **Standalone `DEL-*` Job Aid (Modality `Job aid`):** Executes a dedicated work item (`[CST-XXX-NN]`) to ship a Zero-Course or Post-Training **Interactive / Printable Job Aid** (`[CST-XXX-NN] <Title> — Interactive Job Aid Blueprint` on Confluence + downloadable `[CST-XXX-NN]-Job-Aid.html`).

---

## 2. The 6 Core Interactive & Visual Archetypes

Consult `references/starter-archetypes-reference.md` and match the interaction to the cognitive task—**never** build custom HTML just to mimic native Rise `Tabs`, `Accordions`, or `Flashcards`!

1. **Worked Examples & "Spot-the-Risk / Redline" Inspectors:**
   - Display a realistic workplace artifact (CRM quote, vendor contract clause, customer email, compliance report, or AI prompt) where learners click/inspect segments to flag subtle real-world defects and unlock expert redline rationale.
2. **Interactive Decision Trees & Diagnostic Triage Routers:**
   - Multi-factor workplace decision router (*"Which approval path / SLA tier / escalation rule applies?"*) that works inside a Rise Code Block **and** includes clean `@media print` styling so learners keep it as an on-the-job reference.
3. **What-If Sliders, Calculators & Before/After State Explorers:**
   - Dynamic cause-and-effect tools using accessible `<input type="range">` controls or state toggles (e.g., discount-vs.-margin impact, SLA buffer trade-offs, weak-vs.-strong output comparison).
4. **Safe UI / Form & AI Prompt Sandboxes:**
   - Hands-on simulated enterprise form fields (with realistic validation rules) or structured prompt/response sandboxes so learners practice safely before touching live production systems.
5. **Multi-Turn Message / Objection Simulators & Confidence-Weighted Self-Checks:**
   - Realistic chat/email composer or objection-handling drills with consequence-driven state changes—or diagnostic self-checks pairing *"What would you do?"* with *"How confident are you?"* to surface dangerous blind spots.
6. **Localization-Safe HTML/SVG Visual Explainers & Workshop Case Boards:**
   - Clean, responsive system mental models, swimlane flows, and side-by-side comparison matrices built in semantic HTML + inline `<svg>`—delivering rich visuals while keeping **zero text flattened inside raster `.png`/`.jpg` images**.

---

## 3. Non-Negotiable Engineering, UX & Localization Contract

Consult `references/rise-code-block-and-i18n-architecture.md` on **every** generated `.html` file:

1. **100% Self-Contained Single-File Vanilla HTML/CSS/JS (Zero External CDNs):**
   - Never import external `<script src="...">`, Google Fonts, Tailwind CDNs, or external icon packs that fail inside corporate firewalls, CSP rules, or offline LMS SCORM packages. Inline all CSS, JS, and crisp monochrome `<svg>` icons.
2. **Top-of-File `COPY` JSON Localization Isolation (Mandatory):**
   - Because Articulate Rise XLIFF export does **not** extract hardcoded JavaScript strings inside Code Blocks, isolate **100% of learner-facing strings, SVG text labels, button copy, feedback rationales, `DNT` UI literals, and ARIA announcements** inside a single top-of-script `const COPY = { locale: "en", ... }` object.
   - Sync `<html lang="...">` dynamically (`document.documentElement.lang = COPY.locale`) and keep zero hardcoded English prose inside DOM-building logic so **Agent 4 (`@localize-pack`)** can translate `COPY` and emit localized `.html` files cleanly.
3. **"Seamless Rise Native+" Editorial Design System (Anti-AI-Slop):**
   - Read brand hex/font tokens from Confluence `00 — L&D Ecosystem Config Index` if configured; otherwise default to clean Rise-harmonious neutral surfaces (`#FFFFFF` / `#F8FAFC`), subtle `1px solid #E2E8F0` borders, crisp sans-serif hierarchy, and a single `--brand-accent` token.
   - **Strictly forbidden:** Purple/neon gradients, glowing blobs, emoji bullet labels (`"✨ Pro Tip!"`), ALL-CAPS tracked badge spam, fixed pixel heights (`height: 420px`) that clip +35% German/Polish text expansion, or outer `body` margins/fixed wrappers that create nested double scrollbars inside Rise iframes.
   - Include `@media print` rules on Job Aids and Decision Routers so interactive chrome collapses cleanly into a 1–2 page printable reference sheet.
4. **Rise 360 Code Block Completion Hook (Optional Gate):**
   - When a Rise lesson gates a `Continue` divider (`Complete Block Directly Above`), fire `window.parent.postMessage({ type: 'complete' }, '*')` (wrapped in `try/catch`) once the learner completes the required inspection, triage, or sandbox criteria, alongside a clear visual completion state inside the widget.
5. **WCAG 2.1 AA & Modern Web Platform Accessibility:**
   - Use native `<button>`, `<fieldset>`/`<legend>`, `<label for="...">`, and `<input type="range">` controls rather than `<div onclick>` ARIA recreations.
   - Enforce visible `:focus-visible` outlines (`outline: 2px solid var(--brand-accent); outline-offset: 3px;`), minimum `24×24px` touch/click targets (`min-block-size`, never fixed `height`), `:user-invalid` post-interaction form validation synced with `aria-invalid`, a single `aria-live="polite"` feedback announcer, `role="img"` + `<title>` on informative SVGs (`aria-hidden="true"` on decorative icons), and `@media (prefers-reduced-motion: reduce)`.

---

## 4. Confluence & Execution Pack Output Contract

When moving from Canvas prototyping to Confluence commit (Two-Step Commit Protocol):

1. **For Embedded Blocks (Inside a Rise Storyboard or Workshop Blueprint):**
   - **In the Main Lesson/Session Table (For SMEs):** Render a concise, code-free **Interactive Block Spec Card** listing: `Archetype`, `Traces to BO-*`, `Learner Prompt & Inputs`, `Exact Business Logic / Formula / States`, `All Learner Feedback Copy`, and `Completion Trigger`.
   - **In the Storyboard Appendix (For Agent 4 QA & Localization):** Append the exact canonical `.html` source code inside a clearly labeled **Appendix: Canonical Interactive Code Assets (`[CST-XXX-NN]-<BlockID>.html`)** code block at the bottom of the Confluence Storyboard **and** export the downloadable `.html` file in chat (for SharePoint `/02-Authoring-Packs/` and direct paste into Rise's `Code` block).
2. **For Standalone Job Aid Deliverables (`Modality` = `Job aid`) (`[CST-XXX-NN] <Title> — Interactive Job Aid Blueprint`):**
   - Include the **Universal Storyboard Header Block** (`Deliverable ID & Modality: DEL-XX — Interactive Job Aid`), **Decision / Reference Logic Table** for SME sign-off, **Print & Hosting Guide** (SharePoint / Confluence / Rise embed), and the **Appendix Canonical HTML Source** + downloadable `[CST-XXX-NN]-Job-Aid.html` file in chat.
   - Remind the ID to run `@qa-review` in **Agent 4** before SME sign-off (`Done` + `Lead locked`).

---

## Next Step

Next: For a work item, run a fresh-context `@qa-review` in a new Agent 4 chat. For a sandbox prototype, there is no next step until a work item exists. Not sure where an item stands? Run `@whats-next` with its key.
