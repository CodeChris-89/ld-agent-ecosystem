# Step-by-Step Setup Guide: From 0 to a Fully Running L&D Agent Flow

This guide walks you from a **blank slate (`0`)**—no Confluence space, no Jira board, and no Langdock Agents or Skills—to executing your **first end-to-end multimodal training module** across **Langdock**, **Confluence**, **Jira**, **SharePoint**, **M365 Copilot**, and your authoring tools (**Articulate Rise 360**, **Synthesia**, **WalkMe**, and **Workshops**).

- **Total One-Time Setup Time:** ~65–75 minutes
- **Extra Paid Licenses Needed:** **None** (runs on your existing Langdock Browser, Confluence, Jira, SharePoint, and standard M365 Copilot licenses)

---

## Phase 0: Pre-Flight Access Checklist (5 Minutes)

Before starting, confirm you (or a workspace teammate helping with setup) have:

- [ ] **Confluence:** Permission to create a Space (or a parent folder inside an existing L&D Space) and create Space Templates.
- [ ] **Jira:** Permission to create or configure a Kanban project (`Epic`, `Story`, `Sub-task`, statuses, and `blocks` issue linking).
- [ ] **SharePoint / OneDrive:** A shared team document library (e.g., `L&D-Production`) accessible to the Core L&D team.
- [ ] **Langdock (Browser):**
  - `Member` role or higher with permission to **Create Skills** and **Create Agents**.
  - Active workspace connections to **Confluence**, **Jira**, and **SharePoint / Microsoft 365** (each user authenticates with their own OAuth account so permissions are respected).
- [ ] **Authoring Tools:** Access to Articulate Rise 360 (with AI Assistant / Magic Import), Synthesia Studio, WalkMe Editor (if building DAP flows), and Microsoft PowerPoint/Word with M365 Copilot.

---

## Step 1: Stand Up Your Confluence Memory Layer (15 Minutes)

Because Langdock Skills are stateless across chats, **Confluence** acts as your persistent shared memory.

### 1.1 Create the Space & Three Root Pages
1. In Confluence, create a Space named **`Learning & Development Hub`** with Space Key **`LND`** *(if using a different key, record it in Step 1.2)*.
2. Under the Space home page, create **three top-level parent pages**:
   - `00 — L&D Ecosystem Config Index`
   - `01 — Domain Glossaries & Decision Logs`
   - `02 — Training Initiatives`

### 1.2 Populate the Root Pointer Page (`00 — L&D Ecosystem Config Index`)
1. Open [`../docs/confluence-templates/00-space-architecture-and-config-index.md`](../docs/confluence-templates/00-space-architecture-and-config-index.md).
2. Copy the Markdown block under **Section 2 (`Copy-Ready Template`)** and paste it into your Confluence page `00 — L&D Ecosystem Config Index`.
3. Fill in the placeholders (`<...>`) in **Section 1**:
   - Your live Confluence Space URL
   - Exact Title Lookup for `02 — Training Initiatives` and `Global Corporate Glossary & DNT Registry` *(optional Page IDs if desired)*
   - Your Jira Project Key (`LND`) and URL
   - Your SharePoint root path (`/Sites/LD-Production/Initiatives/[JIRA-EPIC-KEY]/`)
4. Confirm **Section 3** shows **English (`en`)** as the mandatory Lead Language and your 7 selectable project target languages (**German, Dutch, Swedish, Polish, Czech, Romanian, Italian**). Publish the page.

### 1.3 Create Your Global Glossary & Decision Log Pages
Under `01 — Domain Glossaries & Decision Logs`, create two child pages:
1. **`Global Corporate Glossary & DNT Registry`** — Paste the template from [`../docs/confluence-templates/01-multilingual-glossary-and-dnt.md`](../docs/confluence-templates/01-multilingual-glossary-and-dnt.md) and seed 5–10 core company product names, role titles, and `DNT` terms.
2. **`Learning Design Decision Log (LD-ADRs)`** — Paste the template from [`../docs/confluence-templates/02-learning-design-decisions-adr.md`](../docs/confluence-templates/02-learning-design-decisions-adr.md).

