# Handover
Read AGENTS.md and canonical governance before implementation. Record actual validation evidence.

## Review #31
Check the generated library job and run `python3 scripts/test-resume-inheritance.py generated` after generation. Confirm all seven development prefixes, legacy branches and automation. The foundation receives instructions only. Factory adoption remains separate.

The #35 review adds bare prefixes, trailing slashes, an empty context and a legacy lookalike. Compare the same cases with DevOps #74 before rollout.

## Solution rollout (#37)
Codex interactive, owner-directed via Azesp/azesp-governance#184 and #90 comment 7666668245. Validate the repository and generated library solutions. Check renamed paths and reject a missing Debug mapping. Keep project-specific pack and coverage. Verify exact-head CI, both formats and configuration parity before independent acceptance. IDE verification remains pending. No publication or production pin change.

## Independent review follow-up (SOL-01 and SOL-02)

Inventory every C#, F# and VB project below the solution root, including generated source trees. Only .git, bin and obj directories are ignored. A nested project missing from both files must fail validation. Symlinks are unsupported.

Public same-repository PRs and main pushes only. Fork, unavailable head, private source, incomplete tree, submodule and mismatched archive inputs fail closed. The contents-read token is used only to request the immutable Git tree. The job checks each public archive file against its Git blob ID before running repository code. No privileged target event or fallback to a different revision.

The owner-directed Governance #184/#185 compatibility run reuses the existing pinned DevOps build-test workflow and its existing dependency graph for SLNX. The quality workflow retains canonical SLN restore, build and test. R01D authorizes only isolated dependency-free probes. It does not authorize external package adoption. No separate SDK download or external-feed restore is performed by the inventory job. Keep existing audit, SBOM, provider, licensing and independent review gates. Separate suitability approval remains mandatory for new dependencies or production adoption. IDE compatibility is unverified.

## SOL-05/06/07 review corrections

Codex interactive, issue #37. Reject unsupported SLNX attributes, nested projects, folder nesting and configuration overrides. Retain explicit Debug and Release Any CPU mappings in SLN and SDK defaults in SLNX. Validate tar inventory, Git object IDs, entry types and executable flags before executing any repository code. Reject unexpected or missing paths and compare the materialized tree. Canonical sources live in Azesp/azesp-governance under scripts/library-solutions. Run python3 scripts/check-solution-copies.py /path/to/sibling-checkouts from governance to detect drift.

Governance #196 rollout for #16 and #31 aligns the repository and library PR templates with Azesp/.github#3. Generate Azesp.Validation, then run scripts/test-resume-inheritance.py on the output. Review discovery applies to foundation too. No workflow pins or new authority.

## Bootstrap references (#31)
Reproduce with dotnet new install ./dotnet/library, generate azesp-library in a fresh directory and run scripts/test-resume-inheritance.py against that path. Recheck the central private foundation pin after review. Public empty-profile rules and production pins remain unchanged.

## Reporting #13

Codex interactive. python3 scripts/test-reporting-inheritance.py dotnet/library passed. Check generated clean build in Actions. Verify exact-head CI and downloads before acceptance. Independent review required. Order Governance, DevOps, Sandbox, Templates, then consumer pins.

## Templates #41 review corrections

TPL-41-01 and TPL-41-02 now check all nine reusable calls, failure consolidation, isolated publication and the passing LibraryLoads execution with three required traits. Run both scripts/test-reporting-inheritance.py and scripts/test-reporting-mutations.py with the generated directory. Local source-template fixtures passed. Verify native TRX via Validate library template and inspect consolidated evidence before independent re-review. Raw TRX remains private. No pin migration.
