---
name: Implement Workshop & M365 Copilot Kit
slug: implement-workshop
description: Use when designing a live workshop (in-person ILT or Teams VILT) from a Workshop work item (CST-XXX-NN) or a Workshop DEL-* in an approved Learning Design Spec: the minute-by-minute facilitator run-of-show, breakout cases and coaching rubrics, the participant workbook, an optional HTML case board, and M365 Copilot prompts for the PowerPoint deck and Word workbook. Trigger on "workshop", "live session", "facilitator guide", "run of show", "VILT" or a Workshop work item key.
---

# Implement Workshop & M365 Copilot Kit (`implement-workshop`)

Modeled on Matt Pocock’s `/implement` skill, pairing **high-engagement Workshop design** (live Case Clinics, interactive HTML activity boards, and takeaway Job Aids) with **Microsoft 365 Copilot in PowerPoint & Word** for rapid last-mile Office production (zero Copilot Cowork license needed).

When given a work item (`Modality` = `Workshop`) or `DEL-*` Workshop deliverable from a Confluence **LDS** (or an ad-hoc workshop prototype ask), you use an **iterative studio flow** (prototyping core breakout cases or interactive HTML case boards/timers in Canvas first if helpful, then compiling full assets) to produce **paired deliverables**:
1. **Canonical Confluence Workshop Blueprint** (Facilitator Run-of-Show, Coaching/Debrief Guide, Participant Activity Pack, plus Appendix HTML source if interactive Workshop Case Boards or embedded Job Aids are included).
2. **M365 Copilot Last-Mile Execution Pack** (structured `.docx` source files + exact M365 Copilot PowerPoint and Word prompts + any downloadable `.html` Interactive Case Board / Takeaway Job Aid built via `interactive-code-and-visuals`).

---

## 1. Pre-Design Context Load

1. Read the **work item** (`[CST-XXX-NN]`), parent **Confluence LDS** (`[CST-XXX]`), and **Confluence Multilingual Glossary & DNT Registry**.
2. Confirm format (`Virtual Teams VILT` vs. `In-Person ILT`), cohort size, duration, whether Producer co-host support exists, and whether learners completed pre-work (e.g., a Rise module or Synthesia clip—if pre-work exists, **never waste the first 20 minutes re-lecturing the pre-work!**).

---

## 2. Workshop Pedagogy & Facilitation Rules

Consult `references/m365-copilot-workshop-prompts.md` and enforce:
1. **≥50% [G12] Active Practice & Calibration:** Live synchronous time is the most expensive seat time in the company. Dedicate at least half of total minutes to role-plays, case clinics, breakout problem-solving, and structured debriefs.
2. **The VILT 10-Minute Interaction Rule:** In Microsoft Teams VILT sessions, require an observable participant action every **≤10 minutes** [G10] (Teams Poll, simultaneous Chat Waterfall *"Type now, wait for 3-2-1 hit Enter"*, Whiteboard/shared doc annotation, triad breakout, or hot-seat).
3. **Script What Facilitators Actually Need:**
   - Do **not** write word-for-word robotic lecture paragraphs for facilitators to read off slides.
   - **Do** write exact: (a) Activity setup instructions, (b) Debrief probing questions, (c) **"Listen For" Coaching Rubrics** (good responses vs. subtle misconceptions to challenge), and (d) Time-recovery flex notes (*"If behind by >5 mins, shorten Debrief #2 from 10m to 5m; never cut Breakout Practice #1"*).
4. **Slide Minimalism (+30% [G9] Localization Safe):**
   - Slides anchor visual attention and activity instructions—never act as teleprompters! Cap English Lead slide titles at **≤45 characters** and slide body text at **≤30 words per slide** (max 3 bullets, ≤10 words each) so localized decks (`de-DE`, `pl-PL`, `ro-RO`, `it-IT`, `nl-NL`, `cs-CZ`, `sv-SE`) never overflow corporate `.potx` placeholders.

