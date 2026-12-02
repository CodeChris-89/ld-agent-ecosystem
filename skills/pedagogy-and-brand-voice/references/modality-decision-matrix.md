# Modality Decision Matrix (L&D Reference)

Use this matrix during `@grill-discovery`, `@to-learning-spec`, and `@qa-review` to choose the highest-leverage modality (or blended combination) and push back when stakeholders request the wrong format.

---

## 1. Primary Modality Fit Matrix

| Modality | Best Used When... | Poor Fit / Anti-Pattern When... | Sweet-Spot Length | Localization Effort |
| :--- | :--- | :--- | :--- | :--- |
| **WalkMe** *(Smart Walk-Thrus, SmartTips, Launchers, ShoutOuts)* | Learners work inside a browser enterprise app; task is procedural, error-prone, or infrequent; UI validation can prevent bad data entry in real time. | Teaching deep conceptual judgment, interpersonal soft skills, or apps where DOM selectors mutate weekly without staging access. | 4–7 steps per Walk-Thru [G8]; ≤140 chars per SmartTip | **Low–Medium** (Multi-Language text table; must verify localized vs. DNT UI labels) |
| **Interactive / Printable Job Aid** *(Modality `Job aid` — HTML Decision Routers, Triage Checklists, Reference Cards)* | Learners need fast moment-of-need policy routing, threshold lookup, or post-workshop desk reference without LMS seat time—or need a tool usable both standalone on SharePoint and embedded in Rise. | Replacing hands-on behavioral coaching or forcing users to read a 12-page SOP PDF during a live customer call. | <60 sec lookup (1 interactive screen / 1–2 printed pages) | **Low** (Top-of-file `COPY` JSON object translated by `@localize-pack` into localized `.html`) |
| **Articulate Rise 360** *(Interactive Self-Paced eLearning + Native HTML `Code` Blocks)* | Learners need asynchronous conceptual grounding, worked-example inspections, interactive simulations (1–2 [G14] Signature HTML `Code` Blocks), compliance tracking (SCORM/xAPI), and self-paced practice. | Used as a scrollable PDF/Word dump, cookie-cutter `Read -> Tabs -> Quiz` monotony, or 30 static software screenshots that break on the next UI release. | Up to 15 mins [G1] per e-learning (3–5 focused lessons + 1–2 [G14] Signature Code/Visual blocks) | **Medium** (Clean XLIFF/Articulate Localization for native blocks + `COPY`-isolated localized `.html` for Code Blocks) |
| **Synthesia** *(AI Avatar & Explainer Video)* | Executive/sponsor change framing, visual mental models, short system demos, standardized global messaging, or rapid multi-language video updates without studio reshoots. | Forcing learners to watch >4 minutes [G5] passively, or reading dense policy bullet lists aloud via an avatar ("talking PowerPoint"). | 90 sec – 3 mins [G4] (~200–420 words @ 135 WPM [G6]) | **Low–Medium** (Fast script translation + localized AI voice; watch +15–20% duration expansion) |
| **Workshop** *(Live ILT / Virtual Teams VILT + Optional Interactive Case Boards)* | High-stakes behavioral practice: role-plays, manager coaching clinics, ambiguous cross-team alignment, live case simulations, Q&A, and peer calibration. | Used for 55 minutes of one-way slide lecturing to passive muted cameras—send a 3-min Synthesia, Job Aid, or 10-min Rise instead! | 45–90 mins (VILT) or Half-Day (ILT) | **Medium–High** (Slide deck + workbook translation via M365 Copilot + `COPY`-isolated HTML boards if used) |

---

## 2. Proven Blended Patterns

Instead of bloated single-format courses, prefer compact blended combinations:

1. **Enterprise Software Rollout ("Why + Interactive Judgment + In-App How"):**
   - **Synthesia (2 min):** Why the workflow is changing & end-to-end mental model (embedded in Rise Lesson 1).
   - **Rise 360 (12 min):** Worked-example redline inspector + What-If slider (`Code` Blocks) + exception judgment scenarios (`BO-1`, `BO-2`).
   - **WalkMe (In-App):** Live Smart Walk-Thru + field SmartTips in production so learners never memorize click paths.
2. **Leadership / Customer Skill ("Flipped Classroom + Takeaway Aid"):**
   - **Rise 360 + Synthesia (12 min Pre-Work):** Contrastive good/bad cases + confidence-weighted self-check before the live session.
   - **VILT Workshop (60 min):** Zero lecture—5 min framing, 40 min breakout case clinic/coaching triads, 15 min debrief + standalone **Interactive/Printable Job Aid (Modality `Job aid`)** for on-the-job follow-through.
3. **Minor Process / Policy Tweak ("Zero-Course Intervention"):**
   - **Standalone Interactive Decision Router Job Aid (Modality `Job aid`) + WalkMe ShoutOut / 3 SmartTips** (or a 90-second Synthesia micro-clip)—**0 minutes of LMS seat time**.
