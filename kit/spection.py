#!/usr/bin/env python3
"""SPECTION Kit CLI: safe, offline, standard-library project scaffolding."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

NAME = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
WORKSPACE = re.compile(r"^(?:\.|[a-zA-Z0-9_-][a-zA-Z0-9_.-]*(?:/[a-zA-Z0-9_-][a-zA-Z0-9_.-]*)*)$")
DEVSECOPS_TEMPLATES = Path(__file__).resolve().parent / "templates" / "devsecops"
REQUIRED = (
    "AGENTS.md",
    "docs/product-brief.md",
    "docs/prd.md",
    "docs/hld.md",
    "docs/lld.md",
    "docs/adr/0001-template.md",
    "docs/security-review.md",
    "specs/_template/feature-spec.md",
    "specs/_template/plan.md",
    "specs/_template/tasks.md",
)
DOCUMENTS = {
    "AGENTS.md": "# SPECTION — Adaptive Agent Rules\n\nUse the smallest sufficient specification (MSS). Human authority, security and real verification are non-negotiable.\n\n## Workflow\nInspect → Specify → Implement → Verify → Deliver.\nInspect relevant code, existing requirements and decisions first; expand context only when needed. Reuse existing artifacts and skills on demand. Define objective, scope, impact, acceptance criteria and done conditions before editing. Implement the smallest safe change; avoid unrelated refactoring and unsolicited features.\n\n## Select the lowest adequate level\n- Lite: reversible local fixes; inline mini-spec, targeted checks; no mandatory new files.\n- Standard: bounded features; concise feature spec, acceptance tests and relevant regression checks.\n- Advanced: architecture, authentication, migrations or cross-system changes; impact, risks, integration tests and rollback; PRD/HLD/LLD/ADR only where needed.\n- Critical: sensitive data, security-critical, payments or irreversible changes; explicit human approval, threat analysis, traceability, rigorous tests and rollback/recovery plan.\nEscalate on uncertainty or increased risk. Academic exercises may explicitly request full artifacts.\n\n## Context and stopping\nKeep only relevant files and constraints in context. For multi-session work, reuse existing issue/spec or optionally maintain .spection/spec.md and .spection/state.md; do not duplicate Git history. State records decisions, remaining work and actual evidence. Never generate empty documents just to satisfy a checklist.\nStop when acceptance criteria and applicable checks are satisfied. Report changed files, actual checks, remaining blockers and deployment status concisely. If verification fails, fix within scope or report the blocker; never claim success without evidence.\n\n## Guardrails\nNever invent requirements, approvals, test output, sources or status. Protect secrets and personal data. Preserve stable IDs and traceability where applicable. Ask only blocking questions. Explicit approval is required for production deployment, destructive changes, infrastructure changes, expenses, external data sharing and high-impact decisions. Escalate legal, compliance and security decisions to qualified reviewers. Respect existing project conventions and human review requirements.\n",
    "docs/product-brief.md": """# Product Brief

**Project:** {project}
**Status:** Draft - human approval required

## Problem and evidence
[Who needs what, and why?]

## Users, goals and success metrics
[Personas, outcomes, measurements]

## Scope and exclusions
[In scope / out of scope]

## Risks, constraints and assumptions
[Data, budget, timing, accessibility and compliance]

## Human approval
[Reviewer, date, decision]
""",
    "docs/prd.md": """# Product Requirements

**Status:** Draft - human approval required

| ID | Requirement | Acceptance criteria | Status |
|---|---|---|---|
| RF-001 | [Observable behavior] | Given ... When ... Then ... | Draft |
| RNF-001 | [Measurable quality attribute] | [Objective test method] | Draft |

## Data and privacy
[Classification, processing purpose, retention and access]

## Outstanding questions
[Clarification required]
""",
    "docs/hld.md": """# High-Level Design

**Status:** Draft

## System context, components and boundaries
[Users, external systems, trust boundaries]

