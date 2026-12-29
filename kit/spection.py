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
    "AGENTS.md": (Path(__file__).resolve().parent / "templates" / "AGENTS.md").read_text(encoding="utf-8"),
    "docs/product-experience.md": (Path(__file__).resolve().parent / "templates" / "docs" / "product-experience.md").read_text(encoding="utf-8"),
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
```mermaid
flowchart LR
  User --> Application
  Application --> Storage
```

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

PT_TEMPLATES = Path(__file__).resolve().parent / "templates" / "pt-BR"
LANGUAGES = ("en", "pt-BR")


def _read_pt(rel: str) -> str:
    return (PT_TEMPLATES / rel).read_text(encoding="utf-8")


DOCUMENTS_PT = {rel: _read_pt(rel) for rel in DOCUMENTS}
FEATURE_DOCS_PT = {name: _read_pt("feature/" + name) for name in FEATURE_DOCS}

MESSAGES = {
    "en": {
        "exists": "Target already exists; SPECTION never overwrites a project.",
        "created": "Created:",
        "next_lite": "Next: define the active spec.",
        "next_full": "Next: fill docs/product-brief.md and request stakeholder approval.",
        "not_found": "Project directory not found:",
        "missing": "MISSING:",
        "ok_files": "OK: required SPECTION files are present.",
        "empty": " is empty",
        "issue": "ISSUE:",
        "ok_check": "OK: basic file checks completed; content, security and tests still require review.",
        "not_ready": "Project is not initialized or required files are missing.",
        "feature_exists": "Feature already exists; nothing overwritten.",
        "created_feature": "Created feature:",
        "next_feature": "Next: map RF/RNF IDs, define acceptance criteria and request review.",
    },
    "pt-BR": {
        "exists": "O destino já existe; o SPECTION nunca sobrescreve um projeto.",
        "created": "Criado:",
        "next_lite": "Próximo passo: defina a especificação ativa.",
        "next_full": "Próximo passo: preencha docs/product-brief.md e peça a aprovação dos interessados.",
        "not_found": "Diretório do projeto não encontrado:",
        "missing": "FALTANDO:",
        "ok_files": "OK: os arquivos obrigatórios do SPECTION estão presentes.",
        "empty": " está vazio",
        "issue": "PROBLEMA:",
        "ok_check": "OK: verificações básicas concluídas; conteúdo, segurança e testes ainda precisam de revisão.",
        "not_ready": "O projeto não foi inicializado ou faltam arquivos obrigatórios.",
        "feature_exists": "A funcionalidade já existe; nada foi sobrescrito.",
        "created_feature": "Funcionalidade criada:",
        "next_feature": "Próximo passo: mapeie os IDs de RF/RNF, defina os critérios de aceitação e peça revisão.",
    },
}


def project_language(project: Path) -> str:
    """Detect the language a project was created with from its AGENTS.md."""
    try:
        agents = (project / "AGENTS.md").read_text(encoding="utf-8")
    except OSError:
        return "en"
    return "pt-BR" if agents == DOCUMENTS_PT["AGENTS.md"] or "Regras adaptativas" in agents else "en"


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


LITE_DOCUMENTS_PT = {
    "AGENTS.md": DOCUMENTS_PT["AGENTS.md"],
    ".spection/spec.md": _read_pt("lite/.spection/spec.md"),
    ".spection/state.md": _read_pt("lite/.spection/state.md"),
}


def required_files(project: Path) -> tuple[str, ...]:
    if (project / ".spection").is_dir() and not (project / "docs").exists():
        return tuple(LITE_DOCUMENTS)
    return REQUIRED


def init(parent: Path, name: str, lite: bool = False, lang: str = "en") -> Path:
    if lang not in LANGUAGES:
        raise ValueError("Use --lang en or --lang pt-BR.")
    msg = MESSAGES[lang]
    target = ensure_target(parent, name)
    if target.exists():
        raise FileExistsError(msg["exists"])
    target.mkdir(parents=True)
    if lang == "pt-BR":
        documents = LITE_DOCUMENTS_PT if lite else DOCUMENTS_PT
    else:
        documents = LITE_DOCUMENTS if lite else DOCUMENTS
    for rel, content in documents.items():
        write_new(target / rel, content.replace("{project}", name))
    print(msg["created"], target)
    print(msg["next_lite"] if lite else msg["next_full"])
    return target

def doctor(project: Path) -> int:
    if not project.is_dir():
        print(MESSAGES["en"]["not_found"], project, file=sys.stderr)
        return 1
    msg = MESSAGES[project_language(project)]
    missing = [rel for rel in required_files(project) if not (project / rel).is_file()]
    if missing:
        for rel in missing:
            print(msg["missing"], rel)
        return 1
    print(msg["ok_files"])
    return 0

def check(project: Path) -> int:
    if doctor(project):
        return 1
    msg = MESSAGES[project_language(project)]
    issues = []
    for rel in required_files(project):
        if not (project / rel).read_text(encoding="utf-8").strip():
            issues.append(rel + msg["empty"])
    for issue in issues:
        print(msg["issue"], issue)
    if issues:
        return 1
    print(msg["ok_check"])
    return 0

