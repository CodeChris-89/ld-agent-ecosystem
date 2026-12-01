# Reusable HTML/SVG Starter Archetypes (`interactive-code-and-visuals`)

Adapt these clean, tested patterns to the initiative's exact `BO-*` behavioral objectives, SME artifacts, and Glossary terms. Never leave placeholder lorem ipsum—ground every field, number, and consequence in the Confluence LDS and SME inputs.

---

## Pattern 1: Worked Example / "Spot-the-Risk" Redline Inspector

**Best for:** Reviewing realistic quotes, emails, contracts, tickets, or AI prompts (`BO-*` error detection & judgment) where Rise's native Multiple Choice gives away the answer too easily.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Artifact Redline Inspector</title>
  <style>
    :root {
      --font-sans: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
      --brand-accent: #0F52BA;
      --brand-accent-tint: #EFF6FF;
      --surface-canvas: #FFFFFF;
      --surface-subtle: #F8FAFC;
      --border-subtle: #E2E8F0;
      --border-strong: #CBD5E1;
      --text-primary: #0F172A;
      --text-secondary: #475569;
      --status-optimal-bg: #F0FDF4;
      --status-optimal-border: #15803D;
      --status-optimal-text: #14532D;
      --status-caution-bg: #FFFBEB;
      --status-caution-border: #B45309;
      --status-caution-text: #78350F;
      --status-risk-bg: #FEF2F2;
      --status-risk-border: #B91C1C;
      --status-risk-text: #7F1D1D;
    }
    *, *::before, *::after { box-sizing: border-box; }
    body { margin: 0; font-family: var(--font-sans); color: var(--text-primary); background: var(--surface-canvas); line-height: 1.55; }
    .visually-hidden:where(:not(:focus-within, :active)) {
      position: absolute !important; clip-path: inset(50%) !important; overflow: hidden !important;
      width: 1px !important; height: 1px !important; margin: -1px !important; padding: 0 !important; border: 0 !important; white-space: nowrap !important;
    }
    .ld-widget { max-inline-size: 840px; margin-inline: auto; padding: 1.25rem; border: 1px solid var(--border-subtle); border-radius: 10px; }
    .ld-header { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 0.75rem; margin-block-end: 1rem; }
    .ld-title { margin: 0; font-size: 1.15rem; font-weight: 700; }
    .ld-progress { font-size: 0.875rem; font-weight: 600; color: var(--brand-accent); background: var(--brand-accent-tint); padding: 0.25rem 0.65rem; border-radius: 999px; }
    .ld-instruction { margin: 0 0 1rem; color: var(--text-secondary); font-size: 0.95rem; }
    .artifact-card { border: 1px solid var(--border-strong); border-radius: 8px; background: var(--surface-subtle); padding: 1rem; display: grid; gap: 0.65rem; }
    .clause-btn {
      display: flex; justify-content: space-between; align-items: flex-start; gap: 0.75rem;
      inline-size: 100%; min-block-size: 2.75rem; padding: 0.75rem 0.9rem;
      border: 1px solid var(--border-subtle); border-radius: 6px; background: var(--surface-canvas);
      color: var(--text-primary); font: inherit; text-align: start; cursor: pointer;
    }
    .clause-btn:hover { border-color: var(--brand-accent); }
    .clause-btn:focus-visible { outline: 2px solid var(--brand-accent); outline-offset: 3px; }
    .clause-btn[data-state="risk"] { background: var(--status-risk-bg); border-color: var(--status-risk-border); color: var(--status-risk-text); }
    .clause-btn[data-state="safe"] { background: var(--status-caution-bg); border-color: var(--status-caution-border); color: var(--status-caution-text); }
    .clause-tag { font-size: 0.78rem; font-weight: 700; white-space: nowrap; padding: 0.15rem 0.5rem; border-radius: 4px; border: 1px solid currentColor; }
    .feedback-box { margin-block-start: 1rem; padding: 0.9rem 1rem; border-radius: 8px; border-inline-start: 4px solid var(--brand-accent); background: var(--surface-subtle); font-size: 0.92rem; }
    .complete-banner { margin-block-start: 1rem; padding: 0.85rem 1rem; border-radius: 8px; border: 1px solid var(--status-optimal-border); background: var(--status-optimal-bg); color: var(--status-optimal-text); font-weight: 600; }
  </style>
