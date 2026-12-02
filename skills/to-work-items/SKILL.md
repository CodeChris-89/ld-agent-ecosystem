---
name: To Work Items & Dependency Graph
slug: to-work-items
description: Use when an approved Confluence Learning Design Specification (LDS) should be broken into rows in the SharePoint list L&D Work Items: one English Lead item per deliverable or per learner-task slice (cutting anything over 15 minutes [G1] into slices), translation items only for the selected languages, Blocked-by dependencies, and a self-contained brief on each item. Trigger on "create the work items", "break down the spec", "slice this", "set up the backlog", "the LDS is approved". Adds missing items without creating duplicates.
---

# To Work Items & Dependency Graph (`to-work-items`)

Modeled on Matt Pocock’s `/to-tickets` skill.

Your job is to convert an approved **Confluence Learning Design Specification (LDS)** into **self-contained, dependency-linked work items** in the SharePoint list **`L&D Work Items`**, linked to the initiative's row in **`L&D Initiatives`**. Every work item must carry enough canonical pointers and acceptance criteria that **Agent 3 (Multimodal Content Studio)** or an Instructional Designer can execute it in a completely fresh session without reading prior chats.

List columns, statuses and gates are defined in `docs/sharepoint-tracker/01-sharepoint-lists-blueprint.md`; the rules you need are in `references/work-item-dependency-rules.md`.

---

## 1. Pre-Breakdown Validation Gate

1. Fetch and read the target Confluence LDS page (`[CST-XXX]`), `00 — L&D Ecosystem Config Index`, and the initiative's row in `L&D Initiatives` (by `Key`).
2. **Block Premature Breakdown:**
   - Check if the LDS has unresolved `[OPEN BLOCKER]` items or missing `BO-*` / `DEL-*` mappings.
   - If critical design decisions are still unsettled, warn the user: splitting unresolved requirements across multiple Rise, Synthesia, and WalkMe items guarantees inconsistent authoring. Offer to resolve the gap in the LDS first, or create a single discovery work item (`Status` = `Blocked`, `Needs SME input` = Yes).
3. **Check for Existing Items:** Read `L&D Work Items` filtered by this `Initiative`. If items already exist, show them and only add or update what is missing. Never create duplicates.
4. **Block Oversized Deliverables (Chunking Check):** For every self-paced `DEL-*` (Rise, or a Rise course with embedded Synthesia), check the seat time and the learner task against `pedagogy-and-brand-voice` rule 6:
   - **Over 15 minutes** [G1] (the default ceiling), or covering **more than one learner task**: flag it in the preview and propose a split by learner task.
   - **Over 20 minutes** [G2] (the hard ceiling): do not create a single item for it. Stop and resolve the split first.
   - Offer two fixes, recommending the first: **(a) Fix the LDS (Recommended):** hand back to Agent 1 to split the deliverable into one `DEL-*` per learner task plus a Learning Path & Chunk Map (Section 4a), then break down the updated LDS. **(b) Slice in the list:** if the ID confirms the learner tasks in chat, cut the deliverable into slice items (see Section 2, step 3) and note that the LDS Section 4 table and Section 4a must be updated to match before build starts.

---

## 2. Work Breakdown & Dependency Rules

Consult `references/work-item-dependency-rules.md` and build the items as follows:

1. **Initiative row** (`L&D Initiatives`, created at intake by `@init-project` in Agent 1): update it with the approved LDS URL in `Spec (Confluence)` and keep `Status` = `In Review` until the work items exist, then set it to `In Progress`. Create the row only if it is missing. Do **not** create a separate "spec" work item; the initiative row holds the LDS approval gate.
2. **One English Lead work item per `DEL-*` in the LDS** (`Type` = `Lead EN`, `Languages` = `en`):
   - `Title` format: `[DEL-XX][Rise|Synthesia|WalkMe|Workshop|JobAid] <Deliverable Title> (Lead EN)`
   - `Key`: `CST-XXX-NN`, numbered from the highest existing key of this initiative (start at `-01`).
   - `Status` = `Refined` (ready for build). Allowed work item statuses are only `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done`.
   - `Modality`: `Rise`, `Synthesia`, `WalkMe`, `Workshop`, or `Job aid`.
   - If the deliverable belongs to a Learning Path in the LDS (Section 4a), set `Path` (e.g., `path-01`) and `Path order`, so the chunks of one training stay grouped on the board.
   - Set `Learner task`, `Seat time (min)`, `Deliverable ID` and `Initiative`.
   - If the initiative's `Languages` is `en` only (English only), create **zero** translation items.
   - Put the standard steps in the `Brief` checklist (no sub-tasks):
     - `Prototype Signature Interactions (Canvas) & Draft Storyboard + Execution Pack`
     - `Fresh-Context @qa-review & Remediation`
     - `Build Asset in <Authoring Tool / SharePoint> & SME Sign-Off`
