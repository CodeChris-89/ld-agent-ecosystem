# Work Item Granularity, Columns & Dependency Rules (`to-work-items` Reference)

Work items live in the SharePoint list **`L&D Work Items`**; each belongs to one row in **`L&D Initiatives`** (`Initiative` lookup). Full column list: `docs/sharepoint-tracker/01-sharepoint-lists-blueprint.md`.

## 1. Columns You Set

| Column | Allowed Values |
| :--- | :--- |
| **`Type`** | `Lead EN`, `Translation` |
| **`Modality`** | `Rise`, `Synthesia`, `WalkMe`, `Workshop`, `Job aid`, `Localization` |
| **`Languages`** | `en` on Lead EN items. Translation items: the project's selected locales from `de-DE`, `nl-NL`, `sv-SE`, `pl-PL`, `cs-CZ`, `ro-RO`, `it-IT`. English-only projects (initiative `Languages` = `en` only) get no translation items. |
| **`Path`** / **`Path order`** | `path-01`, `path-02`, … and the chunk position, on every chunk or slice item of one training (from LDS Section 4a) |
| **Gate columns (Yes/No)** | `Needs SME input`, `QA passed`, `Lead locked`, `Published` (all start as No) |
| **`Blocked by`** | Keys of upstream work items (lookup, multiple) |

**Statuses:** Initiatives use `To Do` → `In Progress` → `In Review` → `Done`. Work items use `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done`. New English Lead items start as `Refined`; new translation items start as `Blocked`. **Lead Lock** = English item `Done` + `Lead locked` = Yes.

**Keys:** initiative `CST-XXX` (e.g., `CST-007`); work items `CST-XXX-NN` (e.g., `CST-007-03`), numbered per initiative.

---

## 2. Canonical Dependency Patterns (`Blocked by`)

The initiative row (`CST-XXX`) moves `To Do` (Intake) → `In Progress` (Discovery & Spec) → `In Review` (LDS approval). Once the Confluence LDS is approved, `@to-work-items` creates the work items below (no separate "spec" item):

```text
[Initiative CST-XXX: Confluence LDS Approved]
   ├── creates ──► CST-XXX-01 [DEL-01][Synthesia] Overview Video (Lead EN)
   │                 ├── final export before ──► CST-XXX-02 final SCORM publish (noted in both briefs)
   │                 └── Blocked by of ──► CST-XXX-05 [DEL-01][Localization] Overview Video (<Selected Locales>)
   │
   ├── creates ──► CST-XXX-02 [DEL-02][Rise] Core Module (Lead EN)
   │                 └── Blocked by of ──► CST-XXX-06 [DEL-02][Localization] Core Module (<Selected Locales>)
   │
   ├── creates ──► CST-XXX-03 [DEL-03][WalkMe] In-App Flow (Lead EN)
   │                 └── Blocked by of ──► CST-XXX-07 [DEL-03][Localization] In-App Flow (<Selected Locales>)
   │
   └── creates ──► CST-XXX-04 [DEL-04][Workshop] Manager Clinic Kit (Lead EN)
                     └── Blocked by of ──► CST-XXX-08 [DEL-04][Localization] Manager Clinic Kit (<Selected Locales>)
```
*(Omit the `[Localization]` items entirely on English-only projects.)*

### Large Training Split into a Learning Path (Learner-Task Slices)

A 90-minute request becomes a path of e-learnings of max 15 minutes each [G1], one per learner task. Each chunk item is a vertical slice that can be built and released on its own:

```text
[Initiative CST-XXX: Confluence LDS Approved]
   ├── creates ──► CST-XXX-01 [DEL-02.1][Rise] Raise a Purchase Request (Lead EN)   Path path-01 · 1 · 12 min
   ├── creates ──► CST-XXX-02 [DEL-02.2][Rise] Pick the Right Supplier (Lead EN)    Path path-01 · 2 · 15 min
   ├── creates ──► CST-XXX-03 [DEL-02.3][Rise] Route a Policy Exception (Lead EN)   Path path-01 · 3 · 14 min
   │                 (slices build in parallel; set Blocked by between slices only for a shared asset)
   └── CST-XXX-04 [PATH-01][Localization] Procurement Path (<Selected Locales>)
                     Blocked by: CST-XXX-01, -02, -03 (each Done + Lead locked)
```

When the LDS already lists one `DEL-*` per learner task, use the normal `[DEL-XX]` titles with `Path` set. Use `[DEL-XX.N]` slice numbering only when cutting an oversized deliverable in the list (option b of the Chunking Check).

---

## 3. Brief Template (`Brief` column)

```markdown
## Context & Canonical Pointers
- Initiative: CST-XXX <Initiative Title>
- Confluence LDS: <URL>
- Deliverable ID in LDS: <DEL-XX>
- Glossary & DNT: <URL>
- SharePoint folder: /Sites/LD-Production/Initiatives/CST-XXX/ (or upload/download files directly in Langdock chat)

## Scope
- Modality: <Articulate Rise 360 | Synthesia | WalkMe | Workshop | Interactive Job Aid | Localization Pack>
- Languages: <en | selected target locales>
- Audience: <Segment>
- Objectives: <BO-1, BO-2>
- Learner task: <the one job task the learner can do after this e-learning>
- Learning Path & order: <path-01, chunk 2 of 6 | none>
- Seat time: <length, max 15 min for self-paced [G1] e-learning>

## Deliverable Contract
1. Confluence page: [CST-XXX-NN] <Title> — <Rise 360 Storyboard | Synthesia Script | WalkMe Blueprint | Workshop Blueprint | Interactive Job Aid Blueprint | Localization Pack (<Locale>)>
2. Tool Execution Pack: <downloadable file generated in chat (.docx/.md/.csv/.html) + Code Block Insertion Manifest / inline prompts saved to SharePoint /02-Authoring-Packs/>
3. Built asset: <Review 360 / Synthesia URL / WalkMe editor flow / SharePoint PPTX or HTML Job Aid> → `Asset link` column

## Dependencies
- Blocked by: <keys or none>
- Blocks: <downstream keys>

## Steps
- [ ] Prototype signature interactions (Canvas) & draft Storyboard + Execution Pack (Agent 3)
- [ ] Fresh-context @qa-review & remediation (Agent 4) → `QA passed` = Yes
- [ ] Build asset in <authoring tool> & SME sign-off → `Done` + `Lead locked` = Yes

## Acceptance Criteria & QA Gate
- [ ] All mapped BO-* objectives include active decision/practice (no passive info dumps or cookie-cutter monotony)
- [ ] Seat time within 15 minutes [G1], one learner task, and ends at a natural break (recap + "next up") with its own completion
- [ ] Terms and UI strings match the Confluence Glossary & DNT Registry (and any custom .html Code Blocks/Job Aids isolate 100% of strings in a top-of-file COPY JSON object)
- [ ] Localization headroom respected (+30% [G9] char buffer; ≤135 WPM [G6] spoken script)
- [ ] Passed fresh-context @qa-review audit in Agent 4 (`QA passed` = Yes, zero Blockers, before SME review)
- [ ] SME factual sign-off recorded (`Done` + `Lead locked` = Yes before any selected translation starts)
```
