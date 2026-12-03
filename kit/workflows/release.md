# Release: Evidence → Approval → Deploy → Observe

1. Confirm reviewed requirements and acceptance results.
2. Record test commands/results, open risks and known limitations.
3. Classify blockers and deferred work per AGENTS.md. If unfinished features are independent, propose a smaller release scope and get explicit approval; keep pending criteria, owner and reactivation trigger in the existing release record.
4. Isolate deferred features with production-disabled, fail-closed flags or equivalent separation (server/API, routes, jobs and permissions as applicable). Verify real services, negative access tests, shared dependencies and preservation of existing data and entitlements. No production simulators or mock records; retain NO-GO if isolation is unsafe or a retained-scope blocker remains.
5. Review access control, secrets, dependency risk and privacy obligations; preserve applicable migration, backup, rollback and recovery checks.
6. Obtain explicit authorization before deployment or destructive changes; release only the approved, verified scope. Observe real metrics and incidents; record actual deployment status and deferred features.
7. Re-enable deferred features only when their pending criteria, verification and required approval pass. Do not create redundant artifacts.

SPECTION Kit does not deploy anything automatically.
