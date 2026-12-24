"""Check generated repository wiring without copying a report generator."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

CATEGORIES = "build test code-quality coverage dependency-security sbom knowledge"


def parse(text):
    """Accept only the template subset: two-space mappings, plain scalars and lists."""
    root = {}
    stack = [root]
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.fullmatch(r"( *)([a-zA-Z_-]+):(?: ([^ ].*))?", line)
        if not match:
            raise ValueError("Unsupported workflow syntax")
        spaces, key, value = match.groups()
        depth, remainder = divmod(len(spaces), 2)
        if remainder or depth >= len(stack):
            raise ValueError("Invalid nesting")
        stack = stack[:depth + 1]
        parent = stack[-1]
        if key in parent or key == "continue-on-error":
            raise ValueError("Duplicate or suppressed workflow key " + key)
        if value is None:
            value = {}
            stack.append(value)
        elif value.startswith("[") and value.endswith("]"):
            value = [item.strip() for item in value[1:-1].split(",")]
        parent[key] = value
    return root


BUILD = "4e62e1abbe9a12c8eb9c676b9af3225c3a4e270e"
DOTNET = "f168baa1eb4cbe196dab2c9c6fddeeb79c112d48"
REPORT = "9985a028e175469cb470a7a9d2e557fefdd6c28c"
DEVOPS = "Azesp/devops/.github/workflows/"
PRODUCERS = {
    "build": DEVOPS + "dotnet-build.yml@" + BUILD,
    "test": DEVOPS + "dotnet-build-test.yml@" + DOTNET,
    "quality": DEVOPS + "dotnet-quality.yml@" + DOTNET,
    "coverage": DEVOPS + "dotnet-coverage.yml@" + DOTNET,
    "dependency-security": DEVOPS + "dotnet-security.yml@" + DOTNET,
    "sbom": DEVOPS + "dotnet-sbom.yml@" + DOTNET,
    "knowledge": "Azesp/azesp-governance/.github/workflows/project-knowledge.yml@f65ed045cf723c2a12a3e31f892d94289cef93b8",
}


def check(quality, publisher):
    jobs = quality["jobs"]
    if quality["permissions"] != {"contents": "read"} or set(jobs) != set(PRODUCERS) | {"consolidate"}:
        raise ValueError("Unexpected quality permissions or jobs")
    for name, ref in PRODUCERS.items():
        if jobs[name].get("uses") != ref or set(jobs[name]) - {"uses", "with"}:
            raise ValueError("Unexpected producer " + name)
    if jobs["sbom"]["with"].get("contract-ref") != DOTNET:
        raise ValueError("Unexpected SBOM contract")
    if jobs["consolidate"] != {
        "if": "always()", "needs": list(PRODUCERS),
        "uses": DEVOPS + "consolidated-report.yml@" + REPORT,
        "with": {"expected-categories": CATEGORIES},
    }:
        raise ValueError("Missing failure consolidation")
    if quality["name"] != "Engineering quality" or publisher != {
        "name": "Publish engineering quality",
        "on": {"workflow_run": {"workflows": [quality["name"]], "types": ["completed"]}},
        "permissions": {"contents": "read", "actions": "read", "pull-requests": "write"},
        "jobs": {"publish": {
            "uses": DEVOPS + "publish-quality-comment.yml@" + REPORT,
            "with": {"source-workflow": quality["name"],
                     "source-workflow-path": ".github/workflows/quality.yml",
                     "expected-categories": CATEGORIES},
        }},
    }:
        raise ValueError("Publisher isolation lost")


def verify(root):
    workflows = root / ".github/workflows"
    quality = parse((workflows / "quality.yml").read_text())
    publisher = parse((workflows / "publish-quality.yml").read_text())
    check(quality, publisher)
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["git","init","-q",folder],check=True)
        (Path(folder)/".gitignore").write_bytes((root/".gitignore").read_bytes())
        for path in ["src/bin/x","obj/y","tests/TestResults/x","coverage/x","dist/x","node_modules/x",
                     "test.log","build.binlog","build-report.html","test-details.json","coverage-summary.json",
                     "src/Library.cs","packages.lock.json"]:
            result = subprocess.run(["git","check-ignore","-q",path],cwd=folder)
            expected = int(path in ("src/Library.cs","packages.lock.json"))
            if result.returncode != expected:
                raise ValueError("Incorrect ignore behavior " + path)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
