# Web, app and SaaS product profile (optional)
Use for any website, web system, app or SaaS. Same MSS and risk levels as the rest of the framework; this profile adds no dependencies. The rules live in the [product-web-saas skill](../../.agents/skills/product-web-saas/SKILL.md); the short checklist to paste into specs is [checklist.md](../templates/web-saas/checklist.md).

| Stage | What the profile adds |
| --- | --- |
| Inspect | Read the contract file and the design system; list the terms the product already uses |
| Specify | Approved visual prototype saved in the spec folder; applicable rules and the checklist in the feature spec; new features disabled by configuration until their contract is ready |
| Implement | Tokens only, shared shell and components, integer cents, session in memory plus httpOnly cookie |
| Verify | Test script per feature, unit and end-to-end tests, axe, visual regression in light and dark at 1366, 1920 and 375 px, performance protocol |
| Deliver | Final report (done, evidence, limitations, pending); at least 5 real users before a phase is called ready |

Start a project with `python kit/spection.py init my-app --profile web-saas`. The profile copies the skill and the checklist into the project and adds a minimal `CLAUDE.md` that points to `AGENTS.md`. Without the flag, the generated `AGENTS.md` still carries the short product section.

Limits: the profile does not run tools. Axe, visual regression and performance runs must come from the project's own CI. A rule without a tool needs a named human reviewer. Legal, security and accessibility decisions go to qualified reviewers. Release follows the AGENTS.md GO/PILOT/NO-GO rules; no merge or deploy without explicit approval.
