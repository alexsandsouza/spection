# SPECTION Framework Guide

## Purpose and audience

SPECTION helps developers, architects, students and teams build software that solves validated user problems. It combines specification-driven development, agent harnesses and evidence-based engineering. It supports both conventional applications and products integrating AI; an LLM is not a mandatory application dependency.

## How the framework works

| Stage | Input | Deliverable | Gate |
|---|---|---|---|
| Discover | Business idea, interviews | Product Brief, success measures | Stakeholder validates problem and scope |
| Specify | Reviewed brief | PRD, RF/RNF IDs, acceptance criteria | Requirements reviewed and testable |
| Architect | Requirements | HLD, ADRs, LLD | Trade-offs and risks reviewed |
| Plan | Approved feature | Feature spec, plan, tasks | Dependencies and verification defined |
| Build | Bounded tasks | Code and tests | Reviewable changes; actual checks |
| Verify | Implementation | Traceability and test evidence | Acceptance, security and human review |
| Release | Reviewed increment | Release notes, rollback, monitoring | Explicit production approval |
| Evolve | Feedback and incidents | Updated specs and prioritized tasks | Change impact reviewed |

This is iterative, not a mandatory waterfall. Revisit specifications when evidence changes. Small changes can use lightweight documents; risky changes require deeper analysis.

## Proportional execution and release
- Choose the lowest adequate level per change, not merely per industry or project. Lite covers low-risk prototypes and reversible fixes; Standard covers ordinary production features (including education) with functional, authorization/privacy, integration and rollback checks as applicable. Advanced remains the escalation for architecture, authentication and migrations; Critical applies to material safety, privacy, financial, regulatory or irreversible risks. A Standard project can have Advanced or Critical changes.
- Classify each outstanding item as BLOCKER (material risk, failed acceptance criterion, binding obligation or required approval), DEFERRED (non-blocking improvement with owner/trigger), or NOT APPLICABLE (reason). Never silently waive approved requirements, legal obligations or essential safeguards. Reclassify an approved gate only with explicit responsible human approval.
- Reuse evidence that still matches the affected scope, version, environment and risk; rerun only when changes, staleness, failure or a binding requirement invalidate it. Link to existing evidence rather than copying it.
- Before implementation, agree on done criteria. Use one existing spec/issue/evidence record when sufficient. Avoid redundant audits, speculative artifacts, unrelated work and repeated failed operations; diagnose once, retry only with new evidence or a justified alternative. Use targeted context and checks to conserve tokens and compute.
- For production data migrations require a recoverable independent backup, verified recovery appropriate to risk, rollback/reconciliation and essential end-to-end checks. Set RTO/RPO from actual impact and binding commitments; formal full-disaster drills or continuous RPO monitoring are not universal gates. A database-only restore is not proof of application recovery or continuous RPO.
- Release decision: GO only when applicable blocking criteria pass and required human approval exists; PILOT only for an explicitly authorized, bounded, reversible scope with essential safeguards and no unresolved blockers for that scope; otherwise NO-GO. State evidence, remaining blockers, deferred items and next action briefly. Do not deploy or incur costs without authorization.

## Harness engineering

The harness is the context and control system around the AI model: AGENTS.md, approved specs, skills, tools, permission boundaries and feedback from tests. Feedforward guidance informs the agent before implementation; feedback checks detect issues afterward. Neither automatically proves correctness. Tool permissions must be enforced outside the model, not just requested in prompts.

## Roles

The product owner validates value and scope; the developer owns implementation and evidence; architects review design trade-offs; security/privacy specialists assess material risk; a responsible human authorizes production. AI assists these roles, never substitutes for accountability.

## Start

Use [SPECTION Kit](../kit/README.md), the [developer workflow](developer-guide.md), and the [reference architecture](../kit/docs/architecture.md). See [responsible development](responsible-development.md) for safeguards.
