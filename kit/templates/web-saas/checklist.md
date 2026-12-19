# Web, app and SaaS checklist
Paste into the feature spec. Mark each line PASS, FAIL, N/A (reason) or DEFERRED (owner, trigger) and link the evidence. Details: `.agents/skills/product-web-saas/SKILL.md`.

**Feature / spec:** [id]  **Date:** [date]  **Reviewer:** [name]

| # | Check | Status | Evidence |
|---|---|---|---|
| 1 | Tokens only (no fixed color in components); own values for light and dark | | |
| 2 | Contrast AA on the rendered page (axe, zero serious/critical); color never alone | | |
| 3 | Alignment, equal widths, click targets >= 44 px; one shared shell and shared components | | |
| 4 | Visual prototype approved before coding and saved in the spec folder | | |
| 5 | Plain language, one name per thing, no technical terms on screen | | |
| 6 | Empty states teach the next step; first use never blocks (starter data created with the account) | | |
| 7 | At most one floating element, never covering content; numbers link to the filtered list | | |
| 8 | Confirmation only for high-impact actions; reversible actions use Undo | | |
| 9 | Money in integer cents; locale parser tested; "Value: R$ ..." confirmation; no parseFloat/Number on formatted text | | |
| 10 | Time zone defined; opening date respected in historical series | | |
| 11 | Edit with versioning, restorable delete, reversal of settled items; append-only audit with origin | | |
| 12 | LGPD: retention, log access, export and delete defined | | |
| 13 | Contract file with status and date per endpoint; new feature off by configuration until ready | | |
| 14 | Fictitious data labeled and never mixed with real data; no simulated success | | |
| 15 | Access token in memory only; refresh in httpOnly/Secure/SameSite cookie with rotation and CSRF; reload keeps session | | |
| 16 | Attempt limit with clear message and waiting time; no secrets or backups versioned | | |
| 17 | Feature test script run; unit and end-to-end tests pass | | |
| 18 | Visual regression, light and dark, 1366/1920/375 px, no horizontal scroll | | |
| 19 | Performance protocol: LCP < 2.5 s, INP < 200 ms, CLS < 0.1 (median of several runs, outside the PR gate) | | |
| 20 | Tested with at least 5 real users before the phase is called ready | | |
| 21 | Spec approved before code; closed scope; start/stop command documented; short PR queue | | |
| 22 | Final report: done, evidence, limitations, pending | | |
