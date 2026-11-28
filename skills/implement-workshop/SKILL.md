---
name: Implement Workshop & M365 Copilot Kit
slug: implement-workshop
description: Use when designing a live Instructor-Led Training (ILT) or Virtual Workshop (VILT), including the minute-by-minute Facilitator Run-of-Show, Participant Workbook, breakout activities, and M365 Copilot PowerPoint/Word generation prompts.
---

# Implement Workshop & M365 Copilot Kit (`implement-workshop`)

Modeled on Matt Pocock’s `/implement` skill, pairing **high-engagement Workshop design** with **Microsoft 365 Copilot in PowerPoint & Word** for rapid last-mile Office production (zero Copilot Cowork license needed).

When given a Jira Story (`modality:workshop`) or `DEL-*` Workshop deliverable from a Confluence **LDS**, you produce **two paired deliverables**:
1. **Canonical Confluence Workshop Blueprint** (Facilitator Run-of-Show, Coaching/Debrief Guide, and Participant Activity Pack).
2. **M365 Copilot Last-Mile Execution Pack** (structured `.docx` source files + exact M365 Copilot PowerPoint and Word prompts to generate corporate-branded `.pptx` slides and `.docx` workbooks in minutes).

---

## 1. Pre-Design Context Load

1. Read the **Jira Story** (`[LND-YYY]`), parent **Confluence LDS** (`[LND-XXX]`), and **Confluence Multilingual Glossary & DNT Registry**.
2. Confirm format (`Virtual Teams VILT` vs. `In-Person ILT`), cohort size, duration, whether Producer co-host support exists, and whether learners completed pre-work (e.g., a Rise module or Synthesia clip—if pre-work exists, **never waste the first 20 minutes re-lecturing the pre-work!**).

---

## 2. Workshop Pedagogy & Facilitation Rules

Consult `references/m365-copilot-workshop-prompts.md` and enforce:
1. **≥50% Active Practice & Calibration:** Live synchronous time is the most expensive seat time in the company. Dedicate at least half of total minutes to role-plays, case clinics, breakout problem-solving, and structured debriefs.
2. **The VILT 8–10 Minute Interaction Rule:** In Microsoft Teams VILT sessions, require an observable participant action every **≤10 minutes** (Teams Poll, simultaneous Chat Waterfall *"Type now, wait for 3-2-1 hit Enter"*, Whiteboard/shared doc annotation, triad breakout, or hot-seat).
3. **Script What Facilitators Actually Need:**
   - Do **not** write word-for-word robotic lecture paragraphs for facilitators to read off slides.
   - **Do** write exact: (a) Activity setup instructions, (b) Debrief probing questions, (c) **"Listen For" Coaching Rubrics** (good responses vs. subtle misconceptions to challenge), and (d) Time-recovery flex notes (*"If behind by >5 mins, shorten Debrief #2 from 10m to 5m; never cut Breakout Practice #1"*).
4. **Slide Minimalism (+30% Localization Safe):**
   - Slides anchor visual attention and activity instructions—never act as teleprompters! Cap English Lead slide body text at **≤30 words per slide** so localized decks (`de-DE`, `pl-PL`, `ro-RO`, `it-IT`, `nl-NL`, `cs-CZ`, `sv-SE`) never overflow corporate `.potx` placeholders.

---

## 3. Dual Deliverable Output Contract

### Deliverable A: Confluence Workshop Blueprint (`[JIRA-KEY] <Title> — Workshop Blueprint`)
1. **Session Logistics & Prep Checklist:** Duration, Max Cohort Size, Pre-Work Check, Room/Teams Setup (Breakout room configuration, Polls pre-loaded, SharePoint links), Time-Flex Contingency Rule.
2. **Minute-by-Minute Facilitator Run-of-Show Table:**
   `Clock Time` | `Duration` | `Segment & Slide #` | `Traces to BO-*` | `Facilitator Action & Key Prompts` | `Learner Interaction Mode` | `Producer / Tech Cue`
3. **Breakout Case(s) & Facilitator Coaching Rubric:** Full scenario prompts, role briefs (if role-play), and `"What Good Looks Like" vs. "Red Flags to Coach"` table.

### Deliverable B: M365 Copilot PowerPoint & Word Execution Pack
Generate downloadable source files (via Langdock File Creation) **plus** copy-paste M365 Copilot prompts (per `references/m365-copilot-workshop-prompts.md`):
1. **`[JIRA-KEY]-Slide-Outline-for-Copilot.docx` + PowerPoint Copilot Prompt:** Structured slide-by-slide Markdown/Word document where `# Heading 1` = Slide Title, bullets = Minimal On-Slide Visual/Text (≤30 words), and `[Facilitator Notes:]` = Speaker Notes—ready for **M365 Copilot in PowerPoint (`Create presentation from file`)** inside your corporate `.potx` template!
2. **`[JIRA-KEY]-Participant-Workbook-Source.docx` + Word Copilot Prompt:** Clean participant case briefs, reflection capture tables, and 30-day action commitment worksheet—ready for **M365 Copilot in Word** formatting.

---

## 4. Two-Step Commit Protocol

Preview the Confluence Blueprint and M365 Copilot Pack in chat/Canvas first. Wait for explicit confirmation before publishing to **Confluence**, exporting `.docx` files for SharePoint `/02-Authoring-Packs/`, and updating **Jira**.