### 1.4 Save Optional Human Space Templates (Recommended)
In **Confluence → Space Settings → Look and Feel → Templates**, save copy-ready templates for:
- **SME Discovery & Gap Brief** ([`../docs/confluence-templates/03-sme-discovery-brief.md`](../docs/confluence-templates/03-sme-discovery-brief.md))
- **Learning Design Specification (LDS)** ([`../docs/confluence-templates/04-learning-design-spec-lds.md`](../docs/confluence-templates/04-learning-design-spec-lds.md))

> **Checkpoint 1:** You now have a live Confluence URL for `00 — L&D Ecosystem Config Index` and `01 — Domain Glossaries & Decision Logs`.

---

## Step 2: Configure Your Jira `LND` Execution Board (15 Minutes)

Jira tracks deliverables and enforces the **`6. Lead Locked`** gate so translations never start against unapproved English drafts. Refer to [`../docs/jira-setup/jira-project-blueprint.md`](../docs/jira-setup/jira-project-blueprint.md) for full details.

1. **Create Project:** In Jira, create a **Kanban** software project named **`L&D Training Production`** with key **`LND`**.
2. **Verify Issue Types:** Ensure **`Epic`**, **`Story`**, and **`Sub-task`** are enabled in Project Settings → Issue Types.
3. **Configure the 8 Board Columns / Workflow Statuses** (Project Settings → Board / Workflow) in this exact left-to-right order:
   1. `Intake`
   2. `Discovery & Spec`
   3. `Ready for Build`
   4. `In Authoring`
   5. `QA & SME Review`
   6. `Lead Locked` *(Hard sign-off gate for English Lead deliverables)*
   7. `Localizing` *(Active only for target languages selected on that project)*
   8. `Published`
4. **Verify Issue Linking:** Confirm standard **`blocks` / `is blocked by`** issue linking is active (Jira Settings → Issues → Issue linking).
5. **No Custom Fields Needed:** All Agents use standard **Jira Labels** (`modality:rise`, `lang:lead-en`, `lang:de-DE`, `lang:nl-NL`, `lang:sv-SE`, `lang:pl-PL`, `lang:cs-CZ`, `lang:ro-RO`, `lang:it-IT`, `i18n:none`, `qa-passed`, `lead-locked`), which work out of the box in Jira!

> **Checkpoint 2:** Your `LND` Kanban board displays all 8 columns from `Intake` to `Published`.

---

## Step 3: Create the SharePoint Folder Convention (5 Minutes)

1. Open your team’s SharePoint library (e.g., `L&D-Production`) and create a root folder named **`Initiatives`**.
2. Inside `Initiatives`, create one `_TEMPLATE-INITIATIVE` folder containing these 4 empty subfolders so IDs can duplicate it in 5 seconds for each new Jira Epic (`[LND-XXX]`):
   - `01-SME-Inputs` *(raw SME slide decks, SOPs, Teams call transcripts)*
   - `02-Authoring-Packs` *(downloadable Rise Magic Import `.docx`, M365 Copilot `.docx` outlines, WalkMe CSVs exported from Agent 3)*
   - `03-Lead-Exports` *(signed-off English Lead SCORM, MP4, PPTX, XLIFF)*
   - `04-Localized-Packages` *(subfolders created only for languages selected on that project, e.g., `de-DE`, `pl-PL`)*

---

## Step 4: Upload All 14 Modular Skills into Langdock (15 Minutes)

All 14 Skills are pre-validated and packaged as upload-ready `.zip` archives inside [`../dist/skills/`](../dist/skills/). *(If you ever edit a `SKILL.md` or bundled `references/*.md` file later, run `python3 scripts/validate_and_package.py` and re-upload the rebuilt `.zip` archive so bundled reference files update cleanly.)*

