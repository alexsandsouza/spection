# Product experience profile: websites, web systems, apps and SaaS

Apply this profile to every change that touches a user interface, a user-facing flow or the contract behind it. It adds no mandatory documents: record the applicable rules in the existing feature spec and link actual evidence. Choose the risk level per change as in `AGENTS.md`; financial, authentication and data-correction rules are Advanced or Critical by default.

## 1. Design system first
| Rule | Minimum evidence |
| --- | --- |
| Tokens before screens: semantic colors (e.g. income, expense, payable, receivable, warning, reminder), layered surfaces, type scale, spacing and radii. No hard-coded colors in components. | Token file reviewed; lint or search shows no raw colors in feature code |
| Light and dark themes have their own values for every token; dark depth comes from lightness, not shadows. | Screenshots of both themes |
| WCAG AA contrast measured on the rendered page. | Automated accessibility report (e.g. axe) with zero contrast violations |
| Color is never the only signal: pair it with an icon, sign or text. | Review of status, badges and charts |
| Alignment: equal-column grids, fixed-column lists, same-width buttons for the same action, touch targets of at least 44 px. | Screenshots at 375, 1366 and 1920 px, no horizontal scroll |
| One shared shell (header, grouped navigation with icons) and shared components for indicators, selectors, fields, dialogs and empty states. | Components reused, not copied |
| New screens start from an approved visual prototype stored with the spec. | Prototype export linked in the spec |
| A visual standard guide (one page) is approved before the first screens and stored with the specs: type scale, brand and interface colors, semantic colors, spacing and radii, composition rules. Every new screen is checked against it. | Guide export linked in the design-system document; review notes per screen |
| Fixed type scale, used everywhere. Reference values: page title 22, card title 19, label 12 uppercase, body 15, helper text 14, displayed data 16, list amount 16, card amount 24, highlight amount 34–40, button 15 with height 44 (px). Projects may change the values once, in the design-system document, never per screen. | Design-system document lists the scale; no ad-hoc font sizes in feature code |
| Money display: cents inline ("R$ 1.380,00") by default; raised (superscript) cents only for highlight amounts of 28 px or more. The decimal separator stays on the baseline with the integer part. Tabular numbers in all amounts. | Single shared money component; screenshots of list, card and highlight |
| Sign and color follow the value: zero is neutral gray with no sign; positive or income in green with "+"; negative or expense in red with "−"; results (balance, forecast) take the color of their sign. | Unit tests for zero, positive and negative; screenshots |
| Page structure is always: standard header → action bar (selectors and filters left, primary action right) → indicator strip when relevant → content in an equal-column grid. | Screenshots of each screen against the guide |
| Displayed data versus editable field: displayed data has a 12 px uppercase label above a 16 px value; editable fields use the shared field component (label on the border, height 52). Never mix both styles in one card. | Review of each form and profile screen |
| Section menus: 20 px icon, 15 px text, 46 px item height, and only the current item highlighted. | Screenshot of hover and current state |
| Fill the screen sensibly: on dashboards and lists, short blocks may sit side by side; no wide, nearly empty card. Content keeps a maximum width (reference 1240 px) and forms a reading width (reference 720 px). | Screenshots at 1366 and 1920 px |
| Settings screens (My account, preferences, organization): one section at a time. Section menu on the left and only the chosen section on the right, each with its own address (e.g. /my-account/security), so the browser Back button and links work. Never all sections stacked on one page, nor a new window or tab per feature. On mobile, the first screen is the section list and each section opens full screen with "← Back". | Navigation test between sections, browser Back, screenshots at 375 and 1366 px |
| Sensitive actions (change password, export data, delete account, end sessions) open in their own dialog; the page shows only the status and the button. Confirmation fields never sit loose on the page, where the browser autofills them. | Dialog test and screenshot showing empty fields on open |