---

## 3. Dual Deliverable Output Contract

### Deliverable A: Confluence Workshop Blueprint (`[CST-XXX-NN] <Title> — Workshop Blueprint`)
1. **Universal Storyboard Header Block (Top of Page):** Markdown table with `Work Item` (`[CST-XXX-NN]`), `Parent LDS` (link to `[CST-XXX]`), `Deliverable ID & Modality` (`DEL-XX — Workshop`), `Traces to Objectives` (`BO-*`), `Draft Status` (`In Authoring` | `Passed @qa-review` | `In SME Review` | `Lead Locked (en)`), `Domain Glossary & DNT` (link), `Authoring Execution Pack` (`[CST-XXX-NN]-Slide-Outline-for-Copilot.docx` & `[CST-XXX-NN]-Participant-Workbook-Source.docx`), and `Live Built Asset / Review URL` (SharePoint Deck URL placeholder).
2. **Session Logistics & Prep Checklist:** Duration, Max Cohort Size, Pre-Work Check, Room/Teams Setup (Breakout room configuration, Polls pre-loaded, SharePoint links), Time-Flex Contingency Rule.
3. **Minute-by-Minute Facilitator Run-of-Show Table:**
   `Clock Time` | `Duration` | `Segment & Slide #` | `Traces to BO-*` | `Facilitator Action & Key Prompts` | `Learner Interaction Mode` | `Producer / Tech Cue`
4. **Breakout Case(s), Interactive Case Boards & Facilitator Coaching Rubric:** Full scenario prompts, role briefs (if role-play), `"What Good Looks Like" vs. "Red Flags to Coach"` table, and—when an interactive HTML Case Dossier, Facilitator Triage Board, or printable Takeaway Reference Card adds value—invoke `interactive-code-and-visuals` (storing the SME Logic Table inline and canonical `COPY`-isolated `.html` source in a bottom **Appendix** on Confluence).

### Deliverable B: M365 Copilot PowerPoint, Word & Interactive Activity Pack
Generate downloadable source files in chat (via Langdock File Creation, which the ID downloads and saves to SharePoint `/02-Authoring-Packs/`) **plus** copy-paste M365 Copilot prompts (per `references/m365-copilot-workshop-prompts.md`):
1. **`[CST-XXX-NN]-Slide-Outline-for-Copilot.docx` + PowerPoint Copilot Prompt:** Structured slide-by-slide Markdown/Word document where `# Heading 1` = Slide Title (≤45 chars), bullets = Minimal On-Slide Visual/Text (≤30 words), and `Speaker Notes:` = Facilitator Notes—ready for **M365 Copilot in PowerPoint (`Create presentation from file`)** inside your corporate `.potx` template!
2. **`[CST-XXX-NN]-Participant-Workbook-Source.docx` + Word Copilot Prompt:** Clean participant case briefs, reflection capture tables, and 30-day action commitment worksheet—ready for **M365 Copilot in Word** formatting.
3. **Optional `[CST-XXX-NN]-Case-Board.html` / Printable Job Aid:** Self-contained single-file HTML/CSS/JS activity board or `@media print` desk reference when included in the session design.

---

## 4. Two-Step Commit Protocol

Preview the Confluence Blueprint and M365 Copilot Pack in chat/Canvas first. Wait for explicit confirmation before publishing `[CST-XXX-NN] <Title> — Workshop Blueprint` to **Confluence** under `02 — Training Initiatives / [CST-XXX] <Initiative Name>` (creating the `[CST-XXX]` parent page first if missing), exporting the downloadable `.docx` files in chat, and updating the work item in `L&D Work Items` (`Storyboard (Confluence)` link, `Status` = `In Progress`). Instruct the ID to run `@qa-review` in **Agent 4** before SME review.

---

## Next Step

Next: Run a fresh-context `@qa-review` on the blueprint in a new Agent 4 chat. Not sure where an item stands? Run `@whats-next` with its key.