1. Open **Langdock** in your browser → click **Skills** in the left sidebar.
2. Click **Add Skill** → select **Upload a skill**.
3. Drag and drop each of the **14 `.zip` files** from `dist/skills/` one by one:
   - `pedagogy-and-brand-voice.zip` *(imports `SKILL.md` + `references/modality-decision-matrix.md`)*
   - `domain-glossary-adr.zip`
   - `grill-discovery.zip`
   - `to-sme-questionnaire.zip`
   - `to-learning-spec.zip` *(imports `SKILL.md` + `references/lds-schema.md`)*
   - `to-jira-tickets.zip` *(imports `SKILL.md` + `references/ticket-dependency-rules.md`)*
   - `ld-status-and-handoff.zip`
   - `implement-rise.zip` *(imports `SKILL.md` + `references/rise-block-and-magic-import-guide.md`)*
   - `implement-synthesia.zip` *(imports `SKILL.md` + `references/synthesia-studio-playbook.md`)*
   - `implement-walkme.zip` *(imports `SKILL.md` + `references/walkme-builder-blueprint-guide.md`)*
   - `implement-workshop.zip` *(imports `SKILL.md` + `references/m365-copilot-workshop-prompts.md`)*
   - `qa-review.zip` *(imports `SKILL.md` + `references/modality-and-i18n-qa-rubric.md`)*
   - `localize-pack.zip` *(imports `SKILL.md` + `references/localization-workflows-by-tool.md`)*
   - `retro-improve-ecosystem.zip`
4. **Share with Your L&D Team:** Open each uploaded Skill → click **Share** → grant your **Core L&D Team** group `Viewer` (user) access, and grant 1–2 designated **Ecosystem Stewards** `Editor` access.

> **Important Langdock Rule:** Skills enabled in regular chat do **not** automatically carry over into Agent chats. You will explicitly attach each Skill to its target Agent in Step 5!

---

## Step 5: Build & Wire the 4 Langdock Agents (20 Minutes)

In **Langdock → Agents → Create Agent**, create the 4 specialized Agents using the exact copy-paste specifications in [`../agents/`](../agents/):

| Order | Config File to Copy From | Agent Name | Skills to Attach (`Add skill`) | Integrations & Tools to Enable |
| :--- | :--- | :--- | :--- | :--- |
| **1** | [`01-learning-strategist-and-spec-architect.md`](../agents/01-learning-strategist-and-spec-architect.md) | `L&D Strategist & Spec Architect` | `grill-discovery`, `to-sme-questionnaire`, `to-learning-spec`, `domain-glossary-adr`, `pedagogy-and-brand-voice`, `ld-status-and-handoff` | **Confluence** (R/W), **SharePoint** (R), **Jira** (R + Comment); Tools: `Canvas`, `Create & work with files`, `Search meetings` |
| **2** | [`02-ld-delivery-and-backlog-lead.md`](../agents/02-ld-delivery-and-backlog-lead.md) | `L&D Delivery & Backlog Lead` | `to-jira-tickets`, `ld-status-and-handoff` | **Jira** (R/W + Link + Comment), **Confluence** (R/Update); Tools: `Create & work with files` |
| **3** | [`03-multimodal-content-studio.md`](../agents/03-multimodal-content-studio.md) | `L&D Multimodal Content Studio` | `implement-rise`, `implement-synthesia`, `implement-walkme`, `implement-workshop`, `pedagogy-and-brand-voice`, `ld-status-and-handoff` | **Confluence** (R/W), **Jira** (R/Update + Comment), **SharePoint** (R); Tools: `Canvas`, `Create & work with files` |
| **4** | [`04-qa-localization-and-retro-auditor.md`](../agents/04-qa-localization-and-retro-auditor.md) | `L&D QA, Localization & Retro Auditor` | `qa-review`, `localize-pack`, `retro-improve-ecosystem`, `pedagogy-and-brand-voice`, `domain-glossary-adr`, `ld-status-and-handoff` | **Confluence** (R/W), **Jira** (R/Update + Comment), **SharePoint** (R); Tools: `Canvas`, `Create & work with files` |

