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


def verify(generated):
    for profile in (ROOT, ROOT / "foundation", LIBRARY, generated):
        instructions = (profile / "AGENTS.md").read_text()
        for phrase in ("live issue comments", "governance #90", "linked owner decisions",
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
