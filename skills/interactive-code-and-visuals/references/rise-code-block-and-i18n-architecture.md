# Rise 360 Code Block, Design Tokens & Localization Architecture (`interactive-code-and-visuals`)

Every HTML Code Block, interactive Workshop board, SVG visual explainer, and standalone Interactive Job Aid must follow this architecture so it renders seamlessly inside **Articulate Rise 360**, passes **WCAG 2.1 AA**, works **offline in SCORM**, and localizes cleanly into **German, Dutch, Swedish, Polish, Czech, Romanian, and Italian** without clipping or broken scripts.

---

## 1. "Seamless Rise Native+" CSS Token Contract

Check Confluence `00 — L&D Ecosystem Config Index` (Section 4/Brand Tokens) for organization-specific hex/font overrides; otherwise use these clean editorial defaults that blend directly into Rise 360's white lesson canvas:

```css
:root {
  --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

  /* Configurable Brand Token (override from 00 — Config Index if specified) */
  --brand-accent: #0F52BA;
  --brand-accent-hover: #0B3D91;
  --brand-accent-tint: #EFF6FF;

  /* Editorial Neutral Surfaces (matches Rise 360 clean canvas) */
  --surface-canvas: #FFFFFF;
  --surface-subtle: #F8FAFC;
  --surface-muted: #F1F5F9;
  --border-subtle: #E2E8F0;
  --border-strong: #CBD5E1;

  /* Text Hierarchy (>= 4.5:1 WCAG AA contrast) */
  --text-primary: #0F172A;
  --text-secondary: #475569;

  /* Semantic Consequence States (always pair with icon + text label, never color alone) */
  --status-optimal-bg: #F0FDF4;
  --status-optimal-border: #15803D;
  --status-optimal-text: #14532D;

  --status-caution-bg: #FFFBEB;
  --status-caution-border: #B45309;
  --status-caution-text: #78350F;

  --status-risk-bg: #FEF2F2;
  --status-risk-border: #B91C1C;
  --status-risk-text: #7F1D1D;

  --radius-sm: 6px;
  --radius-md: 10px;
}

*, *::before, *::after { box-sizing: border-box; }

html, body {
  margin: 0;
  padding: 0;
  background: var(--surface-canvas);
  color: var(--text-primary);
  font-family: var(--font-sans);
  font-size: 16px;
  line-height: 1.55;
  -webkit-font-smoothing: antialiased;
}

/* Container inside Rise Code Block: zero outer scrollbars, fluid vertical growth */
.ld-widget {
  max-inline-size: 840px;
  margin-inline: auto;
  padding: 1.25rem;
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md);
  background: var(--surface-canvas);
}

/* Accessible Focus Ring (WCAG 2.4.7 / 2.4.11 + Forced Colors safe) */
:where(button, input, select, textarea, summary, [tabindex="0"]):focus-visible {
  outline: 2px solid var(--brand-accent);
  outline-offset: 3px;
}

/* Minimum 24x24px Target Size + Expansion-Safe Fluid Sizing (never fixed height!) */
.ld-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  min-block-size: 2.5rem;
  min-inline-size: 2.5rem;
  padding: 0.5rem 1rem;
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-sm);
  background: var(--surface-canvas);
  color: var(--text-primary);
  font: inherit;
  font-weight: 600;
  text-align: start;
  cursor: pointer;
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

/* Built-In Printable Reference Layout for Job Aids & Decision Routers */
@media print {
  body { background: #FFFFFF; font-size: 11pt; }
  .ld-widget { max-inline-size: 100%; border: none; padding: 0; }
  .no-print { display: none !important; }
  .print-expand { display: block !important; break-inside: avoid; }
}
```

---

## 2. Anti-AI-Slop Visual Checklist

Before delivering any HTML Code Block or Job Aid, verify zero violations:
- **No AI Cliché Visuals:** Zero purple-to-blue gradients, neon box-shadows, glassmorphic blobs, or decorative emoji headers (`🚀`, `✨`, `💡`). Use crisp 16–20px inline monochrome `<svg aria-hidden="true">` icons where icons aid scanning.
- **No Nested Scroll Traps:** Never set `overflow-y: auto; height: 450px;` on the widget root inside Rise—let the document grow vertically so mobile learners and 200%-zoom users scroll naturally without fighting nested scrollbars.
- **+35% Text Expansion Layout Resilience:** Use `flex-wrap: wrap`, CSS Grid `minmax(min(100%, 220px), 1fr)`, and `min-block-size` instead of fixed `width`/`height` on buttons, pills, and SVG boxes so German (`de-DE`), Polish (`pl-PL`), Romanian (`ro-RO`), and Italian (`it-IT`) labels never clip or overlap.