For **all 4 Agents**:
1. Under **Knowledge**, attach your Confluence pages `00 — L&D Ecosystem Config Index` and `01 — Domain Glossaries & Decision Logs`.
2. Add the **4 Conversation Starters** listed at the bottom of each Agent spec file.
3. Click **Publish** and share with your **Core L&D Team** group.

---

## Step 6: Run Your First End-to-End Flow ("Zero to Live Module")

Test the complete pipeline on **one real upcoming training request** (e.g., an English Lead Rise 360 module + 2-minute Synthesia video, localized into German and Polish).

### Stage A — Discovery & Grilling (Open `Agent 1`)
1. Create a Jira Epic in `LND` (e.g., `LND-101: New Expense Policy & Tool Rollout` in `1. Intake`) and drop any raw SME decks/SOPs into SharePoint `/Initiatives/LND-101/01-SME-Inputs/` *(or upload them directly into the Agent 1 chat window if SharePoint binary parsing is restricted)*.
2. Open **`L&D Strategist & Spec Architect` (`Agent 1`)** and send:
   > *"Grill me on a new training request for [LND-101]. Read the SME files in SharePoint `/Initiatives/LND-101/01-SME-Inputs/` (or attached here) first. Stakeholders asked for a 30-minute Rise course for managers in UK, Germany, and Poland."*
