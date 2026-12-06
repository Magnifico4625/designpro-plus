from __future__ import annotations

import json
from pathlib import Path
import sys
import tempfile
import unittest

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
from validate_artifacts import load_json, schema_errors, validate


class PolicyEdgeTests(unittest.TestCase):
    def test_cli_cannot_silently_drop_declared_gates(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            project = load_json(PLUGIN / "tests/fixtures/valid/.designpro/project-contract.json")
            project["workflow"] = {
                "mode": "governed",
                "required_artifacts": [{"artifact": "asset-plan", "risk": "Critical media rights"}],
            }
            (root / "project-contract.json").write_text(json.dumps(project), encoding="utf-8")
            self.assertTrue(any("CLI mode conflicts" in error for error in validate(root, mode="direct")))
            self.assertTrue(any("missing asset-plan" in error for error in validate(root)))

    def test_studio_exploration_accepts_request_sized_sets(self):
        schema = load_json(PLUGIN / "schemas/studio-plan.schema.json")
        for count in (1, 2, 5):
            exploration = {
                "blind_first_pass": True,
                "candidate_count": count,
                "separation_attested": True,
                "candidates": [{
                    "direction_id": f"direction-{i}",
                    "creator_agent_id": f"creator-{i}",
                    "reviewer_agent_id": "reviewer",
                    "divergence_mandate": ["Explore the actual open choice"],
                    "output_root": f"drafts/direction-{i}",
                } for i in range(count)],
            }
            with self.subTest(count=count):
                self.assertEqual(schema_errors(exploration, schema["properties"]["direction_exploration"], root=schema), [])

    def test_conventional_footer_and_modest_closure_are_valid(self):
        schema = load_json(PLUGIN / "schemas/page-architecture-contract.schema.json")
        footer = {
            "model": "standard-columns",
            "relationship_to_closure": "Follows the useful page content",
            "content_logic": ["Contact and legal links"],
            "visual_relationship": "Shared page typography",
            "mobile_transformation": "Ordinary stacked columns",
            "generic_column_footer_forbidden": False,
        }
        closure = {
            "model": "inline-contact",
            "intent": "Provide the final useful action",
            "emotional_landing": "Calm",
            "final_proof": "No separate proof duty",
            "primary_action": "Contact",
            "transition_from_body": "Normal content flow",
            "generic_fallback_forbidden": False,
        }
        for key, value in (("authored_footer", footer), ("authored_closure", closure)):
            self.assertEqual(schema_errors(value, schema["properties"][key], root=schema), [])


if __name__ == "__main__":
    unittest.main()
