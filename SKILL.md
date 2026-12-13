---
name: azesp-templates
description: Continue templates work from verified repository evidence.
---
# Project skill
## Purpose
Generate consistent .NET project scaffolds and reusable workflow consumers. Deliver reproducible, maintainable engineering capabilities without conversation history.
## End goal
Enable reproducible, maintainable engineering without relying on conversation history.
## Capabilities
Generate consistent project scaffolds and pinned reusable workflow consumers.
## Boundaries
Follow approved scope, central single-writer coordination and authorization. No legacy writes, secrets, unapproved releases or destructive changes.
## Discovery
Read [AGENTS.md](AGENTS.md), [README.md](README.md), [STATUS.md](STATUS.md), [HANDOVER.md](HANDOVER.md) and [central governance](https://github.com/Azesp/azesp-governance/blob/main/SKILL.md). Inspect actual source, issues, PRs and exact-head CI; historical summaries are not proof of current acceptance.
## Continuation
Implement project-local skill generation and missing-skill negative validation under governance #90.
Follow central milestones, authorization, attribution, single-writer coordination and version suitability. No legacy writes, secrets or unapproved releases. Update living knowledge and record evidence before stopping. Missing architecture or decision documents must be reconciled under [#90](https://github.com/Azesp/azesp-governance/issues/90); this skill does not claim complete rollout.

For every actionable finding follow the [mandatory Azesp review format](https://github.com/Azesp/azesp-governance/blob/main/planning/AGENT-REVIEW-PROTOCOL.md#actionable-findings). Preserve existing review and merge gates. Routine CI does not require branch protection. Honor configured rules and verify trusted revisions for privileged work.