3. Answer Agent 1’s 2–3 frontier rounds (push back where appropriate, and confirm the target app's **System UI Localization Status** and **Formality Register** for `de-DE` and `pl-PL`!).
4. If domain details are missing, reply: *"Generate the 15-minute `@to-sme-questionnaire` as a downloadable `.docx` file so I can send it to our SME."*
5. Once SME answers are back, tell Agent 1:
   > *"Draft the Confluence Learning Design Spec (`@to-learning-spec`) for [LND-101] with English as Lead Language and German + Polish as project target languages, plus any Glossary/DNT rows."*
6. Inspect the preview in Canvas → reply **`Publish LDS to Confluence`** (Two-Step Commit: Agent 1 automatically creates the `[LND-101] <Initiative Name>` parent page under `02 — Training Initiatives` if it doesn't exist yet, then publishes `[LND-101] Learning Design Specification (LDS) — <Title>`). Get Sponsor + SME sign-off on the Confluence LDS page!

### Stage B — Ticket Decomposition (Open `Agent 2` in a Fresh Chat)
1. Open **`L&D Delivery & Backlog Lead` (`Agent 2`)** and send:
   > *"Read the approved Confluence LDS for [LND-101] and preview the full Jira Story, English Lead, German/Polish Localization, and dependency breakdown."*
2. Verify the preview table shows English Lead stories (`lang:lead-en`) **blocking** the `de-DE` & `pl-PL` Localization stories (`6. Lead Locked` gate), with exact modality-suffixed Storyboard titles (`— Synthesia Script`, `— Rise 360 Storyboard`).
3. Reply **`Create Jira tickets`** (Agent 2 creates the Stories/links and populates **Section 8: Jira Deliverables & Traceability Index** on your Confluence LDS).

### Stage C — Modality Authoring & Tool Packs (Open `Agent 3` — One Fresh Chat per Ticket!)
1. **For Synthesia (`[LND-102]`):** Open a fresh chat in **`L&D Multimodal Content Studio` (`Agent 3`)**:
   > *"Pick up Jira Story [LND-102] (Synthesia Lead EN): read its LDS + Glossary, draft the 135-WPM scene script (with Universal Storyboard Header), and generate the Synthesia Studio prompt pack."*
   - Confirm **`Publish to Confluence`** (`[LND-102] <Title> — Synthesia Script`).
2. **For Articulate Rise 360 (`[LND-103]`):** Open a **new** fresh chat in **`Agent 3`**:
   > *"Pick up Jira Story [LND-103] (Rise 360 Lead EN): draft the Confluence Block Storyboard and export the clean downloadable Magic-Import `.docx` + inline Rise AI prompts."*
   - Confirm **`Publish to Confluence`** (`[LND-103] <Title> — Rise 360 Storyboard`) and download `[LND-103]-Rise-Magic-Import.docx` from chat (save a copy to SharePoint `/02-Authoring-Packs/`).
   *(Follow the exact same pattern for **WalkMe** `[LND-104]` using the Editor Blueprint + downloadable `.csv` or **Workshop** `[LND-105]` using downloadable `.docx` files + M365 Copilot `Create presentation from file` in PowerPoint!)*

### Stage D — Fresh-Context QA, Remediation Loop, `Lead Locked` Gate & Localization (Open `Agent 4`)
1. **Pre-SME Audit & Remediation Loop:** Open **`L&D QA, Localization & Retro Auditor` (`Agent 4`)** in a fresh chat *before* inviting SME review:
   > *"Run a fresh-context `@qa-review` on Confluence Storyboard [LND-103] against LDS [LND-101] and our Glossary."*
   - **If `Verdict = Needs Targeted Revisions`:** Apply Agent 4's **Concrete Rewrites** in **Agent 3** (or Canvas) to update both the Confluence Storyboard and the downloadable `[LND-103]-Rise-Magic-Import.docx` file. Once zero `Blockers` remain (`Verdict = Ready for SME Review`), upload `[LND-103]-Rise-Magic-Import.docx` into **Rise 360 Magic Import**, paste inline Scenario/Quiz prompts into Articulate AI Assistant, and move `[LND-103]` to **`5. QA & SME Review`** (`qa-passed`).
2. **Hard Sign-Off Gate:** Once your SME approves the English Lead build, move `[LND-102]` and `[LND-103]` to **`6. Lead Locked`** on your Jira board.
3. **Per-Project Localization (1 Language per Turn):** In **`Agent 4`**, send:
   > *"English Lead Story [LND-103] is now `Lead Locked`. Generate the `@localize-pack` for this project's selected languages (`de-DE`, `pl-PL`) one language per turn, enforcing our Glossary and DNT Registry."*
   - Review and publish `[LND-106] <Title> — Localization Pack (de-DE)` first, then reply `next: pl-PL` to generate and publish `[LND-106] <Title> — Localization Pack (pl-PL)` with zero token truncation!
4. **Continuous Improvement (`@retro-improve-ecosystem`):** After publishing, run a 5-minute retro in **`Agent 4`** to capture any reusable `SKILL.md` refinements!

---

## Quick Troubleshooting Reference

| Symptom | Root Cause | 1-Minute Fix |
| :--- | :--- | :--- |
| Agent doesn't follow a Skill's formatting rules | Skill was only enabled in regular chat, not attached to the Agent | Open **Agent → Edit → Skills row → Add skill** and attach the Skill directly |
| Teammate sees *"No access to page/integration"* | Confluence/SharePoint permissions or personal OAuth not connected | Have teammate connect their Confluence/Jira/M365 OAuth in **Langdock → Settings → Connections** (or drop SME files directly into chat) |
| Rise Magic Import turns `[BO-1]` or `[Alt-text]` into course paragraphs | Uploaded the Confluence Storyboard instead of the clean Magic-Import file | Always upload the stripped **`[JIRA-KEY]-Rise-Magic-Import.docx`** file downloaded from chat in Deliverable B |
| Agent tries to localize into unselected languages or truncates multi-language tables | LDS `Project Target Languages` left ambiguous or multiple languages requested in 1 turn | Fill in exact project target languages in the LDS and generate **1 language per turn** in `@localize-pack` |
| Edited a `references/*.md` file in Git but Langdock Agent still uses old rubric | Pasted only `SKILL.md` text in Langdock UI instead of re-uploading the `.zip` bundle | Run `python3 scripts/validate_and_package.py` and re-upload `dist/skills/<slug>.zip` via **Upload a skill** |
