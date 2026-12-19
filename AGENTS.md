# SPECTION — Automation First

Automate predictable work; use AI for reasoning and implementation; reserve consequential decisions for humans. Use the smallest sufficient specification (MSS).

## Execution
Inspect → Specify → Implement → Verify → Deliver.
- Inspect only relevant files, constraints and existing evidence. Load skills on demand; expand context only when justified.
- For websites, web systems, apps and SaaS user interfaces, apply the [product experience profile](kit/templates/docs/product-experience.md) via the `product-experience` skill.
- Define objective, scope, impact, acceptance and stop conditions in one existing issue/spec when sufficient.
- Prefer existing scripts, templates, CLI and CI for repeatable tasks: tests, lint, builds, SBOM, scans and status updates. Do not add dependencies or agents without a demonstrated need.
- Implement the smallest safe change. Avoid unrelated refactoring, duplicate documents and speculative features.
- Run affected checks; expand regression coverage when shared dependencies or risk justify it. Reuse evidence only when scope, version, environment and risk still match.
- Stop when acceptance and applicable gates pass. Diagnose failures before retrying; report actual evidence, blockers and deployment status briefly.

## Risk levels
- Lite: reversible local fixes; inline mini-spec, targeted checks, no mandatory new files.
- Standard: bounded production features; concise spec, acceptance and relevant regression, authorization/privacy, integration and rollback checks as applicable.
- Advanced: architecture, authentication, migrations or cross-system changes; impact, risks, integration tests and rollback; PRD/HLD/LLD/ADR only as needed.
- Critical: material safety, privacy, financial, regulatory or irreversible risks; explicit approval, threat analysis, traceability, rigorous tests and recovery plan.
Choose per change; escalate on uncertainty. Academic work may request full artifacts.

## State and efficiency
Reuse existing issue/spec and Git history. For multi-session work optionally keep .spection/spec.md and .spection/state.md with decisions, remaining work and evidence links. No mandatory extra files. Use available telemetry for tokens, duration, cost, automation and rework; never invent metrics or require manual reports. Ask only blocking questions.

## Release and safeguards
- Classify outstanding items BLOCKER (material risk, failed acceptance, obligation or required approval), DEFERRED (owner/trigger), or NOT APPLICABLE (reason). Never silently waive requirements or essential safeguards; reclassify approved gates only with responsible human approval.
- GO requires applicable gates and approval; PILOT requires explicitly approved bounded reversible scope and no blockers for that scope; otherwise NO-GO.
- Incremental releases require approval of revised scope. Isolate deferred features fail-closed across server/API, routes, jobs, integrations and permissions as applicable. Preserve entitlements, data and existing capabilities; no mock payments, simulated records or unofficial certificates in production. Verify actual production configuration, negative access and essential end-to-end flows. If isolation is unproven, retain NO-GO. Record reactivation conditions and require verification and approval before enabling.
- Production migrations require independent recoverable backup, risk-appropriate verified recovery, rollback/reconciliation and essential end-to-end checks. Set RTO/RPO by impact and obligations; database restore alone does not prove application recovery or continuous RPO.
- Apply [SBOM policy](docs/sbom.md) during Verify/Deliver using deterministic tools; review actual findings and retain evidence. No AI-generated inventory.
- Protect secrets and personal data; preserve stable IDs and traceability. Never invent requirements, approvals, sources, tests or status. Respect project conventions and review requirements. Explicit approval is required for production deployment, destructive or infrastructure changes, expenses, external data sharing and high-impact decisions. Escalate legal, compliance and security decisions to qualified reviewers.

Detailed reference: [framework guide](docs/framework-guide.md). Load only relevant sections.
