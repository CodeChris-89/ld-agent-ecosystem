---
name: Implement WalkMe In-App Guidance Blueprint
slug: implement-walkme
description: Use when designing WalkMe in-app guidance from a WalkMe work item (CST-XXX-NN) or a WalkMe DEL-* in an approved Learning Design Spec: choosing SmartTips, Launchers, Smart Walk-Thrus or ShoutOuts, balloon microcopy within character limits, triggers, start points and WalkMe Goals, plus the Confluence blueprint and the multi-language text table. Trigger on "WalkMe flow", "walk-thru", "in-app guidance", "tooltips for this form" or a WalkMe work item key.
---

# Implement WalkMe In-App Guidance Blueprint (`implement-walkme`)

Modeled on Matt Pocock’s `/implement` skill, built for **WalkMe Digital Adoption Platform (DAP)** authoring.

WalkMe fails when Instructional Designers treat balloons like eLearning paragraphs—blocking half the application screen, breaking on dynamic DOM states, or mistranslating live UI field names. When given a work item (`Modality` = `WalkMe`) or `DEL-*` WalkMe item from a Confluence **LDS**, you produce **two paired deliverables**:
1. **Canonical Confluence WalkMe Technical & UX Blueprint** (the review, QA, and localization source of truth).
2. **WalkMe Editor Build Checklist & Multi-Language Text Table** (so an ID or WalkMe Builder wires the flow in the WalkMe Editor rapidly without guesswork).

---

## 1. Pre-Design Context Load

1. Read the **work item** (`[CST-XXX-NN]`), parent **Confluence LDS** (`[CST-XXX]`), and **Confluence Multilingual Glossary & DNT Registry** (specifically checking whether the target web app UI is **localized per user locale** or **English-only DNT**!).
2. Inspect any uploaded UI screenshots, SOPs, or process maps in SharePoint (`/01-SME-Inputs/`).
3. If critical application states are unknown (e.g., modal popups, conditional fields by role, or URL pattern changes), list exact staging-verification questions at the top rather than guessing DOM behavior.

---

## 2. WalkMe Mechanism & UX Microcopy Rules

Consult `references/walkme-builder-blueprint-guide.md` and enforce:
1. **Pick the Lightest Effective WalkMe Mechanism:**
   - **SmartTips (Guidance or Validation):** Prefer over a full Walk-Thru when only 2–4 specific form fields cause errors! Zero extra clicks for the user.
   - **Launcher:** Non-intrusive on-screen button (`?` or `"Guide Me"`) letting users pull help at the moment of need (always prefer Pull over unsolicited Auto-Play!).
   - **Smart Walk-Thru:** Limit to **4–7 focused steps** [G8]. If a workflow spans 15+ steps across modules, split into 2–3 milestone Walk-Thrus chained via Menu/Launchers.
   - **ShoutOut:** Reserve strictly for high-priority release announcements or one-time workflow changes—never spam returning users daily!
2. **Strict Microcopy Character Ceilings (+30% [G9] Localization Buffer Built In):**
   - **Balloon Title:** **≤ 35 characters** (`en`)
   - **Balloon Body:** **≤ 110 characters** (`en`) — 1 imperative action + 1 brief *why* if non-obvious. Never explain what the button already says (*"Click Save to save"* is forbidden!).
   - **Guidance SmartTip Text:** **≤ 120 characters** (`en`)
   - **Validation SmartTip Text:** **≤ 85 characters** (`en`)
   - **Launcher / ShoutOut CTA Button:** **≤ 18 characters** (`en`)
3. **Trigger, Branching & Resilience Discipline:**
   - Specify exact **Advance Trigger** for every step (`Click` on target element, `Text Input` / `Change`, `Next` button only when non-clickable reading is essential, or `Page Refresh / URL Match` across page loads).
   - Include **Start Points** (so users starting mid-process on Step 3 don't get forced back to Step 1!) and **Error Handling / Wait-For Conditions** for slow-loading SPA modals.
4. **Behavioral Outcome Tracking (`WalkMe Goals`):**
   - Every WalkMe deliverable must define **1 Main Goal** (the actual business completion event, e.g., `URL contains /quote/submitted` OR `Click on #submit-approval-btn` — proving the user succeeded even if they closed the Walk-Thru early!) plus optional Milestone Goals.

---

## 3. Dual Deliverable Output Contract

### Deliverable A: Confluence Blueprint (`[CST-XXX-NN] <Title> — WalkMe Blueprint`)
1. **Universal Storyboard Header Block (Top of Page):** Markdown table with `Work Item` (`[CST-XXX-NN]`), `Parent LDS` (link to `[CST-XXX]`), `Deliverable ID & Modality` (`DEL-XX — WalkMe`), `Traces to Objectives` (`BO-*`), `Draft Status` (`In Authoring` | `Passed @qa-review` | `In SME Review` | `Lead Locked (en)`), `Domain Glossary & DNT` (link), `Authoring Execution Pack` (`[CST-XXX-NN]-WalkMe-MultiLang-Prep.csv`), and `Live Built Asset / Review URL` (WalkMe Flow Name / Staging URL).
2. **Architecture & Segmentation Header:** Mechanism mix, Target App & Environment, User Segmentation Rule (role/profile/URL), Entry Trigger (WalkMe Menu / Launcher / Auto-Play condition & frequency cap).
3. **Step-by-Step Smart Walk-Thru Table** (and/or **SmartTips Set Table**):
   `Step #` | `Screen / URL Condition` | `Target UI Element & Selector Hint` | `Balloon Position` | `Title (≤35c)` | `Body Microcopy (≤110c)` | `Advance Trigger` | `Start Point / Branch / Wait Rule`
4. **WalkMe Goals & Analytics Spec:** Main Goal rule + Fallback/Milestone Goals mapped to `BO-*`.

### Deliverable B: WalkMe Editor Build Sheet & Multi-Language Prep Table
1. **WalkMe Editor Pre-Flight & QA Checklist** (Element Precision/jQuery notes, SPA dynamic wait rules, Z-index/modal checks, Resolution 1366×768 balloon overlap check).
2. **Downloadable Multi-Language Text Export Prep Table (`[CST-XXX-NN]-WalkMe-MultiLang-Prep.csv` / `.xlsx` generated in Chat via File Creation tool):** Every user-visible string (`Text ID`, `Component`, `Lead en Copy`, `Char Count`, `Referenced UI Literal [DNT vs. Localized]`) ready for `@localize-pack` once `Lead Locked` (the ID downloads this file from chat and saves it to SharePoint `/02-Authoring-Packs/`).

---

## 4. Two-Step Commit Protocol

Preview the Confluence Blueprint and Multi-Language Prep Table in chat/Canvas first. Confirm with the user before writing `[CST-XXX-NN] <Title> — WalkMe Blueprint` to **Confluence** under `02 — Training Initiatives / [CST-XXX] <Initiative Name>` (creating the `[CST-XXX]` parent page first if missing), exporting the `.csv` in chat, and updating the work item in `L&D Work Items` (`Storyboard (Confluence)` link, `Status` = `In Progress`). Instruct the ID to run `@qa-review` in **Agent 4** before SME review.

---

## Next Step

Next: Run a fresh-context `@qa-review` on the blueprint in a new Agent 4 chat. Not sure where an item stands? Run `@whats-next` with its key.
