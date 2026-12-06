from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
from validate_heuristics import validate_heuristics


class HeuristicMetadataTests(unittest.TestCase):
    def check(self, mutation):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "knowledge").mkdir()
            shutil.copy(PLUGIN / "knowledge/heuristics.schema.json", root / "knowledge")
            shutil.copytree(PLUGIN / "knowledge/evidence", root / "knowledge/evidence")
            data = json.loads((PLUGIN / "knowledge/heuristics.json").read_text(encoding="utf-8"))
            mutation(data)
            (root / "knowledge/heuristics.json").write_text(json.dumps(data), encoding="utf-8")
            return validate_heuristics(root)

    def test_unknown_effectiveness_is_valid(self):
        self.assertEqual(self.check(lambda data: None), [])

    def test_rule_without_failure_mode_is_rejected(self):
        self.assertTrue(self.check(lambda data: data["heuristics"][0].pop("failure_mode")))

    def test_observation_cannot_become_effectiveness_confidence(self):
        errors = self.check(lambda data: data["heuristics"][0].update(confidence="high"))
        self.assertTrue(any("comparative evidence" in error for error in errors))

    def test_audit_date_cannot_be_used_as_validation_date(self):
        errors = self.check(lambda data: data["heuristics"][0].update(last_validated="2026-09-05"))
        self.assertTrue(any("last_validated" in error for error in errors))

    def test_broken_and_escaping_evidence_are_rejected(self):
        for path in ("knowledge/absent.md", "../outside.md"):
            with self.subTest(path=path):
                self.assertTrue(self.check(lambda data: data["heuristics"][0]["evidence"][0].update(path=path)))

    def test_comparative_metadata_tracks_date_without_claiming_quality(self):
        def mutation(data):
            item = data["heuristics"][0]
            item["evidence"][0].update(type="comparative-evaluation", validated_at="2026-09-05")
            item.update(confidence="low", last_validated="2026-09-05")
        # A synthetic metadata fixture tests bookkeeping, not the cited audit's benefit.
        self.assertEqual(self.check(mutation), [])

    def test_duplicate_ids_are_rejected(self):
        errors = self.check(lambda data: data["heuristics"].append(data["heuristics"][0]))
        self.assertTrue(any("duplicate" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