---

## 3. Mandatory `COPY` JSON Localization Contract

Place **every** human-readable string (including `DNT` UI labels, unit formats, feedback messages, SVG node labels, and screen-reader announcements) in one top-level `COPY` constant at the start of `<script>`:

```javascript
const COPY = {
  locale: "en", // Updated by @localize-pack (e.g., "de-DE", "pl-PL", "ro-RO")
  pageTitle: "CPQ Ramp Pricing Inspector",
  heading: "Spot the 2 Margin-Hold Triggers Before Submitting",
  instruction: 'Select any line item in this draft quote that violates standard policy before clicking "Submit for Approval".',
  dntUiTerms: {
    submitBtn: '"Submit for Approval"', // Preserved verbatim or mapped per Glossary UI rule
    rampSchedule: '"Ramp Schedule"'
  },
  completionBanner: "All risks identified. You can continue to the next section.",
  items: [
    // ...all scenario/card/step text lives strictly inside COPY
  ]
};

document.documentElement.lang = COPY.locale;
document.title = COPY.pageTitle;
```

**Why this matters:**
1. `@qa-review` audits that zero English sentences are hardcoded outside `COPY` and that `DNT` UI strings match the Confluence Glossary.
2. `@localize-pack` translates **only** `COPY` (one target language per turn, preserving UTF-8 diacritics including Polish `ą/ę/ł/ś/ż`, Czech `č/ě/ř/ů/ž`, and Romanian comma-below `ș/ț`) and exports a ready-to-paste `[CST-XXX-NN]-[LOCALE]-<BlockID>.html` file with zero risk of breaking JavaScript logic.

---

## 4. Rise 360 Completion & Host Messaging Helper

Include this lightweight helper in interactive practice blocks so Instructional Designers can optionally set Rise 360's `Continue` divider to **"Complete Block Directly Above"**:

```javascript
function notifyRiseBlockComplete() {
  try {
    if (window.parent && window.parent !== window) {
      // Standard Rise 360 custom Code Block / iframe completion signal
      window.parent.postMessage({ type: "complete" }, "*");
    }
  } catch (_) {
    // Safe no-op when opened standalone as a local or SharePoint HTML file
  }
}
```

---

## 5. Modern Web Platform Input & Accessibility Patterns

1. **Range Sliders (`What-If Calculators`):**
   - Always use a labeled `<input type="range" id="..." min="..." max="..." step="...">` rather than custom pointer `<div>`s.
   - Style `::-webkit-slider-*` and `::-moz-range-*` in **separate** CSS rule blocks (never comma-combined, or browsers drop the rule!).
   - Sync `--attr-min`, `--attr-max`, and `--control-value` in JavaScript on `input`, provide a `@supports not (opacity: progress(1, 0, 100))` `calc()` fallback, and update `aria-valuetext` with the formatted unit string (e.g., `"18% discount — triggers Deal Desk review"`).
2. **Form Sandboxes (`Validate After Interaction`):**
   - Place format/policy hints **above** the `<input>` linked via `aria-describedby` so mobile keyboards and popovers never obscure rules.
   - Style error borders/messages via `:user-invalid` (with a lightweight `blur`/`input` fallback class if needed) rather than `:invalid` so learners are not punished with red error states on the first keystroke, and keep `aria-invalid` synchronized on `blur`/`input`.
3. **Screen Reader Live Announcements:**
   - Include one centralized `<div id="sr-announcer" class="visually-hidden" aria-live="polite" aria-atomic="true"></div>` and push concise outcome announcements into it when learners trigger feedback, filter results, or complete an activity.
4. **Accessible Inline SVGs (`Visual Explainers`):**
   - Never bake sentences into `.png` exports. Render diagrams with HTML cards/CSS Grid or inline `<svg role="img" aria-labelledby="svg-title svg-desc">` paired with `<title>` + `<desc>` (or a companion semantic `<table>` / list summary) and populate SVG `<text>` nodes from `COPY` so every label localizes cleanly.
