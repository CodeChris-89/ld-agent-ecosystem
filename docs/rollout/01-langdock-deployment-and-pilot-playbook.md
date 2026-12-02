# Admin Deployment & 2-Week Pilot Playbook

Step-by-step setup guide to stand up the entire L&D Agent & Skill Ecosystem across **Confluence**, **SharePoint** (including two SharePoint lists for work tracking), and **Langdock** in ~60–90 minutes, followed by a structured pilot modeled on Matt Pocock’s team adoption methodology.

---

## Part 1: One-Time Ecosystem Bootstrap ("The Setup Step")

### Step 1: Stand Up the Confluence `CST` Space (15 mins)
1. Create (or designate) your Confluence Space (`CST`) with three top-level parent pages:
   - `00 — L&D Ecosystem Config Index` *(paste from `docs/confluence-templates/00-space-architecture-and-config-index.md` and fill in your live URLs/Space IDs)*
   - `01 — Domain Glossaries & Decision Logs` *(create `Global Corporate Glossary & DNT Registry` and `Learning Design Decision Log` from templates `01` and `02`)*
   - `02 — Training Initiatives`
2. Save templates `03` (*SME Discovery Brief*) and `04` (*Learning Design Spec*) as native **Confluence Space Templates** for human inspection alongside agent creation.

### Step 2: Create the Two SharePoint Lists (30 mins)
1. On the L&D SharePoint site (`/Sites/LD-Production`), create the lists **`L&D Initiatives`** and **`L&D Work Items`** with the columns in `docs/sharepoint-tracker/01-sharepoint-lists-blueprint.md` (section 1).
2. Statuses (choice columns): initiatives `To Do` → `In Progress` → `In Review` → `Done`; work items `Refined` → `In Progress` → `In Review` → `Done`, plus `To Do` and `Blocked`. The English sign-off gate is `Done` + `Lead locked` = Yes (section 2 of the blueprint).
3. Add the views (*Board*, *My items*, *Blocked*, *By initiative*, *Translations waiting*) and give every ID **Edit** permission on both lists.
4. *Optional:* build the Power Automate flow that moves translation items from `Blocked` to `To Do` when their English items are locked (section 6; Standard connectors only).
5. Add both list URLs to `00 — L&D Ecosystem Config Index`.

### Step 3: Upload the 17 Modular Skills into Langdock (15 mins)
1. Run `python3 scripts/validate_and_package.py` to generate `.zip` archives in `dist/skills/`.
2. In **Langdock → Skills → Add Skill → Upload a skill**, drag in each `.zip` bundle from `dist/skills/`:
   - **Single-file skills** (`grill-discovery`, `to-sme-questionnaire`, `ld-status-and-handoff`, `domain-glossary-adr`, `retro-improve-ecosystem`, `whats-next`) import their `SKILL.md` metadata and instructions directly.
   - **Reference-bundled skills** (`init-project`, `pedagogy-and-brand-voice`, `to-learning-spec`, `to-work-items`, `implement-rise`, `interactive-code-and-visuals`, `implement-synthesia`, `implement-walkme`, `implement-workshop`, `qa-review`, `localize-pack`) import `SKILL.md` **plus** their `references/*.md` rubrics, project hub templates, HTML/SVG starter templates, and prompt playbooks automatically!
3. Share all 17 Skills with your **Core L&D Group** (`Viewer` for team members, `Editor` for designated Skill Stewards).
   - *Optional Power-User Boost:* Enable `pedagogy-and-brand-voice` and `grill-discovery` in regular chat for L&D team members so `@grill-discovery` is also reachable outside Agents.

### Step 4: Configure the 4 Langdock Agents (20 mins)
Create Agents 1–4 using the exact specs in `agents/01-*.md` through `agents/04-*.md`:
1. Paste Name, Description, and System Instructions.
2. Attach each Agent's listed **Skills** in the `Skills` row (remember: workspace chat skills do *not* auto-carry into Agent chats unless explicitly attached on the Agent!).
3. Attach Confluence `00 — L&D Ecosystem Config Index` and `01 — Domain Glossaries & Decision Logs` as **Knowledge Bases**.
4. Toggle exact **Confluence** and **SharePoint** integration actions (SharePoint list actions to create, read and update list items on **Agent 1** for the initiative row `CST-XXX` and on **Agent 2** for work items; read and update only on **Agents 3 and 4**), plus built-in tools (`Canvas`, `Create & work with files`, `Search meetings`).

