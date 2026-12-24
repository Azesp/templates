"""Exercise rejected workflow and native metadata changes without editing generated files."""
from pathlib import Path
import runpy
import sys
import xml.etree.ElementTree as ET

from verify_metadata import EXPECTED, verify_metadata

module = runpy.run_path(str(Path(__file__).with_name("test-reporting-inheritance.py")))
parse, check = module["parse"], module["check"]


def reject(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError("Invalid evidence accepted")


folder = Path(sys.argv[1]) / ".github/workflows"
quality, publisher = [(folder / name).read_text() for name in ("quality.yml", "publish-quality.yml")]
check(parse(quality), parse(publisher))
for text in (quality, publisher):
    for job in parse(text)["jobs"].values():
        ref = job["uses"]
        mutated = text.replace(ref, ref.split("@")[0] + "@main")
        if text == quality:
            reject(check, parse(mutated), parse(publisher))
        else:
            reject(check, parse(quality), parse(mutated))
without = quality.replace("    if: always()", "")
reject(check, parse(without), parse(publisher))
reject(check, parse(without.replace("  build:", "  build:\n    if: always()")), parse(publisher))
reject(check, parse(quality.replace("build, test,", "build,")), parse(publisher))
for altered in (publisher.replace("completed", "requested"), publisher.replace("actions: read", "actions: write"),
                publisher + "  extra:\n    uses: actions/checkout@main\n"):
    reject(check, parse(quality), parse(altered))

fixture = """<TestRun xmlns="urn:trx"><TestDefinitions><UnitTest id="a">
<Execution id="b"/><TestMethod name="LibraryLoads"/><Properties/></UnitTest></TestDefinitions>
<Results><UnitTestResult testId="a" executionId="b" outcome="Passed"/></Results></TestRun>"""
root = ET.fromstring(fixture)
props = root.find(".//{*}Properties")
for key, value in EXPECTED.items():
    prop = ET.SubElement(props, "Property")
    ET.SubElement(prop, "Key").text = key
    ET.SubElement(prop, "Value").text = value
verify_metadata(root)
for prop in list(props):
    props.remove(prop)
    reject(verify_metadata, root)
    root.append(prop)
    reject(verify_metadata, root)
    root.remove(prop)
    props.append(prop)
for key in ("testId", "executionId", "outcome"):
    result = root.find(".//{*}UnitTestResult")
    original = result.get(key)
    result.set(key, "invalid")
    reject(verify_metadata, root)
    result.set(key, original)

# Native TRX can encode description and category directly on the definition.
test = root.find(".//{*}UnitTest")
for prop in list(props):
    if prop.findtext("Key") in ("Description", "Category"):
        props.remove(prop)
description = ET.SubElement(test, "Description")
description.text = EXPECTED["Description"]
category = ET.SubElement(test, "TestCategory")
ET.SubElement(category, "TestCategoryItem", TestCategory="Unit")
verify_metadata(root)
test.remove(description)
root.append(description)
reject(verify_metadata, root)
