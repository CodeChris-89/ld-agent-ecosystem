# Jira Ticket Granularity, Labels & Dependency Rules (`to-jira-tickets` Reference)

## 1. Standard Labels Matrix

| Dimension | Allowed Labels |
| :--- | :--- |
| **Modality** | `modality:spec`, `modality:rise`, `modality:synthesia`, `modality:walkme`, `modality:workshop`, `modality:localization` |
| **Language** | Mandatory Lead: `lang:lead-en` (plus `i18n:none` if English-only); Per-Project Options: `lang:de-DE`, `lang:nl-NL`, `lang:sv-SE`, `lang:pl-PL`, `lang:cs-CZ`, `lang:ro-RO`, `lang:it-IT` |
| **Readiness / Gate** | `needs-sme-input`, `ready-for-agent`, `qa-passed`, `lead-locked` |

---

## 2. Canonical Dependency Patterns (`blocks`)

```text
[Spec Story: LDS Sign-Off]
   ├── blocks ──► [DEL-01][Synthesia] Overview Video (Lead EN)
   │                 ├── blocks (final embed only) ──► [DEL-02][Rise] Core Module (Lead EN)
   │                 └── blocks (Lead Locked gate) ──► [DEL-01][Localization] Overview Video (<Selected Project Locales>)
   │
   ├── blocks ──► [DEL-02][Rise] Core Module (Lead EN)
   │                 └── blocks (Lead Locked gate) ──► [DEL-02][Localization] Core Module (<Selected Project Locales>)
   │
   ├── blocks ──► [DEL-03][WalkMe] In-App Flow (Lead EN)
   │                 └── blocks (Lead Locked gate) ──► [DEL-03][Localization] In-App Flow (<Selected Project Locales>)
   │
   └── blocks ──► [DEL-04][Workshop] Manager Clinic Kit (Lead EN)
                     └── blocks (Lead Locked gate) ──► [DEL-04][Localization] Manager Clinic Kit (<Selected Project Locales>)
```
*(Note: Omit the `[Localization]` branch entirely on projects where `Project Target Languages = None (English Only)`.)*

---

## 3. Story Description Markdown Template

```markdown
## Context & Canonical Pointers
- **Parent Epic:** [LND-XXX] <Initiative Title>
- **Confluence LDS URL:** <URL>
- **Deliverable ID in LDS:** <DEL-XX>
- **Domain Glossary & DNT URL:** <URL>
- **SharePoint Source Folder:** </Sites/LD-Production/Initiatives/LND-XXX/>

## Scope & Behavioral Alignment
- **Modality:** <Articulate Rise 360 | Synthesia | WalkMe | Workshop | Localization Pack>
- **Language Scope:** <Lead EN | Selected Target Locales from de-DE, nl-NL, sv-SE, pl-PL, cs-CZ, ro-RO, it-IT>
- **Target Audience:** <Segment>
- **Traces to Objectives:** <BO-1, BO-2>
- **Target Seat Time / Length:** <Length>

## Deliverable Contract
1. **Confluence Storyboard / Blueprint Page:** `[<JIRA-KEY>] <Title> — Storyboard`
2. **Tool-Native Execution Pack:** <Specific pack saved to SharePoint /02-Authoring-Packs/>
3. **Built Asset Link:** <Review 360 / Synthesia URL / WalkMe Editor Flow / SharePoint PPTX>

## Dependencies
- **Blocked By:** <Keys or None>
- **Blocks:** <Downstream Keys>

## Acceptance Criteria & QA Gate
- [ ] All mapped `BO-*` objectives include active decision/practice (no passive info-dumps)
- [ ] Terms and UI strings match Confluence Glossary & DNT Registry
- [ ] Localization headroom respected (+30% char buffer; <=135 WPM spoken script)
- [ ] Passed fresh-context `@qa-review` audit in Agent 4
- [ ] SME factual sign-off recorded (`Lead Locked` before any selected localization starts)
```
