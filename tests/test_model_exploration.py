import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "common/skills/model-exploration/scripts"
XML = """<alloy><instance command="run Explore" bitwidth="4">
  <sig label="this/A" ID="1"><atom label="A$0"/></sig>
  <sig label="this/B" ID="2"><atom label="B$0"/></sig>
  <field label="link" ID="3" parentID="1"><tuple><atom label="A$0"/><atom label="B$0"/></tuple></field>
  <field label="empty" ID="4" parentID="1"/>
  <skolem label="$x" ID="5"><tuple><atom label="A$0"/></tuple></skolem>
</instance></alloy>"""
ITF = {"vars": ["s"], "states": [
    {"#meta": {"index": 10}, "s": {"body": "Private", "revision": 1, "flag": True}},
    {"#meta": {"index": 11}, "s": {"body": "Private", "revision": 2, "flag": True}},
    {"#meta": {"index": 12}, "s": {"body": "Private", "revision": 2, "flag": 1}},
    {"#meta": {"index": 13}, "s": {"body": "Published", "revision": 2, "flag": 1}},
]}


class ResultFilters(unittest.TestCase):
    def run_filter(self, tool, data, *args):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "result"
            source.write_text(data, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / f"{tool}-result.py"), str(source), *args],
                text=True, capture_output=True,
            )
            self.assertEqual(source.read_text(encoding="utf-8"), data)
            return result

    def output(self, tool, data, *args):
        result = self.run_filter(tool, data, *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_alloy_selection_and_empty_relation(self):
        instance = self.output("alloy", XML, "--sig", "this/A", "--field", "empty")["instances"][0]
        self.assertEqual(instance["sig"][0]["values"], ["A$0"])
        self.assertEqual(instance["field"][0]["values"], [])
        self.assertNotIn("skolem", instance)
        self.assertEqual(len(instance["sig"]), 1)
        self.assertEqual(len(instance["field"]), 1)

    def test_alloy_unfiltered_and_unknown(self):
        instance = self.output("alloy", XML)["instances"][0]
        self.assertEqual(instance["field"][0]["values"], [["A$0", "B$0"]])
        self.assertEqual(instance["skolem"][0]["values"], [["A$0"]])
        result = self.run_filter("alloy", XML, "--sig", "absent")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("unknown XML labels", result.stderr)

    def test_quint_changes_and_original_positions(self):
        view = self.output("quint", json.dumps(ITF), "--select", "/s/body", "--changes-only")
        self.assertEqual(view["stateCount"], 4)
        self.assertEqual([s["step"] for s in view["states"]], [0, 3])
        self.assertEqual(view["states"][1]["nativeIndex"], 13)
        self.assertEqual(view["states"][1]["values"], {"/s/body": "Published"})

    def test_quint_boolean_and_number_are_distinct(self):
        view = self.output("quint", json.dumps(ITF), "--select", "/s/flag", "--changes-only")
        self.assertEqual([s["step"] for s in view["states"]], [0, 2])

    def test_quint_missing_selection(self):
        result = self.run_filter("quint", json.dumps(ITF), "--select", "/s/missing")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("state 0", result.stderr)

    def test_quint_pointer_escaping_and_unfiltered(self):
        data = json.dumps({"states": [{"a/b~c": {"#set": [1, 2]}}]})
        self.assertEqual(self.output("quint", data)["states"][0]["values"],
                         {"/a~1b~0c": {"#set": [1, 2]}})
        self.assertEqual(self.output("quint", data, "--select", "/a~1b~0c/#set/0")
                         ["states"][0]["values"], {"/a~1b~0c/#set/0": 1})

    def test_invalid_artifacts(self):
        for tool, data in [("alloy", "<alloy/>"), ("quint", '{"states": []}')]:
            with self.subTest(tool=tool):
                result = self.run_filter(tool, data)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
