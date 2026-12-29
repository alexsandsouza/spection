# FEAT — AI Development Protocol / Prompt Studio
Status: approved scope for incremental implementation, 2026-12-29.

- RF-01: one canonical catalog of 30 stable, mapped, trilingual prompts, keeping the prior prompts and existing SPECTION structure.
- RF-02: filter by phase and text, select, preview, copy and export prompt Markdown; allow optional local session context.
- RF-03: list/render the catalog from the offline CLI, without writing project files.
- RF-04: record six manual gates with status and evidence and export the working record; a pass without evidence remains pending.
- RF-05: expose the studio from portal, builder and documentation, link the existing dashboard.
- RNF-01: no extra runtime dependencies, no model calls, no persistent project context, no changes to existing dashboards or generated project formats.
- RNF-02: readable on mobile, accessible controls, existing theme and language conventions.
- AC: catalog IDs 01–30 unique in three languages; filters, prompt assembly, gate evidence logic and CLI verified by deterministic tests; existing kit/dashboard tests pass; static export includes /protocols/; GitHub Pages deployment verified independently.
- Exclusions: automatic provider integration or agent execution, backend accounts, automatic release approval and new persisted data.
- Rollback: revert the isolated protocol implementation commit; no migration or user data changes.
