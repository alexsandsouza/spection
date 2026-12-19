---
name: product-web-saas
description: Rules for any website, web system, app or SaaS - design system first, plain-language UX, correct money and dates, front-end/back-end contracts, session security, verification and agent workflow. Load at project start and when specifying or reviewing a user-facing feature.
---

# SPECTION Skill: product-web-saas

## Goal
Make a user-facing product correct, consistent and safe from day one. Each rule is verifiable: it names the evidence that proves it. Apply the rules proportionally (see `AGENTS.md` risk levels); record which rules apply, which are NOT APPLICABLE (with reason) and which are DEFERRED (owner and trigger) in the existing feature spec. Never invent evidence.

## Inputs
- Approved product brief, PRD and the feature spec being written or reviewed
- `contracts.md` (or the project's contract file) and the design system, if they exist
- Human feedback and constraints

## Workflow
1. Read `AGENTS.md`, then only the sections below that the change touches.
2. For each applicable rule, add the evidence to the feature spec (test, tool report, prototype link, review note).
3. Mark each rule PASS / FAIL / NOT APPLICABLE / DEFERRED in the checklist (`docs/web-saas-checklist.md`, or `kit/templates/web-saas/checklist.md` in this repository).
4. Report evidence, limitations and pending items; stop at the human approval checkpoint.

## 1. Design system first
| Rule | Evidence |
| --- | --- |
| Tokens before screens: colors with meaning (income, expense, payable, receivable, alert, reminder), layered surfaces, typography, spacing, radii. No fixed color inside a component. | Search finds no literal color in components; token file reviewed |
| Light and dark themes have their own value for every token; in dark, depth comes from luminosity, not shadow. | Token table with both values; visual regression in both themes |
| WCAG AA contrast, checked on the rendered page. | Automated axe run with zero serious or critical violations |
| Color is never alone: always color plus icon, sign or text. | Review of states and charts; screenshots |
| Alignment: equal-column grids, fixed-column lists, same width for buttons with the same function, clickable areas of at least 44 px. | Visual regression; automated target-size check |
| One shell (header, side menu with groups and icons) reused on every screen; shared components for indicators, selectors, fields, dialogs and empty states. | One shell component in use; no per-screen copies |
| Approved visual prototype BEFORE coding a new screen, exported to the spec folder. | Prototype file in `specs/<feature>/` and approval note |

## 2. User experience
| Rule | Evidence |
| --- | --- |
| Plain language; no technical term on screen (API, endpoint, mock, homologation, flag). | Text search in the UI source and a screenshot review |
| One name per thing, identical in menu, titles, messages and help; no two features share a name. | Glossary of product terms; text search |
| Empty states teach the next step. | One test or screenshot per list |
| First use never blocks: required starter data (for example default categories) is created together with the account or organization. | End-to-end test from a new account to the first entry |
| Getting-started steps have a single source of state. | One state store; test |
| At most one floating element, and it never covers content. | Visual test at 375 px and 1366 px |
| Cards, indicators and charts that show a number link to the list already filtered by it. | End-to-end test per link |
| Confirm only high-impact actions (delete, reverse, change data that recalculates history); reversible actions use "Undo". | Review of each action; tests |
| Standard SaaS areas: My account (profile, security, preferences, notifications, organizations and people, plan, privacy and data), Agenda/reminders and change history. | Routes and menu entries exist, or each is DEFERRED with an owner |

## 3. Correct data
| Rule | Evidence |
| --- | --- |
| Money is stored and moved as integer cents (or exact decimal), never floating point. Inputs follow the user's locale (pt-BR: dot = thousands, comma = decimal) and show a "Value: R$ ..." confirmation. | Parser unit tests for the locale, including thousands and invalid input |
| No `parseFloat` or `Number` on user-formatted text. | Lint rule or search in the repository |
| Time zone is defined; the opening date is respected in historical series (no balance before the account exists). | Test with an account opened mid-period |
| The user can correct what they registered: edit with version control (ETag), delete to a restorable trash, reverse what is already settled. | Contract and end-to-end tests |
| Audit is append-only: who, when, before, after and ORIGIN (user, import, system routine). | Test that audit rows cannot be changed |
| LGPD: log retention and access defined; export and delete personal data. | Documented policy; export and deletion tests; qualified legal review |

## 4. Front-end and back-end contract
| Rule | Evidence |
| --- | --- |
| One contract file is the single source, with a status per endpoint (ready / in homologation / pending) and a date. | `contracts.md` with statuses and dates |
| The front end never depends on a back end that is not live: a new feature ships disabled by configuration until its contract is ready. | Configuration flag, default off; test that the app works with the flag off |
| Fictitious data is always labeled ("Fictitious data"), never mixed with real data, and no action pretends to have worked. | Test that real sessions show no sample records |
| Each agent has its own role (for example front end and back end), its own worktree and its own branches; one does not change the other's area. | Branch and worktree list; review of changed paths |

## 5. Session and security
| Rule | Evidence |
| --- | --- |
| Access token only in memory; refresh token in an httpOnly, Secure, SameSite cookie with rotation and CSRF protection. Reloading the page keeps the session. | Tests: no token in web storage; reload keeps the session; CSRF rejection |
| Attempt limits show a clear message and the waiting time (`Retry-After`). | Test with a 429 response |
| No secret, password or database backup is versioned; `.env*` and local folders are in `.gitignore`. | Secret scanner in CI; `.gitignore` review |

## 6. Quality and verification
| Rule | Evidence |
| --- | --- |
| A test script per feature (sheet with status and notes) is run before each delivery. | Filled script attached to the delivery |
| Unit and end-to-end tests; visual regression in light and dark at 1366, 1920 and 375 px with no horizontal scroll. | CI report and approved screenshots |
| Performance with a fixed, documented protocol: LCP < 2.5 s, INP < 200 ms, CLS < 0.1; run outside the pull-request gate, using the median of several runs. | Protocol document and results |
| At least 5 real users test before a phase is considered ready. | Session notes (no personal data) |

## 7. Agent workflow
| Rule | Evidence |
| --- | --- |
| Spec before code (SPECTION + SDD); human approval before implementing, merging or deploying. | Approved spec; pull request approval |
| One conversation per task or spec; closed scope ("do nothing outside this list; report anything else you find"). | Task description; report of out-of-scope findings |
| One documented command to start and stop the local environment. | Command in the README; run once |
| Short pull request queue: avoid stacks of branches; merge in the documented order. | Queue documented in the README or release record |
| Final report of each task: what was done, evidence, limitations and pending items. | Report in the pull request |

## Safety & quality
Do not fabricate requirements, approvals, test output, user research, sources or status. Never disclose secrets or real personal or financial data; use fictitious fixtures. These rules support, and never replace, qualified legal, security and accessibility review. A rule that cannot be checked by a tool needs a named human reviewer.

## Deliverable
The completed checklist with evidence per rule, open items classified as BLOCKER, DEFERRED or NOT APPLICABLE, and the next human approval checkpoint.
