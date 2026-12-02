# Synthesia Browser Studio Playbook & Prompt Pack Templates (`implement-synthesia`)

Because no Synthesia API integration is active in Langdock, use these two zero-friction browser handoff patterns to build videos in **under 15 minutes** once the Confluence Script is approved.

---

## 1. Word-Count & Scene Pacing Calculator (@ 135 WPM [G6] English Lead Ceiling)

| Target Video Length | Lead (`en`) Total Words | Recommended Scene Count | Avg Words per Scene | Localized (`de/pl/ro/it`) Est. Length |
| :--- | :--- | :--- | :--- | :--- |
| **60 seconds** | 130 – 140 words | 4 – 5 scenes | 28 – 35 words | ~70 sec |
| **90 seconds** | 195 – 210 words | 5 – 7 scenes | 30 – 40 words | ~1m 45s |
| **2 minutes** | 260 – 280 words | 7 – 9 scenes | 30 – 40 words | ~2m 20s |
| **3 minutes** | 390 – 415 words | 10 – 13 scenes | 32 – 42 words | ~3m 30s |

---

## 2. Avatar Layout Rhythm Pattern (Anti-Monotony Rule)

Never use the exact same scene layout more than twice in a row:
- **Scene 1 (Hook — 10–15s):** `Title + Full Waist-Up Avatar` — Establish workplace problem immediately (zero *"Hi, welcome to module 2!"*).
- **Scenes 2–3 (Mental Model — 30–40s):** `Split Screen (Avatar Left 35% + Animated Diagram/Bullets Right 65%)` — Max 3 short callout chips appearing on cue triggers.
- **Scenes 4–6 (System Demo / Example — 45–60s):** `Full-Screen UI Recording + Circle Avatar Overlay (Bottom-Left)` or `Voiceover Only` during zoomed UI focus so avatar never covers target UI buttons!
- **Final Scene (Action Bridge — 10–15s):** `Full Waist-Up Avatar + Single Action Callout` — Point directly to the next practice activity in Rise or WalkMe.

---

## 3. Handoff Pathway 1: Synthesia AI Video Assistant Prompt + Paste Pack

Include a filled-in version of this block in Deliverable B:

```text
=== SYNTHESIA AI VIDEO ASSISTANT SCAFFOLD PROMPT ===
Create a [N]-scene corporate training video in 16:9 using our workspace brand template.
Audience: [Target Role]. Objective: [BO-X].
Target duration: [X mins].
Scene layout sequence:
- Scene 1: Title + waist-up avatar hook
- Scenes 2–[K]: Split-screen conceptual breakdown with minimal 3-word callout chips (leave +30% text expansion space for localization)
- Scenes [K+1]–[N-1]: Screen-demo placeholder with small circle avatar overlay
- Scene [N]: Closing action takeaway
Keep on-screen text strictly under 35 characters per element. After generating the scene scaffold, I will paste the approved voiceover script per scene.
```

Followed immediately by **Clean Scene Copy-Paste Blocks**:
```text
[Scene 1 Script — Paste into Synthesia Scene 1 Voiceover Box]
<Exact spoken script with phonetic overrides and pause cues>

[Scene 2 Script — Paste into Synthesia Scene 2 Voiceover Box]
<Exact spoken script...>
```

---

## 4. Handoff Pathway 2: M365 Copilot PowerPoint → Synthesia `.pptx` Import

When using corporate slide layouts as scene backgrounds, provide this M365 Copilot prompt alongside an exported `.docx` outline:

```text
=== M365 COPILOT IN POWERPOINT PROMPT (FOR SYNTHESIA IMPORT) ===
Create a [N]-slide presentation from /[File-Name].docx using this corporate template.
CRITICAL RULES FOR SYNTHESIA IMPORT:
1. Keep every slide visually minimal: max 1 short heading (<=35 chars) and up to 3 short callout labels (<=25 chars each), leaving the left or bottom-left 30% clear for the Synthesia avatar.
2. Place the exact [Scene Narration] text from each section verbatim into that slide's PowerPoint Speaker Notes so Synthesia imports the voiceover script automatically per scene.
```