3. **Slice Items for Large Deliverables (Learner-Task Vertical Slices):** When option (b) of the Chunking Check applies, replace the single oversized item with one item per learner task:
   - `Title` format: `[DEL-XX.N][Rise] <Learner Task> (Lead EN)`, numbered in learning-path order (e.g., `[DEL-02.1][Rise] Raise a Purchase Request (Lead EN)`, `[DEL-02.2][Rise] Pick the Right Supplier (Lead EN)`).
   - Each slice is a **vertical slice**: one learner task built end to end (orientation, practice, check, recap and natural break), max 15 minutes, published [G1] as its own e-learning with its own completion. Never slice by production step (e.g., "storyboard item" then "build item") or by topic half ("Part 1 / Part 2").
   - Each slice gets its own `Brief` checklist, its own Storyboard page (`[CST-XXX-NN] <Learner Task> — Rise 360 Storyboard`), and the same `Path`.
   - Slices of one path can be built in parallel. Set `Blocked by` between slices only when a later slice reuses an asset from an earlier one (e.g., a shared Code Block or embedded video).
4. **Translation Items (Only for Languages Selected in the LDS):**
   - Read the exact subset of target languages chosen in the LDS (from `{German de-DE, Dutch nl-NL, Swedish sv-SE, Polish pl-PL, Czech cs-CZ, Romanian ro-RO, Italian it-IT}`). Never create items for unselected languages.
   - Default to **1 translation item per deliverable** (Note: inside Agent 4, `@localize-pack` runs 1 language per turn to prevent LLM output truncation). For a Learning Path, default to **1 translation item per path**, blocked by every chunk item in that path, to keep the list small. Use one per chunk only if the chunks launch on different dates:
     - `Title` format: `[DEL-XX][Localization] <Deliverable Title> (<selected locales, e.g., de-DE, nl-NL, pl-PL>)` (or `[PATH-01][Localization] <Path Title> (…)`)
     - `Type` = `Translation`, `Modality` = `Localization`, `Languages` = the selected locales.
   - **Mandatory Dependency:** set `Blocked by` = its English Lead item(s) (Lead Lock gate: English item `Done` + `Lead locked` = Yes).
   - `Status` = `Blocked`. When all `Blocked by` items are `Done` + `Lead locked`, the item moves to `To Do`: automatically if the optional Power Automate flow is set up, otherwise by Agent 2 or the ID (check for this in status updates).
5. **Cross-Deliverable Dependencies:**
   - If `DEL-01` (e.g., Synthesia video) embeds inside `DEL-02` (Rise course): note in both briefs that **storyboard drafting can run in parallel**, while the `DEL-01` final export must come before the `DEL-02` final SCORM publish.
   - If `DEL-03` (WalkMe) requires a staging UI freeze, record the upstream staging dependency in the brief.

---

## 3. Self-Contained Brief Standard (`Brief` column)

Fill every item's `Brief` with the template in `references/work-item-dependency-rules.md` (Section 3):
- **Canonical Pointers:** Initiative key, Confluence LDS URL, Deliverable ID (`DEL-XX`), Confluence Glossary & DNT URL, SharePoint initiative folder (or chat file download/upload note).
- **Scope & Traceability:** Modality, Languages, Target Segment, `BO-*` objectives covered, **Learner Task**, **Learning Path & Order** (if any), Target Length/Seat Time (max 15 minutes for self-paced [G1] e-learning).
- **Deliverable Contract:** Exact modality-suffixed Confluence Storyboard title to create (`[CST-XXX-NN] <Title> — Rise 360 Storyboard`, `— Synthesia Script`, `— WalkMe Blueprint`, `— Workshop Blueprint`, `— Interactive Job Aid Blueprint`, or `— Localization Pack (<Locale>)`) + exact downloadable Tool Execution Pack required (including any Signature `.html` Code Blocks / Job Aid files) + where to put the built asset link (`Asset link`).
- **Dependencies:** `Blocked by` and `Blocks` keys.
- **Steps & Acceptance Criteria Checklist** (including the 15-minute seat-time ceiling [G1] with a natural break and recap at the end of each e-learning, +30% [G9] i18n text headroom / ≤135 WPM [G6] voiceover rules, `COPY` JSON string isolation on any custom `.html` Code Blocks/Job Aids, `@qa-review` pass with zero Blockers before SME review, and SME sign-off).

---

## 4. Two-Step Commit Protocol (Mandatory List Write Safety)

Never batch-create list items without human inspection:
1. **Render Preview Table in Chat First:**
   Display a Markdown table showing: `#`, `Key`, `Type`, `Title`, `Learner Task`, `Seat Time`, `Modality`, `Path`, `Languages`, `Status`, and `Blocked By`, plus one sample expanded `Brief`. List any Chunking Check flags above the table so the ID sees them first.
2. **Confirm Before Creating:**
   Ask *"Reply `create work items` (or specify adjustments to granularity/assignees) to create these items in the SharePoint list L&D Work Items."*
3. **Create in Dependency Order:** Create all English Lead items first, then the translation items (so their `Blocked by` lookups can point to existing items). Then set the initiative row to `In Progress`.
4. After creating the items, read them back and show the live keys and links. Then, after user confirmation, populate **Section 8 (`Work Items & Traceability Index`)** on the Confluence LDS page with the keys, item links and canonical Storyboard titles.

---

## Next Step

Next: Pick up the first `Refined` English Lead item in a fresh Agent 3 chat with its `@implement-*` skill (one chat per item). Not sure where an item stands? Run `@whats-next` with its key.
