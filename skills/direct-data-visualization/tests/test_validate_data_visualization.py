from __future__ import annotations
import copy, json, sys, tempfile, unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "scripts"))
import validate_data_visualization as validator

class DataVisualizationValidatorTests(unittest.TestCase):
    def valid(self): return json.loads((PACKAGE / "fixtures/valid-plan.json").read_text(encoding="utf-8"))
    def check(self, data):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "plan.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            return validator.validate_plan(PACKAGE, path)
    def test_package_and_fixture(self):
        self.assertEqual(validator.validate_package(PACKAGE), [])
        self.assertEqual(self.check(self.valid()), [])
    def test_rights_and_semantic_fallback_are_required(self):
        data = self.valid(); data["data"]["license"] = ""; data["accessibility"]["table_or_list"] = False
        errors = self.check(data)
        self.assertTrue(any("provenance" in e for e in errors)); self.assertTrue(any("table/list" in e for e in errors))
    def test_unknown_pattern_and_source_are_rejected(self):
        data = self.valid(); data["intent"]["pattern_id"] = "magic"; data["stack"]["source_ids"] = ["invented"]
        errors = self.check(data)
        self.assertTrue(any("known pattern" in e for e in errors)); self.assertTrue(any("resolved sources" in e for e in errors))
    def test_zoom_escape_and_lifecycle_are_required(self):
        data = copy.deepcopy(self.valid()); data["interaction"]["native_scroll_preserved"] = False; data["lifecycle"]["cleanup"] = ""
        errors = self.check(data)
        self.assertTrue(any("native scroll" in e for e in errors)); self.assertTrue(any("lifecycle" in e for e in errors))

if __name__ == "__main__": unittest.main()
