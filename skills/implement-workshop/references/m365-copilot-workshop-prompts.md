# M365 Copilot Workshop Last-Mile Playbook (`implement-workshop`)

Use Langdock for instructional design and M365 Copilot inside native **PowerPoint** and **Word** solely to pour your structured source files into corporate `.potx` / `.dotx` brand templates in under 5 minutes.

---

## 1. How to Structure `[CST-XXX-NN]-Slide-Outline-for-Copilot.docx`

M365 Copilot’s **`Create presentation from [file]`** parses Word Heading styles directly into slide boundaries. Format the exported `.docx` file strictly with this hierarchy:

- **`Heading 1` (`# Slide N: <Action Title — max 45 chars>`)** → Becomes the Slide Title.
- **Short Bullets (`max 3 bullets, <=10 words each`)** → Becomes On-Slide Copy (leaving +30% localization whitespace).
- **`Visual Cue:` line** → Guides layout selection (e.g., `2-column comparison`, `3-step process`, `Breakout instruction timer card`).
- **`Speaker Notes:` block** → Facilitator framing prompt, timing cue, and debrief questions.

---

## 2. Copy-Paste Prompts for M365 Copilot in PowerPoint & Word

Include customized versions of these exact prompts in Deliverable B:

### A. M365 Copilot in PowerPoint (Open Corporate `.potx` Template First!)
```text
Create a presentation from /[CST-XXX-NN]-Slide-Outline-for-Copilot.docx using the layouts in this template.
Follow these strict formatting rules:
1. Create exactly one slide per Heading 1 section in the source document.
2. Keep on-slide text concise (maximum 3 short bullets or a clean 2-column/process layout per slide—never crowd slides with paragraphs).
3. Place all "Speaker Notes:" content from each section directly into that slide's PowerPoint Speaker Notes pane, including timing and facilitator debrief cues.
4. Preserve all bold quoted UI/domain terms verbatim.
```

### B. M365 Copilot in Word — Facilitator Guide Polish
```text
Format this facilitator blueprint using our corporate Word styles:
1. Add a clean cover header table for Workshop Title ([Title]), Audience ([Segment]), Duration ([X mins]), and Pre-Work Check.
2. Format the Minute-by-Minute Run-of-Show as a shaded header table with repeat header rows across page breaks.
3. Highlight all [Facilitator Say/Ask] prompts in bold callout style and keep [Producer Tech Cues] visually distinct in italic bracketed notes.
4. Keep wording 100% faithful to the source—do not summarize or omit coaching rubric criteria.
```

### C. M365 Copilot in Word — Participant Workbook & Action Sheet
```text
Transform the participant sections into a clean, fillable Participant Workbook for [Title]:
1. Remove all facilitator-only coaching rubrics, answer keys, and timing recovery notes.
2. Include clean response boxes/tables under Breakout Case [1..N] so participants can type notes live during Microsoft Teams breakouts.
3. End with a 1-page "Monday-Morning Action Commitment" card tied to [BO-1, BO-2].
```

---

## 3. Standard VILT Interaction Menu (Prevent Lecture Drift)

Rotate across these interaction patterns every ≤10 minutes [G10] in the Run-of-Show:
- **Chat Waterfall (`2m`):** Everyone types their gut response to a scenario prompt in Teams chat without pressing Enter until `"3-2-1-Go"` (eliminates anchoring bias from the loudest voice).
- **Teams Poll Diagnostic (`3m`):** Present a tempting workplace mistake; poll options mirror real trade-offs; debrief the split vote immediately.
- **Triad Breakout Role-Play (`15–20m`):** *Practitioner* (5m attempt) + *Counterpart* (plays realistic pushback brief) + *Observer* (scores 3 concrete behavioral checkboxes from `BO-*`), then rotate or debrief.
- **Live Artifact Clinic (`12m`):** Pairs inspect a flawed quote/ticket/email sample in their Workbook and flag the 3 hidden errors.
