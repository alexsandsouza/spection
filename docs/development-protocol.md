# SPECTION AI Development Protocol

Approved evolution of Automation First. The 30 reusable protocols are an optional, vendor-neutral execution catalog — not a mandatory waterfall, not a new architecture and not a certification.

## Start here
- [Prompt Studio](https://alexsandsouza.github.io/spection/protocols/): search by phase, copy a contextualized prompt, export Markdown and record manual quality gates.
- [Project Builder](https://alexsandsouza.github.io/spection/builder/): generate a draft project ZIP.
- [Engineering Dashboard](https://alexsandsouza.github.io/spection/dashboard/): manage and review project evidence.
- Offline: `python kit/spection.py protocol --lang pt-BR` lists all 30; `python kit/spection.py protocol 01 --lang pt-BR` prints a prompt. Available languages: `en`, `pt` / `pt-BR`, `es`. Optional `--context-file path/to/context.md` inserts local context; never include secrets.

## Lifecycle and selection
| Phase | Protocol IDs (recommended sequence, not mandatory) | Existing SPECTION artifacts |
|---|---|---|
| Discovery and product | 21, 22, 01 | Product Brief, PRD |
| Design and architecture | 02, 03, 04, 05 | Product experience, HLD, LLD, ADR |
| Governance and planning | 06, 23, 07, 24, 25, 27 | AGENTS, feature spec, plan, tasks, handoff |
| Implementation | 08, 09, 10, 11, 12, 13 | Code, contracts, migration/test evidence |
| Quality and security | 14, 15, 16, 17, 26, 28 | Test, security, traceability and performance evidence |
| Release | 20, 18 (audit before authorization; verify again after deployment) | Release decision, deployment evidence, rollback |
| Operations and evolution | 19, 29, 30 | Monitoring, runbook, roadmap |

The [canonical catalog](../kit/protocols/catalog.json) contains each stable ID, three localized tasks, phase, input, output and planning/implementation mode. The [shared rules](../kit/protocols/rules.json) enforce smallest sufficient specification, approval, privacy and evidence. The original four [orchestrator prompts](../prompts/) remain valid. Use existing filenames; the incoming PRD/DESIGN/ARCHITECTURE/DATABASE/API concept maps to PRD, product experience, HLD and LLD sections. Create separate database/API documents only if justified; avoid divergent duplicates.

## Adoption profiles (not pricing)
- **Lite:** reversible local change or prototype. Select only the task-specific protocol, concise acceptance and targeted checks.
- **Professional:** standard product features and integrations. Use discovery/design where needed, feature/task plan, relevant implementation and real verification.
- **Enterprise:** advanced or critical changes. Include threat analysis, traceability, permission/rollback checks, independent recovery and documented human approval as applicable.

These are adoption examples, not replacements for the existing Lite/Standard/Advanced/Critical risk classification. Escalate the risk of each change independently. Academic projects may opt for all artifacts.

## Quality Gates
| Gate | Minimum evidence when applicable |
|---|---|
| Business ready | validated problem, MVP and exclusions |
| Specification ready | approved, testable requirements; resolved blocking ambiguities |
| Architecture ready | reviewed design, contracts, data and risks |
| Development ready | bounded tasks, prerequisites, tests and acceptance |
| Quality ready | actual regression, security and acceptance evidence |
| Production ready | scope, rollback/recovery, production evidence and explicit human approval |

Prompt Studio keeps context and gate notes in session memory; export before leaving. A recorded pass with text is only a self-reported evidence reference, not independent verification. The studio never executes commands, connects an MCP, calls a model, evaluates an uploaded project or authorizes a release. Verify links/results independently and use the established GO/PILOT/NO-GO policy in [AGENTS.md](../AGENTS.md).

## Multi-agent workflow
Use Codex, Claude Code, Cursor or another approved coding agent with the same specs and stable tasks. Assign ownership, independent branches/worktrees where appropriate, handoff and review (protocol 27). Do not share secrets, grant broad tool permissions, or allow simultaneous edits to shared files. This is coordinated guidance, not an automatic agent runtime. See [handoff](../kit/workflows/handoff.md).

## Extension and review
When changing the protocol catalog, preserve IDs, add localized content and update tests. Validate the catalog and portal, verify the output in real usage, and record improvements without invented metrics.
