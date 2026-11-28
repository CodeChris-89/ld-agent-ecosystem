# Articulate Rise 360 Block & Magic Import Reference (`implement-rise`)

## 1. Character & Localization Headroom Limits per Rise Block

Keep **English (`en`) Lead** copy within the **Lead (`en`) Safe Target** column so XLIFF / Articulate Localization exports into our per-project target languages (**German, Dutch, Swedish, Polish, Czech, Romanian, Italian** — up to +35% expansion) never clip or wrap awkwardly:

| Rise 360 Element | Hard UI / Readability Ceiling | Lead (`en`) Safe Target | Authoring Note |
| :--- | :--- | :--- | :--- |
| **Lesson Title** | ~75 chars | **≤ 52 chars** | Start with action verb; keep sidebar navigation scannable |
| **Continue Button Label** | ~40 chars | **≤ 22 chars** | E.g., `"Try the scenario"` (avoid generic `"Continue"` everywhere) |
| **Tabs Block — Tab Header** | ~45 chars before ugly wrap | **≤ 28 chars** | Max 4 tabs per block so horizontal bar doesn't crowd |
| **Accordion — Item Title** | ~80 chars | **≤ 55 chars** | Max 5–6 items per Accordion; ≤100 words inside each panel |
| **Process Block — Step Title** | ~60 chars | **≤ 40 chars** | 4–7 sequential steps; 1 action per step |
| **Flashcard — Front / Back** | ~100 / ~220 chars | **≤ 60 / ≤ 140 chars** | Use for "Customer Objection → Recommended Response" pairs |
| **Sorting Activity — Card** | ~80 chars | **≤ 55 chars** | 2–3 categories, 6–8 cards; verify accessibility policy |
| **Scenario Block — Response Option** | ~150 chars | **≤ 105 chars** | Write natural spoken choices, not academic essays |

---

## 2. Structuring Documents for Rise 360 Magic Import / AI Course Draft

When exporting the **Magic Import `.docx` / `.md` file**, follow these structural rules so Rise AI parses lessons cleanly:
1. **Strip Internal Storyboard Metadata:** Exclude internal `[BO-1]`, `[Alt-text:]`, and `[Reviewer Note:]` tags from the Magic Import `.docx`—Rise AI otherwise tries to turn metadata into learner prose! Keep metadata in the **Confluence Storyboard** only.
2. **Strict Heading Hierarchy:**
   - `# Course Title` (Document Title)
   - `## Lesson 1: <Action-Oriented Title>` (Creates Lesson boundary)
   - `### <Concept / Interaction Heading>` (Creates Block group boundary)
3. **Structured Lists & Tables Over Dense Paragraphs:**
   - Format Tab/Accordion content as `**Item Label:** Concise explanation` lists so Rise's **Convert Block / AI Block** transforms them into `Accordion`, `Tabs`, or `Process` in 1 click.

---

## 3. Articulate AI Assistant Inline Prompt Templates

Include filled-in versions of these prompts in every **Rise Execution Pack**:

### A. Rise AI `Scenario Block` Generator Prompt
```text
Create a branching scenario for [Target Role] handling [Workplace Trigger].
Learning objective: [BO-X].
Include 3 decision turns. At each turn, offer 3 realistic choices:
1. Optimal action: [Summary of right behavior] -> leads to constructive progress.
2. Common mistake: [SME Mistake #1] -> shows realistic workplace pushback and lets learner recover.
3. Critical error: [SME Mistake #2] -> explains downstream business consequence clearly.
Tone: Direct, realistic workplace dialogue, <100 characters per choice option, avoid clichés.
```

### B. Rise AI `Knowledge Check / Quiz` Generator Prompt
```text
Generate [N] scenario-based multiple-choice questions based strictly on this lesson content.
Test application of [BO-X], not definition memorization.
For each question:
- Present a 2-sentence realistic situation.
- Provide 1 correct action and 3 plausible distractors reflecting real mistakes ([Mistakes]).
- Write concise feedback explaining WHY the right action works and what risk the distractor creates.
```

### C. Rise AI Cohesive Visual Style Prompt (For AI Image Generation)
```text
Generate an editorial workplace illustration showing [specific scene, zero text inside image].
Style: Clean modern flat vector / warm corporate photography [match brand], consistent [brand accent hex/palette] accents, uncluttered background, diverse realistic professionals, 16:9 aspect ratio, strictly NO embedded words, labels, or numbers.
```
