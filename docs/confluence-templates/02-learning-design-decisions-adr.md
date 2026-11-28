# Confluence Template: Learning Design Decision Log (LD-ADR)

In Matt Pocock’s workflow, Architecture Decision Records (`ADRs`) capture decisions that **involve a real trade-off, are non-obvious, or would be expensive to reverse**—so later sessions, SMEs, and stakeholders don’t undo settled choices halfway through production.

In L&D, **do not write an LD-ADR for routine formatting choices**. Write an LD-ADR only when settling:
1. **Modality Pushback / Pivots** (e.g., replacing a requested 45-minute Rise course with a 4-step WalkMe Smart Walk-Thru + 3-minute Synthesia overview).
2. **Scope Exclusions** (e.g., excluding edge-case admin workflows from Tier-1 learner training).
3. **Assessment or Compliance Stakes** (e.g., pass-mark gating vs. ungraded scenario practice).
4. **Localization Strategy Exceptions** (e.g., subtitling instead of dubbing a specific video, or keeping English UI screenshots across locales).

---

## Copy-Ready Confluence Page Template

```markdown
# Learning Design Decision Log (LD-ADRs)

> Append new records at the top (newest first). Reference specific decisions by ID (e.g., `LD-ADR-004`) inside Learning Design Specs and Jira tickets.

---

## LD-ADR-001: `<Short Action-Oriented Decision Title>`

- **Date:** `<YYYY-MM-DD>`
- **Status:** `Proposed` | `Accepted` | `Superseded by LD-ADR-XXX`
- **Initiative / Jira Epic:** `<[LND-XXX] Initiative Name>`
- **Deciders:** `<Instructional Designer, Business Sponsor, Lead SME>`

### Context & Problem
`<2–4 sentences describing the stakeholder request, operational constraint, learner friction, or technical limitation that forced a choice.>`

### Options Considered
1. **Option A:** `<e.g., Build a 35-minute Articulate Rise 360 course covering all 14 CRM fields with screenshot walkthroughs.>`
2. **Option B:** `<e.g., Build a 6-minute Rise scenario module on judgment calls ("When to qualify vs. disqualify") + a WalkMe Smart Walk-Thru with SmartTips directly on the 5 error-prone CRM fields.>`
3. **Option C:** `<e.g., Live 60-minute Teams workshop for all 400 sales reps.>`

### Decision
Selected **Option `<B>`**: `<1–2 crisp sentences stating exactly what we will and will not build.>`

### Consequences & Trade-Offs
- **Positive:** `<e.g., Eliminates screenshot maintenance across 5 localized languages when CRM UI updates next quarter; cuts seat time from 35 min to 6 min.>`
- **Negative / Accepted Risk:** `<e.g., Requires WalkMe Builder QA in staging environment 5 days prior to go-live; learners without WalkMe browser extension on mobile rely on the quick-reference job aid.>`
```
