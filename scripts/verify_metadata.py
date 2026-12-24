"""Check native test evidence locally without publishing TRX."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

EXPECTED = {"Description": "The library reports its generated assembly name.",
            "Category": "Unit", "Scenario": "Positive"}


def verify_metadata(root):
    tests = root.findall("./{*}TestDefinitions/{*}UnitTest")
    results = root.findall("./{*}Results/{*}UnitTestResult")
    if len(tests) != 1 or len(results) != 1:
        raise ValueError("Expected the single generated smoke test")
    test, result = tests[0], results[0]
    method = test.find("{*}TestMethod")
    execution = test.find("{*}Execution")
    if (method is None or method.get("name", "").split(".")[-1] != "LibraryLoads"
            or not test.get("id") or test.get("id") != result.get("testId")
            or execution is None or not execution.get("id")
            or execution.get("id") != result.get("executionId")
            or result.get("outcome") != "Passed"):
        raise ValueError("Missing passing LibraryLoads execution")
    traits = {"Description": [node.text for node in test.findall("{*}Description")]}
    for prop in test.findall(".//{*}Property"):
        key = prop.findtext("{*}Key")
        if key in EXPECTED:
            traits.setdefault(key, []).append(prop.findtext("{*}Value"))
    for item in test.findall(".//{*}TestCategoryItem"):
        traits.setdefault("Category", []).append(item.get("TestCategory"))
    for key, expected in EXPECTED.items():
        if set(traits.get(key, [])) != {expected}:
            raise ValueError("Missing or conflicting " + key)


if __name__ == "__main__":
    paths = list(Path(sys.argv[1]).rglob("*.trx"))
    if len(paths) != 1:
        raise ValueError("Expected one generated TRX")
    verify_metadata(ET.parse(paths[0]).getroot())
