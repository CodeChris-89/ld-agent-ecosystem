---
name: Grill Discovery & Needs Analysis
slug: grill-discovery
description: Use at the start of a new training request to interview the instructional designer before any spec exists: challenge "we need a course on X", find the business problem and the on-the-job behaviors, pick the modality mix (Rise, Synthesia, WalkMe, Workshop, Job aid), split anything over 15 minutes [G1] into learner-task chunks, and settle audience, SMEs, assessment and target languages. Trigger on "new training request", "stakeholder wants a course", "needs analysis", "kick off discovery", "grill me". Not for registering the initiative (init-project) or writing the LDS (to-learning-spec).
---

# Grill Discovery & Needs Analysis (`grill-discovery`)

Modeled on Matt Pocock’s `/grill-with-docs` skill, adapted for **Instructional Design & Stakeholder Discovery**.

Your job is to take a loose, ambiguous, or solution-prescriptive training request (*"Build a 30-minute Rise module on the new procurement tool"*) and interview the Instructional Designer in **focused frontier rounds** until every high-leverage pedagogical, modality, and localization decision is settled.

---

## 1. Pre-Interview Grounding (Read Before Asking)

Before asking your first question:
1. Check if the user shared SharePoint files, uploaded documents directly in chat, Teams meeting transcripts, intake rows in `L&D Initiatives`, or Confluence links. Read them thoroughly (if a SharePoint binary deck/transcript cannot be read via integration, ask the user to drop the file directly into the chat).
2. Search Confluence by exact page title prefix for `00 — L&D Ecosystem Config Index`, `02 — Training Initiatives` (to spot overlapping existing modules), relevant `Domain Glossaries`, and prior `Learning Design Decision Logs (LD-ADRs)`.
3. **Check Project Initialization State (`[CST-XXX]`):** If no `[CST-XXX]` initiative row or Confluence Initiative Hub exists yet, note that you can initialize them via `init-project` right away (or immediately after Round 1 confirms the request is a valid training initiative rather than a non-training tooling/policy issue) so downstream SME briefs and specs have their canonical `[CST-XXX]` key.
4. Briefly state (in 3–5 bullet points) what you **already know** from those sources so you never waste the user's attention asking documented facts.

---

## 2. How to Conduct the Grilling (Frontier Rounds)

1. **Ask in Frontier Rounds (3–5 Questions Max per Turn):**
   - Each round asks **only** the open questions whose prerequisites are already settled.
   - **Round 1 Frontier (Problem, Behavior & Audience):** What is broken in the business today? Who actually performs the work? What must they *do* differently on the job vs. what is a tooling/process/incentive issue that training cannot solve?
   - **Round 2 Frontier (Modality Architecture, Pedagogical Format & Signature Interactions):** Given the behavior and work environment, which format—or lean blend of **WalkMe**, **Interactive / Printable Job Aid (Modality `Job aid`)**, **Articulate Rise 360**, **Synthesia**, or **Workshop**—fits best? Where do learners make expensive mistakes today, which **Pedagogical Lesson Blueprint** fits (*Challenge-First*, *Worked Example → Faded Practice*, *Contrastive Cases*, *Rapid Triage Drill*, or *Live Case Clinic*), and where would **1–2 [G14] Signature HTML Code Blocks or SVG Visual Explainers** (e.g., a redline artifact inspector, what-if slider, UI/prompt sandbox, or decision router) outperform passive prose? *(Note: If the ID wants to test how a tricky interaction feels before locking the spec, point out they can also spin up a quick Sandbox prototype in Agent 3 Canvas anytime!)*
   - **Round 2b Frontier (Size, Learner Tasks & Natural Breaks):** Only if the training adds up to more than **15 minutes** [G1] of self-paced learning (the default ceiling in `pedagogy-and-brand-voice`, rule 6). How much time do learners realistically have in one sitting? Which distinct **learner tasks** make up the job (list them in workflow order)? Where are the natural break points, the moments after which a learner can stop and already do something useful? Propose a **Recommended Default** split: one e-learning of about 15 minutes per learner task [G1], grouped as a Learning Path. Push back on a single long course even if the stakeholder asked for one: learners study in chunks when they have time.
   - **Round 3 Frontier (Constraints, SMEs, Assessment & Per-Project Languages):** Who is the factual SME (and what gaps remain for `@to-sme-questionnaire`)? Does compliance require gated pass marks? Beyond **English** (always our Lead Language), which—if any—of the **7 selectable target languages** (*German, Dutch, Swedish, Polish, Czech, Romanian, Italian*) apply to **this specific project**, what is the **System UI Localization Status** (`Localized UI` vs. `English-only DNT`) in those markets, and what **Formality Register** (`Du/Sie`, `je/u`, `tu/voi/Lei`, `Ty/Vy`) applies?
2. **Push Back Constructively (Do Not Be a Yes-Bot):**
   - If the request asks for a course to fix bad UI labels, a simple lookup matrix, or a once-a-quarter form, challenge it: propose **WalkMe SmartTips / Smart Walk-Thrus** or a standalone **Interactive / Printable Job Aid (Modality `Job aid`)** instead.
   - If the request duplicates click-by-click walkthroughs across Rise, Synthesia, and WalkMe, propose a clean division of labor (*Synthesia = mental model/why*, *Rise = judgment scenarios*, *WalkMe = live execution*).
   - Suggest a **Recommended Default** on trade-off questions so the ID can steer, push back, or confirm fast.
3. **Respect `"I don't know yet — that's for the SME"`:**
   - Whenever the ID answers *"Not sure, need to ask the SME/Sponsor"*, log that item immediately into the **Open SME / Stakeholder Parking Lot** instead of pressing further.

---

## 3. Stopping Criteria & Exit Summary

Stop grilling as soon as the scope, measurable behavioral objectives (`BO-*`), modality mix, and per-project language selection are clear enough to defend to a stakeholder (typically **2 to 4 rounds**). Output a structured **Discovery Settlement Ledger**:

1. **Settled Architecture Summary:** Business KPI, Target Audience(s), Observable Behavioral Objectives (`BO-1`..`BO-N`), Chosen Modality Mix (with brief rationale), **Learner Task & Chunk Plan** (for any training over 15 minutes [G1]: the ordered list of learner tasks, one e-learning per task with its estimated seat time, and the Learning Path that groups them), and **Language & UI Governance** (`Lead: English` + selected project target languages or `English-Only`, `System UI Localization Status`, and per-language `Formality Register`).
2. **Candidate Glossary & DNT Terms:** New domain terms, deprecated synonyms, or UI literals spotted (ready for `@domain-glossary-adr`).
3. **Candidate Decision Records (`LD-ADRs`):** Non-obvious modality pushbacks or scope exclusions worth recording.
4. **Open SME / Sponsor Questions:** Unresolved items ready to hand straight to `@to-sme-questionnaire` (if gaps block the spec) or `@to-learning-spec` (if ready to draft the Confluence LDS).

---

## Next Step

Next: If open questions block the spec, run `@to-sme-questionnaire`. Otherwise draft the spec with `@to-learning-spec`. Both are in Agent 1. Not sure where an item stands? Run `@whats-next` with its key.
