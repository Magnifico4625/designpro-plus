"""Behavioral checks for the preview's conservative evidence lookup."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
SCRIPT = PLUGIN / "scripts" / "search_knowledge.py"


class SearchKnowledgeTests(unittest.TestCase):
    def run_lookup(self, *args):
        with tempfile.TemporaryDirectory() as elsewhere:
            completed = subprocess.run(
                [sys.executable, "-X", "utf8", str(SCRIPT), *args, "--json"],
                cwd=elsewhere,
                capture_output=True,
                text=True,
                check=True,
            )
        return json.loads(completed.stdout)

    def test_retrieves_trust_pattern_with_blockers_and_dated_sources(self):
        result = self.run_lookup("trust-sensitive purchase with verified proof and case studies")
        self.assertFalse(result["abstained"])
        trust = next(item for item in result["candidates"] if item["id"] == "trust-ladder")
        self.assertEqual(trust["applicability"], "unverified")
        self.assertIn("proof is unverified", trust["blocks_when"])
        self.assertTrue(trust["source_examples"][0]["captured_at"])

    def test_source_search_keeps_observation_separate_from_mature_rules(self):
        result = self.run_lookup("identity typography geometric navigation portfolio", "--kind", "source")
        self.assertEqual(result["candidates"][0]["id"], "9870089044-com")
        self.assertEqual(result["candidates"][0]["applicability"], "observation_only")
        self.assertIsNone(result["candidates"][0]["rule"])

    def test_weak_match_abstains_instead_of_generating_defaults(self):
        result = self.run_lookup("quantum mango submarine")
        self.assertTrue(result["abstained"])
        self.assertEqual(result["candidates"], [])


if __name__ == "__main__":
    unittest.main()
