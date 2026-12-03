---
name: release
description: Prepare release notes, migration and rollback plans, test evidence, monitoring and responsible approvals. Never deploy, change permissions or incur costs without explicit permission.
---

# SPECTION Skill: release

## Goal
Prepare release notes, migration and rollback plans, test evidence, monitoring and responsible approvals. Never deploy, change permissions or incur costs without explicit permission.

## Inputs
- Current approved project context and related requirement IDs
- Existing specifications, relevant ADRs and project conventions
- Human feedback and constraints

## Workflow
1. Read `AGENTS.md` and applicable documentation.
2. Identify missing facts, risks and unresolved dependencies.
3. Reuse existing evidence and record applicable backup, recovery, rollback and approval checks. Classify blockers and deferred work under AGENTS.md; do not require formal disaster drills for every release.
4. If unresolved work is independent, propose a smaller release scope for explicit approval; verify fail-closed feature isolation, real services, existing entitlements and dependency safety under AGENTS.md. Never deploy mock data or bypass retained-scope blockers.
5. Connect deliverables to acceptance criteria and verification methods; record deferred items, owners and reactivation conditions in the existing release record.
6. State assumptions, pending decisions and next human approval checkpoint. Re-enable deferred features only after their criteria, evidence and required approval pass.

## Safety & quality
Do not fabricate business requirements, approvals, test output, source citations or deployment status. Never disclose secrets. Separate verified evidence from proposals.

## Deliverable
Scoped GO/PILOT/NO-GO with evidence and approvals in the existing release record; no redundant artifacts.