def feature(project: Path, slug: str) -> Path:
    validate_name(slug)
    lang = project_language(project)
    msg = MESSAGES[lang]
    if doctor(project):
        raise ValueError(msg["not_ready"])
    target = project.resolve() / "specs" / slug
    if target.exists():
        raise FileExistsError(msg["feature_exists"])
    target.mkdir(parents=True)
    source = FEATURE_DOCS_PT if lang == "pt-BR" else FEATURE_DOCS
    documents = {"feature-spec.md": source["feature-spec.md"]} if required_files(project) == tuple(LITE_DOCUMENTS) else source
    for filename, content in documents.items():
        write_new(target / filename, content.replace("{feature}", slug))
    print(msg["created_feature"], target)
    print(msg["next_feature"])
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


def load_diagnose():
    """Load the sibling module by path, so it also works when this file is imported by path."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("spection_diagnose", Path(__file__).resolve().parent / "diagnose.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def protocol_command(protocol_id: str | None, lang: str, context: str = "") -> int:
    """List or print a reusable protocol without modifying the project."""
    directory = Path(__file__).resolve().parent / "protocols"
    catalog = json.loads((directory / "catalog.json").read_text(encoding="utf-8"))
    rules = json.loads((directory / "rules.json").read_text(encoding="utf-8"))[lang]
    if protocol_id is None:
        for item in catalog:
            print(f'{item["id"]} · {item["code"]} · {item["title"][lang]}')
        return 0
    item = next((p for p in catalog if p["id"] == protocol_id or p["code"] == protocol_id.upper()), None)
    if item is None:
        raise ValueError("Unknown protocol; list available IDs with the protocol command.")
    sections = [
        f'# SPECTION {item["id"]} · {item["title"][lang]}',
        rules["role"], "## " + rules["context"], context.strip() or "[PROJECT / TASK / PROBLEM]",
        "## " + rules["inputs"], item["inputs"] + "; AGENTS.md (if present).",
        "## " + rules["task"], item["task"][lang], "## Rules / Regras / Reglas",
        rules["rules"], rules[item["mode"]], "## " + rules["output"], item["output"], rules["finish"],
    ]
    print("\n\n".join(sections))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="SPECTION Kit: safe offline SDD scaffolding")
    commands = parser.add_subparsers(dest="command", required=True)
    p_init = commands.add_parser("init", help="Create a new project in the current directory")
    p_init.add_argument("name")
    p_init.add_argument("--lite", action="store_true", help="Create only the adaptive minimum")
    p_init.add_argument("--lang", choices=LANGUAGES, default="en", help="Template language: en (default) or pt-BR")
    p_feature = commands.add_parser("feature", help="Create a feature spec in a project")
    p_feature.add_argument("project", type=Path)
    p_feature.add_argument("slug")
    p_devsecops = commands.add_parser("devsecops", help="Generate the optional GitHub security workflow")
    p_devsecops.add_argument("project", type=Path)
    p_devsecops.add_argument("--npm-dir", action="append", help="Audit a directory with a package-lock.json; repeat for multiple directories")
    p_diagnose = commands.add_parser("diagnose", help="Read-only diagnosis of an existing project (report in Portuguese)")
    p_diagnose.add_argument("project", type=Path)
    p_diagnose.add_argument("--output", type=Path, required=True, help="Folder for diagnostico.md and diagnostico.json")
    p_diagnose.add_argument("--terms", type=Path, help="Text file with one private name or term per line to search for")
    p_diagnose.add_argument("--baseline", type=Path, help="Previous diagnostico.json to compare with")
    p_diagnose.add_argument("--no-history", action="store_true", help="Skip the search in the Git history")
    p_diagnose.add_argument("--fail-on", choices=("alta", "media", "baixa"), help="Exit with code 2 from this severity up")
    p_protocol = commands.add_parser("protocol", help="List or print an offline engineering protocol")
    p_protocol.add_argument("id", nargs="?", help="Protocol ID (01–30) or code")
    p_protocol.add_argument("--lang", choices=("en", "pt", "es", "pt-BR"), default="en")
    p_protocol.add_argument("--context-file", type=Path, help="Optional local context file; never include secrets")
    for command in ("doctor", "check"):
        p = commands.add_parser(command, help="Inspect project documentation")
        p.add_argument("project", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "protocol":
            context = args.context_file.read_text(encoding="utf-8") if args.context_file else ""
            return protocol_command(args.id, "pt" if args.lang == "pt-BR" else args.lang, context)
        if args.command == "init":
            init(Path.cwd(), args.name, lite=args.lite, lang=args.lang)
            return 0
        if args.command == "feature":
            feature(args.project, args.slug)
            return 0
        if args.command == "devsecops":
            devsecops(args.project, args.npm_dir)
            return 0
        if args.command == "diagnose":
            return load_diagnose().run(args.project, args.output, args.terms, args.baseline, not args.no_history, args.fail_on)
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