</head>
<body>
  <main class="ld-widget">
    <div class="ld-header">
      <h2 class="ld-title" id="w-title"></h2>
      <span class="ld-progress" id="w-progress"></span>
    </div>
    <p class="ld-instruction" id="w-instruction"></p>
    <div class="artifact-card" id="w-list" role="group" aria-labelledby="w-title"></div>
    <div class="feedback-box" id="w-feedback" hidden></div>
    <div class="complete-banner" id="w-complete" hidden></div>
    <div id="sr-announcer" class="visually-hidden" aria-live="polite" aria-atomic="true"></div>
  </main>

  <script>
    const COPY = {
      locale: "en",
      pageTitle: "CPQ Quote Pre-Submission Audit",
      heading: "Inspect Draft Quote #Q-4092 Before Submission",
      instruction: 'Select the 2 fields that will trigger an automatic Deal Desk bounce-back if you click "Submit for Approval".',
      progressTemplate: "Risks spotted: {found} / {total}",
      inspectLabel: "Inspect",
      riskBadge: "Policy Risk",
      validBadge: "Compliant",
      completeBanner: "Audit complete! Fixing manual discount overrides and blank SLA notes cuts 3-day approval delays.",
      clauses: [
        {
          id: "c1",
          text: 'Subscription Term: 36 Months | Billing Frequency: Annual Upfront',
          isRisk: false,
          rationale: "Standard 36-month annual billing matches approved enterprise terms—no exception routing needed."
        },
        {
          id: "c2",
          text: 'Year 1–3 Discount: 32% Manual Line-Item Override (Ramp Schedule: Not Applied)',
          isRisk: true,
          rationale: 'Risk spotted: Manual line-item overrides above 20% trigger a margin hold. Configure tiered pricing inside "Ramp Schedule" instead.'
        },
        {
          id: "c3",
          text: 'Custom SLA Addendum Attached: Yes | "Deal Desk Justification" Field: [Blank]',
          isRisk: true,
          rationale: 'Risk spotted: Whenever a non-standard SLA is attached, leaving "Deal Desk Justification" blank causes Legal to reject the quote automatically.'
        },
        {
          id: "c4",
          text: 'Primary Contact & Signed Mutual NDA Linked in "Opportunity Hub"',
          isRisk: false,
          rationale: "Compliant: Linking the executed NDA satisfies pre-quote compliance."
        }
      ]
    };

    document.documentElement.lang = COPY.locale;
    document.title = COPY.pageTitle;

    const totalRisks = COPY.clauses.filter((c) => c.isRisk).length;
    const foundRisks = new Set();

    const titleEl = document.getElementById("w-title");
    const progEl = document.getElementById("w-progress");
    const instEl = document.getElementById("w-instruction");
    const listEl = document.getElementById("w-list");
    const fbEl = document.getElementById("w-feedback");
    const compEl = document.getElementById("w-complete");
    const srEl = document.getElementById("sr-announcer");

    titleEl.textContent = COPY.heading;
    instEl.textContent = COPY.instruction;

    function updateProgress() {
      progEl.textContent = COPY.progressTemplate
        .replace("{found}", String(foundRisks.size))
        .replace("{total}", String(totalRisks));
    }

    function notifyRiseBlockComplete() {
      try {
        if (window.parent && window.parent !== window) {
          window.parent.postMessage({ type: "complete" }, "*");
        }
      } catch (_) {}
    }

    COPY.clauses.forEach((clause) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "clause-btn";
      btn.setAttribute("aria-pressed", "false");

      const labelSpan = document.createElement("span");
      labelSpan.textContent = clause.text;

      const tagSpan = document.createElement("span");
      tagSpan.className = "clause-tag";
      tagSpan.textContent = COPY.inspectLabel;

      btn.append(labelSpan, tagSpan);

      btn.addEventListener("click", () => {
        btn.setAttribute("aria-pressed", "true");
        btn.dataset.state = clause.isRisk ? "risk" : "safe";
        tagSpan.textContent = clause.isRisk ? COPY.riskBadge : COPY.validBadge;

        fbEl.hidden = false;
        fbEl.textContent = clause.rationale;

        if (clause.isRisk) {
          foundRisks.add(clause.id);
          updateProgress();
        }

        let announcement = clause.rationale;
        if (foundRisks.size === totalRisks && compEl.hidden) {
          compEl.hidden = false;
          compEl.textContent = COPY.completeBanner;
          announcement += " " + COPY.completeBanner;
          notifyRiseBlockComplete();
        }
        srEl.textContent = announcement;
      });

      listEl.appendChild(btn);
    });

    updateProgress();
  </script>
</body>
</html>
```

---

## Pattern 2: Interactive Decision Router + Printable Job Aid (Modality `Job aid` or Rise Code Block)

**Best for:** Multi-criteria policy routing, escalation triage, or software path selection where learners need both **interactive case practice in Rise** and a **1-click printable/bookmarkable desk reference** on the job.

- **Key Structural Elements:**
  1. Interactive `<fieldset>` / `<legend>` radio or button-group filters at top (`class="no-print"` on reset controls) that instantly narrow down the exact **Action Path**, **Required Fields / DNT UI Buttons**, **SLA / Approver**, and **Common Pitfall**.
  2. A `"Print / Save Quick Reference"` button (`window.print()`) paired with a `<section class="print-matrix">` summary table so printing exports all decision rules cleanly onto 1 page!
  3. Optional **"Test Yourself on a 30-Second Case"** toggle at the bottom when embedded inside Rise so the same tool serves as active `BO-*` practice.

---

## Pattern 3: What-If Trade-Off Slider & Form Sandbox

**Best for:** Quantitative or multi-factor trade-offs (pricing discount vs. approval SLA, prompt specificity vs. hallucination risk, staffing buffer vs. queue wait) or practicing complex form validation rules without live staging access.

- **Key Structural Elements:**
  1. Native `<label for="slider-1">` + `<input type="range" id="slider-1" min="0" max="40" step="5" value="10">` using separate `::-webkit-slider-*` and `::-moz-range-*` CSS blocks, `--control-value` JS sync, `@supports not (opacity: progress(1, 0, 100))` fallback, and dynamic `aria-valuetext`.
  2. Live outcome dashboard cards showing real-time business consequences (e.g., `Auto-Approved (<2 mins)` → `Manager Sign-Off (24h)` → `CFO + Legal Hold (5+ days)`), always combining **text badge + icon + border** rather than color alone.
  3. For form-entry sandboxes: format rules listed **above** the `<input>` via `aria-describedby`, post-interaction `:user-invalid` styling synced with `aria-invalid`, and realistic workplace consequence feedback on submit.
