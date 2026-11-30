# Jira Ticket Granularity, Labels & Dependency Rules (`to-jira-tickets` Reference)

## 1. Standard Labels Matrix

| Dimension | Allowed Labels |
| :--- | :--- |
| **Modality** | `modality:rise`, `modality:synthesia`, `modality:walkme`, `modality:workshop`, `modality:job-aid`, `modality:localization` |
| **Language** | Mandatory Lead: `lang:lead-en` (plus `i18n:none` if English-only); Per-Project Options: `lang:de-DE`, `lang:nl-NL`, `lang:sv-SE`, `lang:pl-PL`, `lang:cs-CZ`, `lang:ro-RO`, `lang:it-IT` |
| **Learning Path** | `path:<path-id>` (e.g., `path:path-01`) on every chunk or slice Story of one training, from LDS Section 4a |
| **Readiness / Gate** | `needs-sme-input`, `ready-for-agent`, `qa-passed`, `lead-locked` |

**Statuses:** Epics use `To Do` → `In Progress` → `In Review` → `Done`. Stories use `To Do`, `Refined`, `In Progress`, `In Review`, `Blocked`, `Done`. New English Lead Stories start as `Refined`; new Localization Stories start as `Blocked`. **Lead Lock** = English Story `Done` + label `lead-locked`.

---

## 2. Canonical Dependency Patterns (`blocks`)

The **Parent Epic (`[LND-XXX]`)** moves `To Do` (Intake) → `In Progress` (Discovery & Spec) → `In Review` (LDS approval). Once the Confluence LDS is approved, `@to-jira-tickets` fans out the deliverable Stories below (do not create a separate `modality:spec` Story):

```text
[Parent Epic LND-XXX: Confluence LDS Approved]
   ├── fans out ──► [DEL-01][Synthesia] Overview Video (Lead EN)
   │                 ├── blocks (final embed only) ──► [DEL-02][Rise] Core Module (Lead EN)
   │                 └── blocks (Lead Lock: Done + lead-locked) ──► [DEL-01][Localization] Overview Video (<Selected Project Locales>)
   │
   ├── fans out ──► [DEL-02][Rise] Core Module (Lead EN)
   │                 └── blocks (Lead Lock: Done + lead-locked) ──► [DEL-02][Localization] Core Module (<Selected Project Locales>)
   │
   ├── fans out ──► [DEL-03][WalkMe] In-App Flow (Lead EN)
   │                 └── blocks (Lead Lock: Done + lead-locked) ──► [DEL-03][Localization] In-App Flow (<Selected Project Locales>)
   │
   └── fans out ──► [DEL-04][Workshop] Manager Clinic Kit (Lead EN)
                     └── blocks (Lead Lock: Done + lead-locked) ──► [DEL-04][Localization] Manager Clinic Kit (<Selected Project Locales>)
```
*(Note: Omit the `[Localization]` branch entirely on projects where `Project Target Languages = None (English Only)`.)*

### Large Training Split into a Learning Path (Learner-Task Slices)

A 90-minute request becomes a path of e-learnings of max 15 minutes each, one per learner task. Each chunk Story is a vertical slice that can be built and released on its own:

```text
[Parent Epic LND-XXX: Confluence LDS Approved]
   ├── fans out ──► [DEL-02.1][Rise] Raise a Purchase Request (Lead EN)        path:path-01  12 min
   ├── fans out ──► [DEL-02.2][Rise] Pick the Right Supplier (Lead EN)         path:path-01  15 min
   ├── fans out ──► [DEL-02.3][Rise] Route a Policy Exception (Lead EN)        path:path-01  14 min
   │                 (slices build in parallel; link `blocks` only for a shared asset)
   └── all slices block (Lead Lock: Done + lead-locked) ──► [PATH-01][Localization] Procurement Path (<Selected Project Locales>)
```

When the LDS already lists one `DEL-*` per learner task, use the normal `[DEL-XX]` summaries with the `path:*` label. Use `[DEL-XX.N]` slice numbering only when cutting an oversized deliverable in Jira (option b of the Chunking Check).

---

## 3. Story Description Markdown Template

```markdown
## Context & Canonical Pointers
- **Parent Epic:** [LND-XXX] <Initiative Title>
- **Confluence LDS URL:** <URL>
- **Deliverable ID in LDS:** <DEL-XX>
- **Domain Glossary & DNT URL:** <URL>
- **SharePoint Source Folder:** </Sites/LD-Production/Initiatives/LND-XXX/> (or upload/download files directly in Langdock Chat)

## Scope & Behavioral Alignment
- **Modality:** <Articulate Rise 360 | Synthesia | WalkMe | Workshop | Interactive Job Aid | Localization Pack>
- **Language Scope:** <Lead EN (lang:lead-en) | Selected Target Locales from de-DE, nl-NL, sv-SE, pl-PL, cs-CZ, ro-RO, it-IT>
- **Target Audience:** <Segment>
- **Traces to Objectives:** <BO-1, BO-2>
- **Learner Task:** <The one job task the learner can do after this e-learning>
- **Learning Path & Order:** <PATH-01, chunk 2 of 6 | None>
- **Target Seat Time / Length:** <Length, max 15 min for self-paced e-learning>

## Deliverable Contract
1. **Confluence Storyboard / Blueprint Page:** `[<JIRA-KEY>] <Title> — <Rise 360 Storyboard | Synthesia Script | WalkMe Blueprint | Workshop Blueprint | Interactive Job Aid Blueprint | Localization Pack (<Locale>)>`
2. **Tool-Native Execution Pack:** <Downloadable file generated in chat (.docx/.md/.csv/.html) + Code Block Insertion Manifest / inline prompts saved to SharePoint /02-Authoring-Packs/>
3. **Built Asset Link:** <Review 360 / Synthesia URL / WalkMe Editor Flow / SharePoint PPTX or HTML Job Aid>

## Dependencies
- **Blocked By:** <Keys or None>
- **Blocks:** <Downstream Keys>

## Acceptance Criteria & QA Gate
- [ ] All mapped `BO-*` objectives include active decision/practice (no passive info-dumps or cookie-cutter monotony)
- [ ] Seat time within 15 minutes, one learner task, and ends at a natural break (recap + "next up") with its own completion
- [ ] Terms and UI strings match Confluence Glossary & DNT Registry (and any custom `.html` Code Blocks/Job Aids isolate 100% of strings in top-of-file `COPY` JSON)
- [ ] Localization headroom respected (+30% char buffer; <=135 WPM spoken script)
- [ ] Passed fresh-context `@qa-review` audit in Agent 4 (`qa-passed` with zero Blockers before SME review)
- [ ] SME factual sign-off recorded (Story `Done` + label `lead-locked` before any selected localization starts)
```
