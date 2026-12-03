---
name: quality-gate
description: Examine the feature against acceptance criteria and quality attributes. Run available automated checks and record commands, results, limitations and evidence. Never state that an unrun test passed.
---

# SPECTION Skill: quality-gate

## Goal
Examine the feature against acceptance criteria and quality attributes. Run available automated checks and record commands, results, limitations and evidence. Never state that an unrun test passed.

## Inputs
- Current approved project context and related requirement IDs
- Existing specifications, relevant ADRs and project conventions
- Human feedback and constraints

## Workflow
1. Read `AGENTS.md` and applicable documentation.
2. Identify missing facts, risks and unresolved dependencies.
3. Reuse valid evidence; update the existing spec/issue or `docs/traceability.md` only as needed, preserving stable requirement IDs. Classify BLOCKER, DEFERRED or NOT APPLICABLE under AGENTS.md.
4. Connect deliverables to acceptance criteria and verification methods. For a reduced release scope, verify real production configuration, fail-closed isolation (including server/API and jobs as applicable), negative access tests, shared dependencies and preservation of existing data and entitlements. Do not treat hiding UI or passing simulator tests as proof.
5. State assumptions, pending decisions and next human approval checkpoint.

## Safety & quality
Do not fabricate business requirements, approvals, test output, source citations or deployment status. Never disclose secrets. Separate verified evidence from proposals.

## Deliverable
Concise evidence and scoped decision in an existing record; create a separate document only when justified.
