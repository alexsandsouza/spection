<div align="center">

<img src="assets/brand/spection-banner.svg" alt="SPECTION - AI-Guided Software Engineering Framework" width="100%" />

# SPECTION
### From validated ideas to verifiable software.

**An open-source, vendor-neutral framework for specification-driven, AI-assisted software engineering.**

[![License: MIT](https://img.shields.io/badge/License-MIT-6ee7f5?style=flat-square)](LICENSE)
![Foundation](https://img.shields.io/badge/Release-v0.2%20foundation-8067ef?style=flat-square)
![Python](https://img.shields.io/badge/CLI-Python%203.10%2B-3975ac?style=flat-square)
![Offline](https://img.shields.io/badge/Kit-offline-18334d?style=flat-square)

**[🌐 Website](https://alexsandsouza.github.io/spection/)** · **[🚀 Get started](kit/README.md)** · **[📘 Documentation](docs/framework-guide.md)** · **[🇧🇷 Português](docs/README.pt-BR.md)**

</div>

---

> **Specify → Architect → Build → Validate → Evolve.**  
> AI accelerates work; people remain accountable for decisions, verification and release.

SPECTION connects **Spec-Driven Development (SDD)**, **Harness Engineering**, reusable **Agent Skills**, traceable artifacts and human-reviewed quality gates. It supports conventional software and AI-enabled applications without locking teams into a specific model, editor or programming language.

### Explore SPECTION

| Explore | Learn | Build | Trust |
|:--|:--|:--|:--|
| [Official portal](https://alexsandsouza.github.io/spection/) | [Framework concepts](docs/framework-guide.md) | [SPECTION Kit](kit/README.md) | [Responsible AI](docs/ethical-use.md) |
| [Roadmap](docs/roadmap.md) | [Developer manual](docs/developer-guide.md) | [Practical examples](examples/README.md) | [DevSecOps profile](kit/workflows/devsecops.md) |
| [Português](docs/README.pt-BR.md) | [Glossary](GLOSSARY.md) | [Agent Skills](.agents/skills/) | [License & attribution](COPYRIGHT.md) |

## Why SPECTION?

Code generation alone does not validate a product idea, clarify ambiguous requirements or prove that software works. SPECTION gives teams a repeatable route from **problem → specification → architecture → implementation → evidence**.

- **Specification first:** define the problem, measurable outcomes and testable acceptance criteria before coding.
- **Human control:** require approval for consequential decisions, destructive actions and production release.
- **Traceability:** link requirements, decisions, tasks, tests and actual evidence.
- **No fabricated verification:** never claim a test passed without running it.
- **Security and privacy by design:** keep secrets and sensitive information out of commits and unapproved model contexts.
- **Vendor neutrality:** use compatible agents, languages, IDEs and deployment environments.
- **Reviewable changes:** record meaningful design trade-offs in ADRs.

## Adaptive execution (SPECTION 3.0 — Automation First)

Automate predictable work with existing scripts and CI; use AI for reasoning and implementation. Load only relevant skills and context, reuse project state and evidence, and stop at accepted delivery criteria. Measure efficiency using available telemetry, not mandatory reports.

**Inspect → Specify → Implement → Verify → Deliver.** Start with the smallest sufficient specification (MSS): objective, scope, impact, acceptance criteria and done conditions. Select Lite, Standard, Advanced or Critical according to risk and complexity. Reuse existing documents; generate additional artifacts only when justified. See [agent rules](AGENTS.md) for levels, context selection and stop rules. The seven-stage model below remains available for academic and full-lifecycle work. This methodology update does not itself change the CLI or dashboard version.

### Risk-proportional delivery

Reuse valid evidence, classify blockers versus deferred improvements, and stop when agreed acceptance criteria pass. Standard is the normal production-feature level; Advanced and Critical are escalation levels for higher-risk changes. GO, PILOT and NO-GO decisions are scoped to actual risk and required approvals. Backup, rollback and privacy safeguards remain mandatory where applicable. See [the operational policy](AGENTS.md#proportional-execution-and-release) and [framework guide](docs/framework-guide.md).

**Incremental release:** do not block an entire delivery solely because an independent feature is unfinished. With explicit approval, release the verified scope and safely isolate deferred features using production-disabled flags or equivalent controls. Shared blockers, real-data integrity, security, rollback and applicable obligations still gate delivery. See [incremental release and feature isolation](docs/framework-guide.md#incremental-release-and-feature-isolation).

## Commercial readiness (3.1 candidate)

Websites, apps and SaaS products follow the [product-web-saas guideline](.agents/skills/product-web-saas/SKILL.md) ([profile](kit/workflows/web-saas.md), generated with `python kit/spection.py init my-app --profile web-saas`): design system first, plain-language UX, correct money and dates, front-end/back-end contracts, session security and verification. Optional [SaaS controls](kit/workflows/saas.md) and [cross-agent handoff](kit/workflows/handoff.md) extend Automation First without extra dependencies. The CLI uses the canonical project agent template. Commercial pilot and cross-agent efficiency measurements remain pending; this is not a security certification.

## The seven-stage workflow

```mermaid
flowchart LR
    A["01 Discover<br/>Product Brief"] --> B["02 Specify<br/>PRD + acceptance"]
    B --> C["03 Architect<br/>HLD + LLD + ADR"]
    C --> D["04 Plan<br/>Feature spec + tasks"]
    D --> E["05 Build<br/>Code + tests"]
    E --> F{"06 Verify<br/>Evidence + review"}
    F -->|Changes required| B
    F -->|Human approval| G["07 Release<br/>Monitor + evolve"]
    G -.->|Feedback| A
```

| Stage | Key question | Artifact / quality gate |
|---|---|---|
| **01 Discover** | What problem matters, and for whom? | Product Brief; problem and scope validated |
| **02 Specify** | What must the system do? | PRD; testable RF/RNF and acceptance criteria |
| **03 Architect** | How will we design it responsibly? | HLD, LLD, ADRs; trade-offs reviewed |
| **04 Plan** | What should be implemented next? | Feature spec, plan and bounded tasks |
| **05 Build** | Does implementation follow the approved spec? | Code, tests and reviewable changes |
| **06 Verify** | What evidence demonstrates correctness? | Real test results, traceability, security review |
| **07 Release** | Is delivery approved and reversible? | Release notes, rollback, monitoring, human approval |

The workflow is **iterative, not a mandatory waterfall**. Small changes can use lightweight documentation; higher-risk changes require deeper review.

## Quick start - offline, without API keys

**Requirements:** Git and Python 3.10 or newer.

```bash
git clone https://github.com/alexsandsouza/spection.git
cd spection
python kit/spection.py init my-app
python kit/spection.py doctor my-app
python kit/spection.py feature my-app account-login
python kit/spection.py check my-app
```

The CLI creates and checks **local files only**. It does **not** call AI APIs, execute your project's functional tests, or deploy software. Its checks are structural and do not replace specialist security reviews.

For GitHub projects, `python kit/spection.py devsecops my-app` generates an optional workflow for Gitleaks and npm audit. [SPECTION DevSecOps](kit/workflows/devsecops.md)

### Guided implementation with AI

1. Complete the [Product Brief](docs/product-brief.md) and [PRD](docs/prd.md).
2. Record [HLD](docs/hld.md), [LLD](docs/lld.md) and [ADRs](docs/adr/0001-template.md).
3. Copy the [feature specification template](specs/_template/feature-spec.md) into a numbered feature folder.
4. Provide [AGENTS.md](AGENTS.md), approved specs and the relevant [Agent Skills](.agents/skills/) to your coding assistant.
5. Request a bounded plan before implementation; review incremental changes.
6. Run real tests, preserve evidence and obtain human approval before release.

**[Kit user guide](kit/docs/user-guide.md)** · **[Workflows](kit/workflows/README.md)** · **[Architecture reference](kit/docs/architecture.md)**

## The SPECTION ecosystem

```mermaid
flowchart TD
    F["SPECTION Framework<br/>Method + quality gates"]
    K["SPECTION Kit<br/>Offline Python CLI + templates"]
    S["Agent Skills + AGENTS.md<br/>Bounded AI guidance"]
    D["Specs + ADRs + traceability<br/>Versioned engineering artifacts"]
    V["Tests + human review<br/>Evidence and release decisions"]
    P["SPECTION Studio<br/>Planned interactive learning experience"]
    F --> K
    F --> S
    F --> D
    K --> D
    S --> D
    D --> V
    P -.->|Future integration| K
```

| Component | What exists today |
|---|---|
| **Framework** | Methodology, lifecycle, templates and quality gates |
| **Kit** | Local Python CLI, scaffolding, structural checks and workflows |
| **Agent Skills** | Reusable guidance for AI coding assistants |
| **Documentation portal** | Public website and guides |
| **Studio** | **Planned**, not yet available as an interactive application |

## Learn by building

| Path | Focus | Start |
|---|---|---|
| **Booking API** | Requirements, transactions and concurrency | [Conventional application](examples/README.md#1-booking-api-conventional-software) |
| **AI document assistant** | RAG, permissions and model evaluation | [AI application](examples/README.md#2-ai-document-assistant) |
| **Existing application** | Incremental SDD adoption without a rewrite | [Brownfield workflow](examples/README.md#3-existing-application) |

Explore the [examples catalog](examples/README.md) and the [worked developer guide](docs/developer-guide.md).

## Documentation hub

| Resource | Purpose |
|---|---|
| [Framework guide](docs/framework-guide.md) | Lifecycle, roles, harness engineering and gates |
| [Developer manual](docs/developer-guide.md) | Practical implementation and productivity |
| [Kit](kit/README.md) | Commands, templates and local checks |
| [Reference AI architecture](kit/docs/architecture.md) | Optional models, agents, RAG and gateways |
| [Responsible development](docs/responsible-development.md) | Market alignment, security, ethics and privacy |
| [Model evaluation](kit/docs/model-evaluation.md) | Quality, latency, cost and safety |
| [Portuguese guide](docs/README.pt-BR.md) | Complete getting-started guide in PT-BR |

## Repository map

```text
spection/
├── .agents/skills/       # Reusable AI agent instructions
├── .github/workflows/    # Repository automation
├── assets/brand/         # Brand identity
├── docs/                 # Product, architecture and governance
├── examples/             # Learning paths
├── kit/                  # Offline CLI, workflows and checks
├── prompts/              # Guided prompts
├── site/                 # Next.js documentation portal
├── specs/_template/      # Feature specs, plans and tasks
├── AGENTS.md             # Agent operating guidance
└── README.md             # Project overview
```

## Roadmap

- **Foundation (v0.2):** documentation, offline CLI, templates, examples and portal.
- **Documentation experience:** bilingual navigation, clearer diagrams and visual onboarding.
- **SPECTION Studio (planned):** interactive seven-stage walkthrough and a beginner portfolio project.
- **Future integrations (proposals):** artifact export, traceability visualization and optional AI/GitHub integrations.

Track proposed work in the [roadmap](docs/roadmap.md). A roadmap item is not a shipped capability.

## Responsible engineering

SPECTION prioritizes human accountability, accessibility, privacy, security, fairness, transparency and intellectual property. Review foreseeable harms, enforce least privilege and measure actual outcomes. **AI output is a draft until verified.**

Read the [ethical use guide](docs/ethical-use.md), [responsible development](docs/responsible-development.md) and [security guidance](kit/docs/security-ethics.md).

### Scope and limitations

SPECTION v0.2 is a **starter framework with documentation, agent guidance and an offline CLI**. The public website is a documentation portal, **not a hosted software-building platform**. Markdown checks do not establish functional correctness, compliance or security certification. Potential productivity gains should be measured, not assumed.

## Contribute

Contributions, examples and constructive feedback are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and submit focused changes with acceptance criteria and reproducible evidence.

## Author, license and attribution

**Alexsand Farias de Souza** - university professor, Full Stack developer and creator of SPECTION.

[Portfolio](https://alexsandsouza.github.io/) · [GitHub](https://github.com/alexsandsouza) · [LinkedIn](https://www.linkedin.com/in/alexsandfarias)

Copyright © 2026 Alexsand Farias de Souza. Licensed under [MIT](LICENSE); retain copyright and permission notices when reusing the project. See [COPYRIGHT.md](COPYRIGHT.md) for attribution, AI-assisted content and third-party guidance.

SPECTION is an independent project informed by established software engineering practices and GitHub Spec Kit. **It is not an official GitHub product or endorsed implementation.**

---

<div align="center">

**Build deliberately. Verify with evidence. Evolve responsibly.**

[Back to top](#spection) · [Português (Brasil)](docs/README.pt-BR.md) · [Official website](https://alexsandsouza.github.io/spection/)

</div>

## SPECTION Academic Lab

Follow the [Academic Lab](https://github.com/alexsandsouza/spection-academic-lab), a demonstrative project with a documented first feature and actual local test evidence. The independent repository is published; the original lab folder is retained as a historical baseline. [Live Project](https://alexsandsouza.github.io/spection/#live-project).

## Engineering Dashboard 2.2

[Open the dashboard](https://alexsandsouza.github.io/spection/dashboard/) to import a Builder ZIP, manage multiple projects with stable IDs, review requirements, move Kanban tasks, inspect centered and zoomable architecture diagrams, record manual evidence, and export named JSON snapshots. [SDD specification](specs/portal/engineering-dashboard.md). Session-only by default; optional browser storage with revocation. Export JSON before leaving. Version 2.2 improves the Mermaid fit/expand experience and replaces stale project warnings with localized dismissible notices.

## Software supply chain (SBOM)

SPECTION 3.0 requires automated SBOM evidence for production releases with external dependencies, proportional to risk. See [SBOM policy](docs/sbom.md) and [CI example](kit/workflows/sbom.md).
