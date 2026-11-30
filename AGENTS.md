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
Keep only relevant files and constraints in context. For multi-session work, reuse existing issue/spec or optionally maintain .spection/spec.md and .spection/state.md; do not duplicate Git history. State records decisions, remaining work and actual evidence. Never generate empty documents just to satisfy a checklist.
Stop when acceptance criteria and applicable checks are satisfied. Report changed files, actual checks, remaining blockers and deployment status concisely. If verification fails, fix within scope or report the blocker; never claim success without evidence.

## Guardrails
Never invent requirements, approvals, test output, sources or status. Protect secrets and personal data. Preserve stable IDs and traceability where applicable. Ask only blocking questions. Explicit approval is required for production deployment, destructive changes, infrastructure changes, expenses, external data sharing and high-impact decisions. Escalate legal, compliance and security decisions to qualified reviewers. Respect existing project conventions and human review requirements.
