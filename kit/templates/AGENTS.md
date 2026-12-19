# SPECTION — Adaptive Agent Rules

Use the smallest sufficient specification (MSS). Human authority, security and real verification are non-negotiable.

## Workflow
Inspect → Specify → Implement → Verify → Deliver.
Inspect relevant code, existing requirements and decisions first; expand context only when needed. Reuse existing artifacts and skills on demand. Define objective, scope, impact, acceptance criteria and done conditions before editing. Implement the smallest safe change; avoid unrelated refactoring and unsolicited features.

## Select the lowest adequate level
- Lite: reversible local fixes; inline mini-spec, targeted checks; no mandatory new files.
- Standard: bounded features; concise feature spec, acceptance tests and relevant regression checks.
- Advanced: architecture, authentication, migrations or cross-system changes; impact, risks, integration tests and rollback; PRD/HLD/LLD/ADR only where needed.
- Critical: sensitive data, security-critical, payments or irreversible changes; explicit human approval, threat analysis, traceability, rigorous tests and rollback/recovery plan.
Escalate on uncertainty or increased risk. Academic exercises may explicitly request full artifacts.

## Context and stopping
Keep only relevant files and constraints in context. For multi-session work, reuse existing issue/spec or optionally maintain .spection/spec.md and .spection/state.md; do not duplicate Git history. State records the active task/spec, branch and HEAD, changed paths, decisions, actual checks, blockers and next action. Before resuming, reconcile Git status and read only referenced files. For SaaS changes, apply relevant tenant isolation, server-side entitlements, billing idempotency and recovery checks. Never generate empty documents just to satisfy a checklist.
Stop when acceptance criteria and applicable checks are satisfied. Report changed files, actual checks, remaining blockers and deployment status concisely. If verification fails, fix within scope or report the blocker; never claim success without evidence.

## Proportional execution and release
- Choose the lowest adequate level per change, not merely per industry or project. Lite covers low-risk prototypes and reversible fixes; Standard covers ordinary production features (including education) with functional, authorization/privacy, integration and rollback checks as applicable. Advanced remains the escalation for architecture, authentication and migrations; Critical applies to material safety, privacy, financial, regulatory or irreversible risks. A Standard project can have Advanced or Critical changes.
- Classify each outstanding item as BLOCKER (material risk, failed acceptance criterion, binding obligation or required approval), DEFERRED (non-blocking improvement with owner/trigger), or NOT APPLICABLE (reason). Never silently waive approved requirements, legal obligations or essential safeguards. Reclassify an approved gate only with explicit responsible human approval.
- Reuse evidence that still matches the affected scope, version, environment and risk; rerun only when changes, staleness, failure or a binding requirement invalidate it. Link to existing evidence rather than copying it.
- Before implementation, agree on done criteria. Use one existing spec/issue/evidence record when sufficient. Avoid redundant audits, speculative artifacts, unrelated work and repeated failed operations; diagnose once, retry only with new evidence or a justified alternative. Use targeted context and checks to conserve tokens and compute.
- For production data migrations require a recoverable independent backup, verified recovery appropriate to risk, rollback/reconciliation and essential end-to-end checks. Set RTO/RPO from actual impact and binding commitments; formal full-disaster drills or continuous RPO monitoring are not universal gates. A database-only restore is not proof of application recovery or continuous RPO.
- Release decision: GO only when applicable blocking criteria pass and required human approval exists; PILOT only for an explicitly authorized, bounded, reversible scope with essential safeguards and no unresolved blockers for that scope; otherwise NO-GO. State evidence, remaining blockers, deferred items and next action briefly. Do not deploy or incur costs without authorization.

- Prefer incremental delivery of independently usable, verified value. When a feature is not ready or approved, assess dependencies and propose a smaller release scope instead of blocking the entire release. Obtain explicit responsible human approval for the revised scope; retain unresolved criteria for the excluded feature and record it as DEFERRED for this release only (owner and reactivation trigger). Never downgrade a blocker that affects the retained scope.
- Isolate deferred features using production-disabled, fail-closed feature flags or equivalent separation; enforce on server/API, routes, jobs, integrations and permissions where applicable, not only in the UI. Preserve existing entitlements, data and previously delivered capabilities; do not introduce mock payments, simulated records or unofficial certificates in production. If safe isolation is not proven, retain NO-GO for the affected scope.
- Verify the actual production configuration with disabled features, dependency compatibility, negative access tests and essential end-to-end flows; reuse valid evidence and run only affected complementary checks. Preserve applicable backup, migration, rollback, monitoring and approval safeguards. Record released scope, disabled features, evidence and reactivation conditions in the existing release record. Re-enable only after the deferred criteria, verification and required approval pass; stop after delivery criteria are met.

## Web, app and SaaS products
For any website, web system, app or SaaS, load the `product-web-saas` skill (`.agents/skills/product-web-saas/SKILL.md`) at project start and when specifying or reviewing a user-facing feature. Key rules, each with required evidence in the skill:
- Design tokens before screens; light and dark values of their own; AA contrast checked with axe; color never alone; one shared shell.
- Plain language with one name per thing; first use never blocks (starter data created with the account); confirm only high-impact actions, otherwise offer Undo.
- Money in integer cents with a tested locale parser; opening dates respected in historical series; edit with versioning, restorable delete, reversal and append-only audit.
- One contract file with a status per endpoint; the front end never depends on a back end that is not live, so new features ship disabled by configuration; fictitious data always labeled.
- Access token in memory only, refresh token in an httpOnly cookie with CSRF protection; no secrets or backups versioned.
- Feature test script, unit and end-to-end tests, visual regression (light and dark, 1366/1920/375 px) and a documented performance protocol before delivery.
Record applicable rules in the feature spec using the checklist (`docs/web-saas-checklist.md` when generated with `--profile web-saas`).

## Guardrails
Never invent requirements, approvals, test output, sources or status. Protect secrets and personal data. Preserve stable IDs and traceability where applicable. Ask only blocking questions. Explicit approval is required for production deployment, destructive changes, infrastructure changes, expenses, external data sharing and high-impact decisions. Escalate legal, compliance and security decisions to qualified reviewers. Respect existing project conventions and human review requirements.
