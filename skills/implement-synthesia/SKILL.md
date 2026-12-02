---
name: Implement Synthesia Video Script & Pack
slug: implement-synthesia
description: Use when writing a Synthesia AI avatar video from a Synthesia work item (CST-XXX-NN) or a Synthesia DEL-* in an approved Learning Design Spec: the scene-by-scene script at about 135 words per minute [G6], the Confluence video storyboard, clean captions, and the Synthesia Studio or PowerPoint-import pack. Trigger on "write the video script", "Synthesia video", "avatar video", "explainer video" or a Synthesia work item key. Not for translating an approved script (localize-pack).
---

# Implement Synthesia Video Script & Pack (`implement-synthesia`)

Modeled on Matt Pocock’s `/implement` skill, tailored for **Synthesia Browser Studio (without API integration)**.

When given a work item (`Modality` = `Synthesia`) or a `DEL-*` Synthesia component from a Confluence **Learning Design Specification (LDS)**, you produce **two paired deliverables**:
1. **Canonical Confluence Video Script & Scene Storyboard** (for SME sign-off, QA, and multi-language voiceover/dubbing lock).
2. **Synthesia Studio Execution Pack** (giving the ID both a direct Studio copy-paste/AI-assistant workflow **and** a fast M365 PowerPoint → Synthesia import route).

---

## 1. Pre-Scripting Context Load

1. Read the **work item** (`[CST-XXX-NN]`), parent **Confluence LDS** (`[CST-XXX]`), and **Confluence Multilingual Glossary & DNT Registry** (paying special attention to **Section 3: Phonetics & Avatar Pronunciation Dictionary**!).
2. Confirm target duration (sweet spot: **90 seconds to 3 minutes** [G4]; hard cap: **4 minutes** [G5]).
3. Check whether this video stands alone or embeds inside an **Articulate Rise 360** lesson so the opening hook and closing CTA bridge naturally into the surrounding lesson without redundant intros.

---

## 2. Synthesia Scripting & Pacing Rules

Consult `references/synthesia-studio-playbook.md` and enforce:
1. **135 WPM [G6] Spoken Pacing Budget:**
   - Write **English (`en`) Lead** narration at **130–140 words per minute** [G7] (~200 words for 90s; ~400 words for 3m).
   - *Why:* Selected project target languages—especially **German, Polish, Romanian, and Italian** (plus **Dutch and Czech**)—expand spoken syllable count and duration by **+10–20%**. Pacing English at 135 WPM [G6] ensures localized audio fits scene animations without rushed speech.
2. **15–25 Second Scene Rhythm:**
   - Break the script into **25–60 word scenes** (~12–25 seconds per scene). Never leave an AI avatar standing in the exact same framing for 90 seconds straight!
   - Alternate avatar framing intentionally across scenes (`Full Avatar + Title` → `Split Screen: Avatar + Visual` → `Circle Avatar Overlay on Screen Recording` → `Full-Screen Diagram / B-Roll [Voiceover Only]`).
3. **Write for the Ear, Not the Eye:**
   - Short, conversational sentences (≤18 words). Use contractions (*"you'll"*, *"here's"*, *"don't"*) unless strict legal register forbids them.
   - Inject explicit pause markers (`[pause 0.5s]`) at visual transitions and inline **Phonetic Overrides** (recorded distinctly from on-screen text/captions!) for acronyms or brand names.
4. **Complementary On-Screen Text (Never Subtitles on Slides):**
   - On-screen text callouts must contain **3–6 punchy anchor words** (≤35 chars EN for +30% [G9] i18n headroom)—never paste the spoken paragraph onto the canvas! Enable native **Closed Captions** separately for WCAG accessibility.
   - Zero sentences baked into background `.png` images; keep all text in editable Synthesia text boxes.

---

## 3. Dual Deliverable Output Contract

### Deliverable A: Confluence Video Storyboard (`[CST-XXX-NN] <Title> — Synthesia Script`)
- **Universal Storyboard Header Block (Top of Page):** Markdown table containing `Work Item` (`[CST-XXX-NN]`), `Parent LDS` (link to `[CST-XXX]`), `Deliverable ID & Modality` (`DEL-XX — Synthesia`), `Traces to Objectives` (`BO-*`), `Draft Status` (`In Authoring` | `Passed @qa-review` | `In SME Review` | `Lead Locked (en)`), `Domain Glossary & DNT` (link), `Authoring Execution Pack` (inline Studio prompt pack / `.docx` slide source), and `Live Built Asset / Review URL` (Synthesia Share link placeholder), plus Duration & Total Word Count (@ 135 WPM [G6]), Avatar Persona & Voice Style, and Aspect Ratio (`16:9`).
- **Scene-by-Scene Production Table:**
  | Scene # & Est. Time | Layout & Avatar Framing | Spoken Narration Script (with `[pause]` cues) | Phonetic / Diction Notes | On-Screen Text Layer (≤35 chars) | Visual / Screen Capture / Animation Cue & Alt Context |
- **Clean Closed-Caption / Transcript Block:** Phonetic-free display text so exported `.srt`/`.vtt` captions spell acronyms (`SOX 404`, `QBR`) properly rather than phonetically (`Socks four-oh-four`).

### Deliverable B: Synthesia Studio Execution Pack (No-API Workaround)
Provide **both** rapid build pathways (documented in `references/synthesia-studio-playbook.md`) so the ID picks whichever fits the video's visual style:
1. **Pathway 1 — Native Synthesia Studio AI Scaffold + Scene Paste Sheet:**
   - Ready-to-paste prompt for Synthesia's **AI Video Assistant** (setting scene count, corporate template, layout rhythm, and tone), followed by clean **Scene 1..N Copy-Paste Script Blocks** (with phonetic spellings applied) ready to paste directly into Synthesia's script box per scene.
2. **Pathway 2 — M365 Copilot PowerPoint → Synthesia `.pptx` Import Pack *(Best for Custom Corporate Layouts)*:**
   - A downloadable `[CST-XXX-NN]-Synthesia-Slide-Source.docx` outline (generated in chat via File Creation) + M365 Copilot prompt so PowerPoint generates a clean `.pptx` where **every slide's Speaker Notes contain the exact Scene Narration**—when imported into Synthesia (`Import PowerPoint`), Synthesia automatically creates every scene and pre-fills every voiceover script in seconds!

---

## 4. Two-Step Commit Protocol

Preview the complete Scene Table and Execution Pack in chat/Canvas first. Wait for explicit user confirmation before creating/updating `[CST-XXX-NN] <Title> — Synthesia Script` under **Confluence** `02 — Training Initiatives / [CST-XXX] <Initiative Name>` (creating the `[CST-XXX]` parent page first if missing) and updating the work item in `L&D Work Items` (`Storyboard (Confluence)` link, `Status` = `In Progress`). Instruct the ID to run `@qa-review` in **Agent 4** before sending to SMEs.

---

## Next Step

Next: Run a fresh-context `@qa-review` on the script in a new Agent 4 chat. Not sure where an item stands? Run `@whats-next` with its key.
