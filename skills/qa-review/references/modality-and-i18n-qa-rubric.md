# Modality, Accessibility & Localization QA Rubric (`qa-review` Reference)

Flag a **`Blocker`** whenever any rule in the **Blocker Threshold** column is violated.

| Dimension / Modality | Blocker Threshold (Must Fix Before SME Review) | Minor Improvement |
| :--- | :--- | :--- |
| **LDS Traceability (All)** | Any mapped `BO-*` objective has **zero active practice/decision check**, or content contradicts settled `LD-ADR` / Out-of-Scope boundaries. | Supporting context could be tightened by 15–20%. |
| **Glossary & DNT (All)** | Uses a listed *Deprecated Synonym*, omits quotes on literal UI strings, or fails to flag `DNT` vs. localized UI behavior. | Minor capitalization inconsistency on non-UI noun. |
| **Localization Headroom (All)** | Text flattened inside raster `.png`/`.jpg` diagrams; idioms/slang/ambiguous `04/05/26` dates; unquoted UI strings vulnerable to case inflection (`pl-PL`/`cs-CZ`/`de-DE`/`ro-RO`); headers/buttons/balloons exceed Lead (`en`) Safe Targets (<25% buffer for `de-DE`/`pl-PL`/`ro-RO`/`it-IT`). | Sentence slightly long (20–24 words) where splitting improves translation clarity. |
| **Accessibility — WCAG 2.1 AA (All)** | Instructional image lacks functional alt-text; video lacks clean caption track; color-only instruction (*"Click green icon"*); gated unassisted drag-and-drop with no keyboard path. | Alt-text slightly verbose (>150 chars). |
| **Articulate Rise 360** | >2 consecutive dense text blocks (>120 words each) with no interaction; quiz tests definition memorization instead of `BO-*` decisions; Magic Import `.docx` still contains leaked `[Reviewer Note]` metadata. | Generic `"Continue"` button label where action label fits better. |
| **Synthesia Video** | Total length >4 mins; spoken script >142 WPM (breaks localized dubbing timing); single static avatar framing >30s; phonetic spellings leaked into on-screen text or `.srt` captions. | Scene transition could add a `[pause 0.5s]` beat. |
| **WalkMe DAP** | Smart Walk-Thru >8 steps without split; Balloon Title >38 chars or Body >120 chars (`en`); missing **Main WalkMe Goal**; brittle dynamic DOM ID assumed without selector warning. | Balloon position (`Top`/`Bottom`) not specified on 1 step. |
| **Workshop (ILT/VILT)** | <45% of total minutes spent in active learner practice/debrief; >12 continuous minutes in VILT without participant interaction; slide copy >35 words per slide; re-lectures mandatory pre-work. | Missing time-recovery flex note on one segment. |
