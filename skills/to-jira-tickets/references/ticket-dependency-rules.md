# Jira Ticket Granularity, Labels & Dependency Rules (`to-jira-tickets` Reference)

## 1. Standard Labels Matrix

| Dimension | Allowed Labels |
| :--- | :--- |
| **Modality** | `modality:spec`, `modality:rise`, `modality:synthesia`, `modality:walkme`, `modality:workshop`, `modality:localization` |
| **Language** | `lang:master-en`, `i18n:none`, `lang:de-DE`, `lang:fr-FR`, `lang:es-ES`, `lang:pt-BR`, `lang:zh-CN`, `lang:ja-JP` |
| **Readiness / Gate** | `needs-sme-input`, `ready-for-agent`, `qa-passed`, `master-locked` |

---

## 2. Canonical Dependency Patterns (`blocks`)

```text
[Spec Story: LDS Sign-Off]
   ├── blocks ──► [DEL-01][Synthesia] Overview Video (Master EN)
   │                 ├── blocks (final embed only) ──► [DEL-02][Rise] Core Module (Master EN)
   │                 └── blocks (Master Locked gate) ──► [DEL-01][Localization] Overview Video (DE/FR/ES)
   │
   ├── blocks ──► [DEL-02][Rise] Core Module (Master EN)
   │                 └── blocks (Master Locked gate) ──► [DEL-02][Localization] Core Module (DE/FR/ES)
   │
   ├── blocks ──► [DEL-03][WalkMe] In-App Flow (Master EN)
   │                 └── blocks (Master Locked gate) ──► [DEL-03][Localization] In-App Flow (DE/FR/ES)
   │
   └── blocks ──► [DEL-04][Workshop] Manager Clinic Kit (Master EN)
                     └── blocks (Master Locked gate) ──► [DEL-04][Localization] Manager Clinic Kit (DE/FR/ES)
```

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
- [ ] SME factual sign-off recorded (`Master Locked` before localization starts)
```