## Architecture diagram
\`\`\`mermaid
flowchart LR
  User --> Application
  Application --> Storage
\`\`\`

## Quality trade-offs and ADR references
[Alternatives and decisions to review]
""",
    "docs/lld.md": """# Low-Level Design

**Status:** Draft

## Interfaces and contracts
[Endpoints, input/output, errors, authentication]

## Data and algorithms
[Entities, constraints, transactions and edge cases]

## Observability, security and tests
[Expected evidence, not invented results]
""",
    "docs/adr/0001-template.md": """# ADR-0001: [Decision title]

**Status:** Proposed

## Context
[Why is a decision needed?]

## Alternatives and trade-offs
[Options and evaluation]

## Proposed decision and consequences
[Reviewable rationale and risks]

## Approval
[Reviewer and date]
""",
    "docs/security-review.md": """# Security, Privacy and Ethics Review

**Status:** Pending review

## Assets, actors and trust boundaries
[Threat model]

## Threats and controls
[Injection, access, secrets, insecure output and model risks if AI is used]

## Privacy and fairness
[Data minimization, notices, accessibility and human recourse]

## Verification evidence and risk acceptance
[Commands, results and human reviewer]
""",
    "specs/_template/feature-spec.md": """# FEAT-001: [Feature]

**Status:** Draft
**Requirements:** RF-001

## User story
As a [role] I want [behavior] so that [outcome].

## Acceptance criteria
- AC-001: Given ... When ... Then ...

## Edge cases and permissions
[Required behavior and failures]

## Human review
[Decision]
""",
    "specs/_template/plan.md": """# Implementation Plan

**Feature:** FEAT-001

## Approach and dependencies
[Smallest safe increment; HLD, LLD and ADR references]

## Test strategy and rollback
[How to verify and revert]

## Review
[Owner and decision]
""",
    "specs/_template/tasks.md": """# Tasks

| ID | Requirement | Task | Acceptance | Test | Status |
|---|---|---|---|---|---|
| TASK-001 | RF-001 | [Task] | AC-001 | TEST-001 | Todo |

## Evidence log
[Actual executed commands and results]
""",
}
FEATURE_DOCS = {
    "feature-spec.md": """# Feature: {feature}

**Status:** Draft
**Related requirements:** RF-001

## User story
As a [role], I want [capability], so that [outcome].

## Acceptance criteria
- AC-001: Given ... When ... Then ...

## Threats, failures and accessibility
[Assess for this feature]

## Human approval
[Reviewer, date]
""",
    "plan.md": """# Plan: {feature}

## Solution and architecture references
[HLD, LLD and ADR references]

## Tasks and dependencies
[Incremental stages]

## Test strategy and rollback
[Tests to execute and safe reversal]
""",
    "tasks.md": """# Tasks: {feature}

| ID | Requirement | Acceptance | Task | Verification | Status |
|---|---|---|---|---|---|
| TASK-001 | RF-001 | AC-001 | [Implement] | TEST-001 | Todo |

## Executed evidence
[No unverified claims]
""",
}

def validate_name(value: str) -> str:
    if not NAME.fullmatch(value):
        raise ValueError("Use lowercase letters, digits and hyphens, starting with a letter.")
    return value

def ensure_target(parent: Path, name: str) -> Path:
    validate_name(name)
    return parent.resolve() / name

def write_new(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        stream.write(content)

LITE_DOCUMENTS = {
    "AGENTS.md": DOCUMENTS["AGENTS.md"],
    ".spection/spec.md": "# Active specification\n\nObjective, scope, impact, acceptance criteria and done conditions.\n",
    ".spection/state.md": "# Project state\n\nRecord only relevant decisions, pending work and actual verification evidence.\n",
}


def required_files(project: Path) -> tuple[str, ...]:
    if (project / ".spection").is_dir() and not (project / "docs").exists():
        return tuple(LITE_DOCUMENTS)
    return REQUIRED


def init(parent: Path, name: str, lite: bool = False) -> Path:
    target = ensure_target(parent, name)
    if target.exists():
        raise FileExistsError("Target already exists; SPECTION never overwrites a project.")
    target.mkdir(parents=True)
    for rel, content in (LITE_DOCUMENTS if lite else DOCUMENTS).items():
        write_new(target / rel, content.replace("{project}", name))
    print("Created:", target)
    print("Next: define the active spec." if lite else "Next: fill docs/product-brief.md and request stakeholder approval.")
    return target

def doctor(project: Path) -> int:
    if not project.is_dir():
        print("Project directory not found:", project, file=sys.stderr)
        return 1
    missing = [rel for rel in required_files(project) if not (project / rel).is_file()]
    if missing:
        for rel in missing:
            print("MISSING:", rel)
        return 1
    print("OK: required SPECTION files are present.")
    return 0

def check(project: Path) -> int:
    if doctor(project):
        return 1
    issues = []
    for rel in required_files(project):
        if not (project / rel).read_text(encoding="utf-8").strip():
            issues.append(rel + " is empty")
    for issue in issues:
        print("ISSUE:", issue)
    if issues:
        return 1
    print("OK: basic file checks completed; content, security and tests still require review.")
    return 0

def feature(project: Path, slug: str) -> Path:
    validate_name(slug)
    if doctor(project):
        raise ValueError("Project is not initialized or required files are missing.")
    target = project.resolve() / "specs" / slug
    if target.exists():
        raise FileExistsError("Feature already exists; nothing overwritten.")
    target.mkdir(parents=True)
    documents = {"feature-spec.md": FEATURE_DOCS["feature-spec.md"]} if required_files(project) == tuple(LITE_DOCUMENTS) else FEATURE_DOCS
    for filename, content in documents.items():
        write_new(target / filename, content.replace("{feature}", slug))
    print("Created feature:", target)
    print("Next: map RF/RNF IDs, define acceptance criteria and request review.")
    return target


def devsecops(project: Path, npm_dirs: list[str] | None = None) -> Path:
    project = project.resolve()
    if not project.is_dir():
        raise ValueError("Project directory not found.")
    output = project / ".github" / "workflows" / "devsecops.yml"
    if not output.parent.resolve().is_relative_to(project):
        raise ValueError("The workflow directory must stay inside the project.")

    dirs = list(dict.fromkeys(npm_dirs or (["."] if (project / "package-lock.json").is_file() else [])))
    for directory in dirs:
        if not WORKSPACE.fullmatch(directory):
            raise ValueError("Use a project-relative npm directory, such as . or apps/web.")
        lockfile = (project / directory / "package-lock.json").resolve()
        if not lockfile.is_relative_to(project) or not lockfile.is_file():
            raise ValueError(f"An npm lockfile inside the project is required for {directory}.")

    workflow = (DEVSECOPS_TEMPLATES / "workflow.yml").read_text(encoding="utf-8")
    if dirs:
        npm_job = (DEVSECOPS_TEMPLATES / "npm-job.yml").read_text(encoding="utf-8")
        workflow += "\n" + npm_job.replace("__SPECTION_NPM_DIRS__", json.dumps(dirs))
    write_new(output, workflow)
    print("Created workflow:", output)
    print("Review and commit the workflow to enable the checks on GitHub.")
    return output


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SPECTION Kit: safe offline SDD scaffolding")
    commands = parser.add_subparsers(dest="command", required=True)
    p_init = commands.add_parser("init", help="Create a new project in the current directory")
    p_init.add_argument("name")
    p_init.add_argument("--lite", action="store_true", help="Create only the adaptive minimum")
    p_feature = commands.add_parser("feature", help="Create a feature spec in a project")
    p_feature.add_argument("project", type=Path)
    p_feature.add_argument("slug")
    p_devsecops = commands.add_parser("devsecops", help="Generate the optional GitHub security workflow")
    p_devsecops.add_argument("project", type=Path)
    p_devsecops.add_argument("--npm-dir", action="append", help="Audit a directory with a package-lock.json; repeat for multiple directories")
    for command in ("doctor", "check"):
        p = commands.add_parser(command, help="Inspect project documentation")
        p.add_argument("project", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            init(Path.cwd(), args.name, lite=args.lite)
            return 0
        if args.command == "feature":
            feature(args.project, args.slug)
            return 0
        if args.command == "devsecops":
            devsecops(args.project, args.npm_dir)
            return 0
        if args.command == "doctor":
            return doctor(args.project)
        if args.command == "check":
            return check(args.project)
    except (ValueError, OSError) as exc:
        print("ERROR:", exc, file=sys.stderr)
        return 1
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