## 2. User experience
| Rule | Minimum evidence |
| --- | --- |
| Plain language; no internal terms on screen (API, endpoint, mock, flag, staging). | Copy review |
| One name per concept, identical in navigation, titles, messages, help and search. | Copy review; search aliases for renamed items |
| First use never blocks: seed the data a new account needs (e.g. default categories) and teach the next step in empty states. | End-to-end test on a brand-new account |
| Onboarding progress has a single source of truth. | Test comparing every place that shows progress |
| At most one floating element, and it never covers content. | Screenshots at all breakpoints |
| Indicators, cards and chart segments that look clickable open the matching filtered list. | End-to-end test per link |
| Confirm only high-impact actions (delete, reverse, changes that recalculate history); reversible actions offer Undo. Never announce an action that is not available. | Tests of confirmation and undo paths |
| Missing data always has a way forward: never show "Not provided" without a way to fill it in; hide actions that do not exist yet instead of showing disabled placeholders. Avatars use the person's name initials; without a name, a person icon (never letters from the e-mail). | Copy and screenshot review of empty profile states |
| Standard SaaS areas when applicable: My account (profile, security, preferences, notifications, organizations and people, plan, privacy and data), schedule/reminders and change history. | Spec states which areas apply |

## 3. Data correctness
| Rule | Minimum evidence |
| --- | --- |
| Money is stored and transferred as integer minor units (or exact decimals), never floating point. | Contract and schema review |
| Money inputs follow the user's locale (pt-BR: dot = thousands, comma = decimals), show a formatted confirmation, ask before guessing an ambiguous format, and never use parseFloat/Number on formatted text. | Parser unit tests; end-to-end test typing "1.380" |
| Time series respect each record's start date (no balance before an account exists) and a defined time zone. | Test with a record created mid-period |
| Users can always correct their data: edit with optimistic concurrency (ETag), delete to a restorable trash, reverse settled records instead of editing them. | API and UI tests for each path |
| Append-only audit trail: who, when, before, after and origin (user, import, recurrence, system). Users can see their own history. | Audit tests; history visible in UI |
| Privacy: retention and access to logs defined; export and account deletion available; qualified LGPD/privacy review. | Review record |

## 4. Front-end and back-end contract
| Rule | Minimum evidence |
| --- | --- |
| One contracts file is the single source of truth, with status per endpoint (ready, in staging, pending) and date. | Contracts file updated in the same change |
| The front end never depends on a back end that is not running: new capabilities ship disabled by configuration until their contract is ready. | App works against the currently deployed back end |
| Fictitious data is always labeled, never mixed with real data, and never simulates that an action succeeded. | Review of mocks and labels |
| Each agent has a role (e.g. front end, back end), its own working folder (worktree) and branches, and does not change the other's area; hand off through the contracts file or `.spection/state.md`. | Branch and handoff record |

## 5. Session and security
| Rule | Minimum evidence |
| --- | --- |
| Access token in memory only; refresh token in an httpOnly, Secure, SameSite cookie with rotation and CSRF protection; reloading the page keeps the session. | Reload test in the real local environment |
| Rate limits return a clear message with the waiting time (Retry-After). | Negative test |
| No secrets, passwords or database backups in the repository; local folders and `.env*` ignored. | Secret scan and `.gitignore` review |

## 6. Quality and verification
| Rule | Minimum evidence |
| --- | --- |
| A test script per release (feature, steps, expected result, status, observation) executed before delivery. | Completed test sheet linked in the release record |
| Unit and end-to-end tests; visual regression in both themes at 375, 1366 and 1920 px. | CI results |
| Performance with a fixed, documented protocol: LCP < 2.5 s, INP < 200 ms, CLS < 0.1, median of several runs, outside the PR-blocking suite. | Protocol file and measured results |
| Before a phase is considered done, at least five real users perform its main tasks unaided. | Session notes and issues raised |

## 7. Working with agents
- Spec before code; human approval before implementing, merging or deploying.
- One conversation per task or spec, with a closed scope: report anything outside it instead of doing it.
- One documented command to start and stop the local environment.
- Keep the pull request queue short; merge in the documented order instead of stacking branches.
- Every task ends with a short report: what changed, actual evidence, limitations and pending items.
