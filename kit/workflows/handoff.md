# Cross-agent handoff
Use the existing issue or .spection/state.md, not both. Update at a meaningful checkpoint or before switching agents. Keep it short; do not copy conversation history or secrets.

## Checkpoint format
- Active task and spec reference:
- Branch and HEAD commit:
- Uncommitted changes (paths only):
- Decisions and constraints:
- Actual checks (command, result, evidence link):
- Blockers and remaining acceptance criteria:
- Next smallest action:

## Resume
1. Read AGENTS.md and the checkpoint only.
2. Compare branch, HEAD and git status with the checkpoint. Preserve unrelated changes; reconcile discrepancies before editing.
3. Read the referenced spec and only affected files/skills. Reuse valid evidence; do not assume checks passed.
4. Continue the next action, run applicable checks and update the same checkpoint.
5. Stop at acceptance; report blockers and deployment status. Never commit secrets or deploy without approval.

Codex and Claude Code use the same checkpoint. A minimal CLAUDE.md may direct Claude to AGENTS.md; avoid copying rules. No extra service, agent or API is required.
