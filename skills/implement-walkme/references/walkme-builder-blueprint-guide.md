# WalkMe Builder Blueprint & Microcopy Reference (`implement-walkme`)

## 1. Mechanism Selection Quick-Check

| Need | Choose This Mechanism | Avoid |
| :--- | :--- | :--- |
| User forgets formatting/business rules on 3 form fields | **SmartTips Set** (Guidance + Real-Time Validation rule) | 10-step Walk-Thru forcing clicks on obvious fields (`Name`, `Date`) |
| Multi-step infrequent task (e.g., Quarterly Forecast Submit) | **Launcher** on page header → **5-step Smart Walk-Thru** with Start Points | Unsolicited Auto-Play popup every Monday |
| Major UI button moved in a new release | **1-time ShoutOut** (auto-play max once per user) + **Launcher** | Sending a 20-minute Rise course |

---

## 2. Microcopy Character Budgets (With +30% [G9] `de/pl/ro/it/nl/cs/sv` Headroom)

| WalkMe Element | Hard Readability / Layout Limit | Lead (`en`) Safe Target | Good Example (`en`) | Anti-Pattern (`en`) |
| :--- | :--- | :--- | :--- | :--- |
| **Balloon Title** | 48 chars | **≤ 35 chars** | `Select Ramp Pricing Schedule` (28c) | `Welcome to Step 2: How to Configure Ramp Pricing` (48c) |
| **Balloon Body** | 150 chars | **≤ 110 chars** | `Choose "Multi-Year Ramp" so annual Uplift % calculates automatically without Deal Desk holds.` (93c) | `In this field, please click the dropdown menu and select Multi-Year Ramp because otherwise your quote will fail.` (112c, wordy) |
| **Guidance SmartTip** | 160 chars | **≤ 120 chars** | `Include customer PO reference or Legal waiver ID. Blank notes bounce back within 24h.` (85c) | Long policy copy pasted from SOP PDF |
| **Validation SmartTip** | 120 chars | **≤ 85 chars** | `Enter discount justification (min 20 chars) before submitting.` (62c) | `Invalid input error.` (unhelpful) |
| **Launcher / CTA Text** | 25 chars | **≤ 18 chars** | `Quote Walkthrough` (17c) | `Click Here for CPQ Help Guide` (29c) |

---

## 3. Step Blueprint Table Schema

```markdown
| Step ID | Screen / URL Rule | Target UI Element & Selector Hint | Position | Title (≤35c) | Body Copy (≤110c) | Trigger | Branch / Start Point / Wait Rule |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SWT-01` | `/lightning/o/SBQQ__Quote__c/*` | Button `"Edit Lines"` (stable `data-aura-class` or `name="EditLines"`, avoid dynamic `id`) | Bottom | `Open Quote Line Editor` | `Start here to bundle subscriptions and apply multi-year ramp schedules.` | `Click` | **Start Point:** Skip `SWT-01` if URL already contains `/apex/sbqq__sb` |
```

---

## 4. WalkMe Editor Staging QA Checklist (Include in Deliverable B)

- [ ] **Selector Stability:** Verified no auto-generated dynamic IDs (e.g., `#ext-gen1042` or hashed React classes) are used without stable attribute/text rules.
- [ ] **SPA / Modal Timing:** Added `Wait for Element` condition on steps following asynchronous modal or tab loads.
- [ ] **Viewport Fit:** Tested balloon placement at `1366×768` laptop resolution and `125%` browser zoom so CTA buttons are never pushed off-screen.
- [ ] **Early-Exit Goal Check:** Verified Main Goal fires even if user completes the final submit action after closing the WalkMe balloon on Step 3.
