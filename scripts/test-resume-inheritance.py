"""Check actual dotnet new output, including the branch step shipped to consumers."""
import os
from pathlib import Path
import subprocess
import sys
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "dotnet/library"
WORKFLOW = ".github/workflows/agent-branch.yml"


def require(condition, message):
    if not condition:
        raise ValueError(message)


LINK = "https://github.com/Azesp/azesp-governance/blob/main/planning/AGENT-REVIEW-PROTOCOL.md#actionable-findings"


def review_fields(text):
    for field in (LINK, "## Contribution and attribution", "## Reviewer checklist",
                  "Reviewer identity: pending", "## Technical review findings",
                  "Authors map IDs to fix commits", "resolve or reopen each ID",
                  "## Automated engineering quality", "CI evidence pending."):
        require(text.count(field) == 1, "Missing or duplicate review field: " + field)


PREFLIGHT = (
    "https://github.com/Azesp/azesp-governance/blob/main/planning/LOCAL-RESUME.md",
    "AZESP_GOVERNANCE", "scripts/resume.ps1", "scripts/resume.sh",
    "planning/managed-steering.json", "same fetched governance SHA",
    "Preserve local changes and steering", "Stop affected writes",
)


def preflight(instructions, steering):
    for term in PREFLIGHT:
        require(instructions.count(term) == 1, "Missing or duplicate bootstrap reference: " + term)
    require(steering.startswith("---\ninclusion: always\n---\n") and
            "Local preflight in AGENTS.md" in steering, "Missing local Kiro preflight")


def verify(generated):
    template = ".github/pull_request_template.md"
    canonical = (ROOT / template).read_bytes()
    for profile in (ROOT, LIBRARY, generated):
        raw = (profile / template).read_bytes()
        require(raw == canonical, "Review template drift")
        review_fields(raw.decode())
    for term in (LINK, "Reviewer identity: pending", "resolve or reopen each ID"):
        try:
            review_fields(canonical.decode().replace(term, ""))
        except ValueError:
            continue
        raise AssertionError("Accepted missing field: " + term)
    for profile in (ROOT, ROOT / "foundation", LIBRARY, generated):
        instructions = (profile / "AGENTS.md").read_text()
        steering = (profile / ".kiro/steering/governance.md").read_text()
        preflight(instructions, steering)
        for bad, adapter in [(instructions.replace(term, "obsolete"), steering) for term in PREFLIGHT] + [
            (instructions, ""), (instructions, steering.replace("always", "manual"))
        ]:
            try:
                preflight(bad, adapter)
            except ValueError:
                continue
            raise AssertionError(f"{profile}: accepted incomplete bootstrap instructions")
        for phrase in (LINK, "live issue comments", "governance #90", "linked owner decisions",
                       "verify authority and scope", "continue independent eligible work",
                       "Reuse existing branches", "never rename or duplicate"):
            require(phrase in instructions, f"{profile}: missing {phrase}")
        for prefix in ("codex", "chatgpt", "kiro", "opencode", "feature", "fix", "hotfix"):
            require(prefix + "/<local-issue-id>-<slug>" in instructions,
                    f"{profile}: missing {prefix} convention")

    workflow = (generated / WORKFLOW).read_text()
    require(workflow == (LIBRARY / WORKFLOW).read_text(), "Generated branch workflow drift")
    require("HEAD_BRANCH: ${{ github.head_ref }}" in workflow, "Missing event binding")
    # Run the single shipped bash block with data passed via the environment.
    before, marker, script = workflow.partition("        run: |\n")
    require(marker and "shell: bash" in before and "${{" not in script, "Unexpected step structure")

    def check(branch, allowed):
        result = subprocess.run(["bash", "-eo", "pipefail", "-c", dedent(script)],
                                env={"PATH": os.defpath, "HEAD_BRANCH": branch},
                                capture_output=True, timeout=5)
        require(result.returncode == (0 if allowed else 1), f"Unexpected result for {branch}")

    for prefix in ("codex", "chatgpt", "kiro", "opencode", "feature", "fix", "hotfix"):
        check(prefix, False)
        check(prefix + "/31-check-template", True)
        for suffix in ("", "0-zero", "01-leading", "31-Bad", "31-two--parts", "31-x/y", "31-x_"):
            check(prefix + "/" + suffix, False)
    check("dependabot/nuget/Example-1.2", True)
    check("docs/legacy", True)
    check("", False)
    check("codex-tools", True)
    print("Resume instructions and 67 branch cases passed")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