---

## Part 2: Running a High-Signal 2-Week Pilot

Do **not** roll out all 5 modalities across 10 projects on Day 1. Pick **one real upcoming blended initiative** (English Lead + 1–2 selected project languages from `{German, Dutch, Swedish, Polish, Czech, Romanian, Italian}`, e.g., *Rise 360 with 1–2 Signature HTML Code Blocks + Synthesia + Takeaway Interactive Job Aid in English Lead + `de-DE` & `pl-PL`*) and walk it end-to-end:

### Day-by-Day Flow on Your Pilot Module
1. **Project Init & Discovery (`Agent 1`):** Drop raw stakeholder notes + SharePoint SME decks into Agent 1 → run `@init-project` to check Confluence and `L&D Initiatives` for overlapping training, create initiative row `CST-001`, and scaffold the cross-linked Confluence Initiative Hub under `02 — Training Initiatives` → continue straight into 2–3 rounds of `@grill-discovery` (confirming English Lead, selected project languages, Pedagogical Lesson Blueprints, and Signature Interaction opportunities) → export `@to-sme-questionnaire` for async SME validation → publish `[CST-001] Learning Design Spec` and Glossary/DNT rows to Confluence. *(Optional: test a quick interactive concept in Agent 3's Sandbox Prototype Mode in Canvas anytime!)*
2. **Backlog (`Agent 2`):** Point Agent 2 at the approved Confluence LDS → inspect preview table → confirm `@to-work-items` creation (verifying every translation item is `Blocked` by its English Lead item).
3. **Authoring (`Agent 3` — Fresh Chat per Work Item):**
   - Open a fresh chat in Agent 3 for `DEL-01` (Synthesia, Lead EN) → publish Confluence Script + paste into Synthesia Studio.
   - Open a fresh chat in Agent 3 for `DEL-02` (Rise 360, Lead EN) → run Pass 1 in Canvas (Lesson Blueprints + playable zero-CDN `.html` Code Block prototypes) → compile Pass 2 (Confluence Storyboard with Appendix HTML + upload stripped `.docx` into Rise **Magic Import** + paste `.html` files into Rise `Code` Blocks per the Insertion Manifest + run inline Rise AI prompts).
4. **Fresh-Session QA, Remediation & Localization (`Agent 4`):**
   - Audit each English Lead Confluence Storyboard (including Appendix `.html` Code Blocks/Job Aids) via `@qa-review` *before* building/sending to the SME; if `Blockers` are flagged, apply the Concrete Rewrites in Agent 3/Canvas first until `@qa-review` passes (`QA passed` = Yes).
   - Once SME signs off (`Done` + `Lead locked` = Yes in `L&D Work Items`), run `@localize-pack` in Agent 4 **one language per turn** for the project’s selected languages (exporting ready-to-paste `COPY`-translated `.html` files alongside native localization tables).
5. **Retro (`Agent 4`):** Run `@retro-improve-ecosystem`, apply approved diffs to this Git repository, re-run `python3 scripts/validate_and_package.py`, and re-upload the rebuilt `dist/skills/<slug>.zip` archives in Langdock (especially whenever bundled `references/*.md` files change).

### 4 Metrics That Prove Real Value (Track During Pilot)
1. **SME Rework Cycles:** Did settling `BO-*` and Glossary/DNT in the LDS cut late-stage Review 360 / SME rewrite rounds?
2. **Handoff Continuity:** Could a second ID (or fresh Agent 3/4 session) execute a work item from its links alone without a 30-minute verbal briefing?
3. **Last-Mile Build Time:** Minutes spent converting Agent 3's Execution Pack into a working Rise draft, Synthesia video, WalkMe flow, or M365 PowerPoint deck.
4. **Localization Cleanliness:** Zero clipped buttons/balloons or mistranslated `DNT` UI strings in target locales.
