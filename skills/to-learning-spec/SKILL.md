---
name: To Learning Design Spec (Confluence)
slug: to-learning-spec
description: Use when discovery is settled and the Learning Design Specification (LDS) for a CST-XXX initiative should be written or updated in Confluence: business problem, audience, observable BO-* objectives, the DEL-* modality table with learner tasks and the Learning Path chunk map, content outline, localization and accessibility contract, and definition of done. Trigger on "write the spec", "draft the LDS", "turn the discovery notes into a blueprint", or when grill-discovery ends with no blocking SME gaps. Comes before work items and storyboards.
---

# To Learning Design Spec (`to-learning-spec`)

Modeled on Matt Pocock’s `/to-spec` skill.

The **Learning Design Specification (LDS)** in Confluence is the single contract governing `@to-work-items`, `@implement-*`, `@qa-review`, and `@localize-pack`. An Instructional Designer, SME, or fresh Langdock Agent reading the LDS cold—with zero chat history—must know **why** the initiative exists, **what** observable behaviors (`BO-*`) it drives, **which** modalities (`DEL-*`) are being built, and **how** quality and localization are verified.

---

## 1. Pre-Flight Readiness Check

Before drafting the LDS:
1. Read Confluence `00 — L&D Ecosystem Config Index`, relevant `Domain Glossaries`, `LD-ADRs`, and any `[CST-XXX] SME Discovery & Gap Brief`.
2. **Refuse to Hallucinate Policy or Scope:** If critical prerequisites are missing (e.g., no observable behavioral objective, unknown audience, or unresolved modality conflicts), stop and ask 2–3 targeted clarifying questions—or mark explicit **`[OPEN BLOCKER — Owner: <Name>]`** callouts rather than inventing rules.

---

## 2. Required LDS Structure

Follow the exact schema in `references/lds-schema.md`:
1. **Metadata Table:** Spec Status (`Draft` | `In Review` | `Approved`), Initiative Key (`[CST-XXX]`), Sponsor, Lead SME, ID, **Lead Language (`English (en)` — always fixed)**, **Project Target Languages** (`None — English Only` or per-project subset selected from `German`, `Dutch`, `Swedish`, `Polish`, `Czech`, `Romanian`, `Italian`), Launch Date, Glossary/ADR links, SharePoint Folder path.
2. **Business Problem & Behavioral Outcome:** Change driver, target Kirkpatrick L4 KPI, and explicit **Non-Training Dependencies / Out of Scope**.
3. **Audience Persona & Context:** Segments, headcount/regions, prior knowledge, device/time constraints.
4. **Measurable Learning Objectives (`BO-1`, `BO-2`, ...):** Active Bloom's verb + condition + criterion, paired with the *Real-World Mistake Addressed* and *Verification Method*. (Zero "understand" or "know" verbs!)
5. **Blended Modality Architecture Table (`DEL-01`, `DEL-02`, ...):** Deliverable ID, Title, Modality (`Rise` | `Synthesia` | `WalkMe` | `Workshop` | `Job aid`), **Learner Task**, **Learning Path** (`PATH-*` or `—`), Target Segment, Seat Time/Length, `BO-*` trace, and Delivery/Embed target. Ensure zero redundant click-path tutorials across modalities, and prefer standalone `Job Aid` (Modality `Job aid`) or `WalkMe` when moment-of-need reference beats seat time.
   - **Chunking Rule (Mandatory):** Apply `pedagogy-and-brand-voice` rule 6. No self-paced e-learning may exceed **15 minutes** [G1] (hard ceiling: 20 minutes [G2]), and each one covers exactly **one learner task**. If the training is larger, split it into one `DEL-*` per learner task, group them under a Learning Path, and add the **Learning Path & Chunk Map** (Section 4a of the schema) showing the order, the natural break at the end of each chunk, and the total path time. Never write one `DEL-*` for a 90-minute course and leave the split to ticketing.
6. **Component-by-Component Content Outline:** Concise blueprint per `DEL-*` (scene count & WPM budget for Synthesia; **Pedagogical Lesson Blueprint** + native block mix + **1–2 [G14] Signature HTML `Code` Blocks / SVG Visual Explainers** for Rise; URL, mechanism mix & Goal metric for WalkMe; timing arc, interactive case boards/takeaway aids & M365 kit list for Workshop; decision/triage matrix & `@media print` layout for standalone `Job Aid`).
7. **Localization, Accessibility & Compliance Contract:** WCAG 2.1 AA requirements, explicit list of target languages selected for *this* project (post–`Lead Locked` English sign-off), **System UI Localization Status** (`Localized UI` vs. `English-only DNT`), **Formality & Grammatical Gender Register** per selected language (`Du/Sie`, `je/u`, `tu/voi/Lei`, `Ty/Vy`, etc.), per-modality localization method (including top-of-file `COPY` JSON string isolation for any HTML Code Blocks, SVG Visual Explainers, or Interactive Job Aids), and compliance gates.
8. **Definition of Done & Approval Sign-Off Checklist.**
9. **Work Items & Traceability Index Table:** Structured placeholder table ready for **Agent 2 (`@to-work-items`)** to populate with live work item keys, `Languages`, Lead Lock (`Done` + `Lead locked`) `Blocked by` dependencies, and exact Confluence Storyboard titles.

---

## 3. Two-Step Commit Protocol (Confluence Write Gate)

1. Draft the complete LDS in chat / Canvas first and highlight any new Glossary terms or `LD-ADR` records that should be saved alongside it.
2. State the exact target Confluence parent page (`02 — Training Initiatives / [CST-XXX] <Initiative Name>`) and page title (`[CST-XXX] Learning Design Specification (LDS) — <Title>`). Note that if the `[CST-XXX] <Initiative Name>` parent page does not exist yet under `02 — Training Initiatives`, you will create that parent page first upon confirmation.
3. Wait for explicit confirmation (e.g., *"Publish LDS to Confluence"*) before calling Confluence create/update actions. Once published, return the live Confluence URL.

---

## Next Step

Next: Send the LDS to the Sponsor and Lead SME and move the initiative to `In Review`. Once it is approved, cut it into learner-task slices with `@to-work-items` in Agent 2. Not sure where an item stands? Run `@whats-next` with its key.
