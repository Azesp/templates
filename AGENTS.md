# Agent instructions
Read and follow https://github.com/Azesp/azesp-governance/blob/main/AGENTS.md and applicable standards. Use focused PRs, validated merges, private artifacts and no secrets. Update STATUS.md and HANDOVER.md.

Start with [SKILL.md](SKILL.md) for project-specific purpose and continuation.

Codex: one cohesive milestone per PR, normally one active implementation PR per repository. Stop only that delivery at review-ready PR; continue independent eligible repositories; independent ChatGPT review and routine eligible merge follow central governance. Central governance takes precedence.

On Resume read current central governance AGENTS.md and HANDOVER.md, discover approved repositories dynamically, and verify local knowledge, CI, protection, ownership and actual access. Newly visible repositories are not automatically authorized. Batch independent eligible work across owning repositories; one active implementation PR per repository. Preserve logical commits; regular merge only, no squash, rebase merge or force-push. Codex never merges; independent ChatGPT review and routine eligible merge follow central governance. Record blockers and next action in HANDOVER.md. Do not grant permissions or bypass gates.

For every Resume retrieve live issue comments including governance #90 and linked owner decisions; verify authority and scope. Reconcile after each PR and continue independent eligible work. New Codex branches use codex/<local-issue-id>-<slug>; ChatGPT uses chatgpt/<local-issue-id>-<slug>. Reuse existing branches, never rename or duplicate them. Follow central governance for validation and ownership.

Kiro and OpenCode use `kiro/<local-issue-id>-<slug>` and `opencode/<local-issue-id>-<slug>` respectively. Apply the same live issue/comment discovery, independent continuation, existing branch reuse, writer coordination and validation rules. Agent prefixes do not authorize writes or merges; existing role-specific merge restrictions remain in force.

New human development branches use `feature/<local-issue-id>-<slug>`, `fix/<local-issue-id>-<slug>` or `hotfix/<local-issue-id>-<slug>`. Preserve existing active branches; do not rename them. Dependabot and other established automation prefixes are outside this format check. Legacy nonconforming branches require an explicit reviewed exception before enabling required enforcement.

For every actionable finding follow the [mandatory Azesp review format](https://github.com/Azesp/azesp-governance/blob/main/planning/AGENT-REVIEW-PROTOCOL.md#actionable-findings). Preserve existing review and merge gates. Routine CI does not require branch protection. Honor configured rules and verify trusted revisions for privileged work.

## Local preflight

Before Resume or Continue, follow [central local setup](https://github.com/Azesp/azesp-governance/blob/main/planning/LOCAL-RESUME.md).
Use the reviewed governance checkout at `AZESP_GOVERNANCE`. Run
`scripts/resume.ps1` on Windows or `scripts/resume.sh` on Linux/WSL.
Read the managed files listed in `planning/managed-steering.json` at the
same fetched governance SHA. Check live ownership before writing.
Preserve local changes and steering. Stop affected writes on failed fetch,
stale instructions or unresolved differences. Discovery grants no access.
