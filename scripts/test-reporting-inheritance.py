"""Check generated repository wiring without copying a report generator."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

CATEGORIES = "build test code-quality coverage dependency-security sbom knowledge"


def verify(root):
    workflows = root / ".github/workflows"
    quality = (workflows / "quality.yml").read_text()
    publisher = (workflows / "publish-quality.yml").read_text()
    for workflow in (quality, publisher):
        if "expected-categories: "+CATEGORIES not in workflow:
            raise ValueError("Missing reporting categories")
        if "continue-on-error:" in workflow:
            raise ValueError("Unexpected failure suppression")
    if "pull-requests: write" in quality or "workflow_run:" not in publisher or "checkout" in publisher:
        raise ValueError("Publisher isolation lost")
    for name in ("build", "build-test", "coverage", "quality", "security", "sbom"):
        if not re.search(r"uses: Azesp/devops/\.github/workflows/dotnet-"+name+r"\.yml@[0-9a-f]{40}$", quality, re.M):
            raise ValueError("Missing immutable workflow " + name)
    if "if: always()" not in quality or "consolidated-report.yml@" not in quality:
        raise ValueError("Missing failure consolidation")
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
