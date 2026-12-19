# SPECTION Workflow Catalog

Independent, composable workflows. Choose the entry point based on the real task.

| Workflow | Entry condition | Deliverables | Exit condition |
|---|---|---|---|
| [New project](new-project.md) | A problem needs validation | Brief, PRD, HLD, ADR, LLD | Reviewed specs |
| [New feature](new-feature.md) | Approved RF or RNF | Feature spec, plan, tasks, tests | Evidence + human sign-off |
| [Bug fix](bug-fix.md) | Reproducible incident | Reproduction, root cause, minimal fix | Regression test and review |
| [AI integration](ai-integration.md) | Justified need for AI capability | Model and data options, evals, threat model | Safe pilot and go/no-go |
| [Release](release.md) | Reviewed implementation | Evidence, change log, rollback | Explicit release approval |
| [DevSecOps](devsecops.md) | Repository needs repeatable security checks | GitHub Actions workflow and review guidance | Findings triaged before release |
| [SaaS readiness](saas.md) | Commercial application | Applicable acceptance evidence | Scoped gates pass |
| [Product experience](../templates/docs/product-experience.md) | Website, web system, app or SaaS user interface | Applicable rules and evidence in the feature spec | Profile checks pass |
| [Cross-agent handoff](handoff.md) | Multi-session work | Existing state checkpoint | Next agent reconciles state |

Human approval cannot be bypassed by an agent result.
