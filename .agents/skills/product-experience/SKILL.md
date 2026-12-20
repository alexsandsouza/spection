---
name: product-experience
description: Apply the SPECTION product experience profile when specifying, building or reviewing websites, web systems, apps or SaaS user interfaces, user-facing flows and the contracts behind them.
---

# SPECTION Skill: product-experience

## Goal
Make every user-facing change consistent, accessible, correct with data and safe to integrate, using the product experience profile.

## Inputs
- `docs/product-experience.md` in the project, or `kit/templates/docs/product-experience.md` in SPECTION
- The active feature spec, approved prototype and contracts file
- Existing design tokens and shared components
- The approved visual standard guide (type scale, colors, spacing, composition rules)

## Workflow
1. Read `AGENTS.md`, the active spec and only the profile sections that apply to the change.
2. List the applicable rules in the spec with their acceptance evidence; mark others NOT APPLICABLE with a reason.
3. Reuse tokens, the shared shell and shared components; propose new tokens or components instead of hard-coding. Check font sizes, money display (inline cents; superscript only at 28 px or more), zero and sign colors, page structure and section menus against the visual standard guide.
4. Check the contracts file: use only ready endpoints; ship the rest disabled by configuration with labeled fictitious data.
5. Verify with actual checks (accessibility, breakpoints, both themes, tests) and report evidence, limitations and pending items.

## Safety & quality
Do not fabricate test results, accessibility scores, performance numbers or approvals. Never present fictitious data or unavailable actions as real. Escalate privacy and legal questions to qualified reviewers.

## Deliverable
A change whose applicable profile rules are recorded in the spec and backed by real evidence.
