# Canonical LDS Section Schema (`to-learning-spec` Reference)

Use this checklist and Markdown skeleton when generating `[CST-XXX] Learning Design Specification (LDS)` pages in Confluence:

```markdown
# [CST-XXX] Learning Design Specification (LDS) — <Title>

| Metadata Field | Value |
| :--- | :--- |
| **Spec Status** | `Draft` \| `In Stakeholder/SME Review` \| `Approved (Locked for Work Item Breakdown)` |
| **initiative row** | `<CST-XXX>` |
| **Business Sponsor / Approver** | `<Name, Role>` |
| **Lead SME(s)** | `<Name(s)>` |
| **Instructional Designer** | `<Name>` |
| **Lead Language** | `English (en) — Mandatory Lead` |
| **Project Target Languages** | `<None (English Only) \| Subset from: German (de-DE), Dutch (nl-NL), Swedish (sv-SE), Polish (pl-PL), Czech (cs-CZ), Romanian (ro-RO), Italian (it-IT)>` |
| **Target Launch Date** | `<YYYY-MM-DD>` |
| **Linked Glossary & ADRs** | `<Confluence URL>` \| `<LD-ADR IDs>` |
| **SharePoint Source Folder** | `</Sites/LD-Production/Initiatives/CST-XXX/>` |

## 1. Business Problem & Behavioral Outcome
- **Current Operational Pain / Change Driver:**
- **Target Business KPI (Kirkpatrick L4):**
- **Non-Training Dependencies / Out of Scope:**

## 2. Audience Persona & Learning Context
| Segment | Headcount & Regions | Prior Knowledge / Tech Comfort | Work Environment & Constraints |
| :--- | :--- | :--- | :--- |

## 3. Measurable Learning Objectives & Action Map
| ID | Behavioral Objective (Active Verb + Condition + Criterion) | Common Real-World Mistake Addressed | Assessment / Verification Method |
| :--- | :--- | :--- | :--- |

## 4. Blended Modality Architecture
| Deliverable ID | Title | Modality (`Rise` \| `Synthesia` \| `WalkMe` \| `Workshop` \| `Job aid`) | Learner Task (one per self-paced e-learning) | Learning Path | Target Segment | Est. Seat Time / Length (self-paced max 15 min [G1]) | Traces to Objectives | Embed / Delivery Target |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |

### 4a. Learning Path & Chunk Map (Required when self-paced learning totals more than 15 minutes [G1])
> Split by learner task, not by topic. Each chunk is completable in one sitting (max 15 min [G1], hard ceiling 20 min [G2]), stands alone with its own completion, and ends at a natural break (recap + "next up").

| Path ID | Order | Deliverable ID | Learner Task (what they can *do* after this chunk) | Seat Time | Natural Break / Recap at End | Refresher Needed From Earlier Chunk? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `PATH-01` | 1 | `DEL-02` | `<e.g., Raise a purchase request with complete justification>` | `<12 min>` | `<Recap card + "Next up: picking the right supplier">` | `<No>` |
| `PATH-01` | 2 | `DEL-03` | `<e.g., Pick the right supplier tier>` | `<15 min>` | `<...>` | `<1-screen refresher on request fields>` |
| | | | **Total path time** | `<Sum>` | | |

## 5. Component-by-Component Content Outline
### `DEL-01`: <Title> (<Modality>)
- **Core Purpose & Pedagogical Blueprint:** *(e.g., Challenge-First, Worked Example -> Faded Practice, Contrastive Cases, Rapid Triage Drill, Live Case Clinic)*
- **Structure / Lesson / Scene / Step Plan:**
- **Signature Interactive Code Blocks / SVG Visuals (if Rise, Workshop, or Job Aid):** *(e.g., 1–2 [G14] custom HTML `Code` Blocks or HTML/SVG Visual Explainers where native blocks fall short)*
- **Visual, Environment, or Media Inputs Needed:**
- **Modality-Specific Localization Note:** *(including top-of-file `COPY` JSON isolation on any custom `.html` assets)*

## 6. Localization, Accessibility & Compliance Contract
- **Accessibility Bar (WCAG 2.1 AA):**
- **Selected Project Target Languages (Post–`Lead Locked` Gate):**
- **System UI Localization Status (`Localized UI` vs. `English-Only DNT`):**
- **Formality & Grammatical Gender Register per Selected Language:**
- **Per-Modality Localization Plan:**
- **Compliance / Legal Sign-Off Gate:**

## 7. Definition of Done & Approval Sign-Off
- [ ] All `BO-*` objectives use observable active verbs and map to practice
- [ ] Canonical terms, UI localization posture (`DNT` vs. localized), and formality registers added to Confluence Glossary & Section 6
- [ ] Business Sponsor sign-off (`<Name / Date>`)
- [ ] Lead SME sign-off (`<Name / Date>`)

## 8. Work Items & Traceability Index (Populated by Agent 2 `@to-work-items`)
| Deliverable ID | Modality / Type | Work Item Key & Title | Language Scope | Blocked By (Lead Lock: `Done` + `Lead locked`) | Canonical Confluence Storyboard / Pack Title |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `<DEL-01>` | `<Modality>` | `<To be populated by @to-work-items>` | `en` (Lead EN) | `Initiative CST-XXX: LDS Approved` | `[CST-XXX-NN] <Title> — <Rise 360 Storyboard \| Synthesia Script \| WalkMe Blueprint \| Workshop Blueprint \| Interactive Job Aid Blueprint>` |
```
