from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "scripts"))

import validate_production_3d as validator  # noqa: E402


class Production3DValidatorTests(unittest.TestCase):
    def load_valid(self) -> dict:
        return json.loads(
            (PACKAGE / "fixtures" / "valid-plan.json").read_text(encoding="utf-8")
        )

    def validate(self, data: dict) -> list[str]:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "plan.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            return validator.validate_plan(PACKAGE, path)

    def test_package_and_valid_fixture_pass(self) -> None:
        self.assertEqual(validator.validate_package(PACKAGE), [])
        self.assertEqual(self.validate(self.load_valid()), [])

    def test_realtime_without_meaning_statement_is_rejected(self) -> None:
        data = self.load_valid()
        data["admission"]["meaning_statement"] = ""
        self.assertTrue(any("meaning statement" in error for error in self.validate(data)))

    def test_webgpu_requires_measured_dual_backend_pilot(self) -> None:
        data = self.load_valid()
        data["stack"]["renderer"] = "three-webgpu-tsl"
        self.assertTrue(any("WebGPU" in error for error in self.validate(data)))

    def test_essential_canvas_content_is_rejected(self) -> None:
        data = self.load_valid()
        data["accessibility"]["canvas_owns_essential_content"] = True
        self.assertTrue(any("essential content" in error for error in self.validate(data)))

    def test_missing_fallback_and_lifecycle_are_rejected(self) -> None:
        data = self.load_valid()
        data["fallbacks"] = []
        data["lifecycle"]["dispose"] = []
        errors = self.validate(data)
        self.assertTrue(any("fallback" in error for error in errors))
        self.assertTrue(any("dispose" in error for error in errors))

    def test_budget_profile_must_exist(self) -> None:
        data = copy.deepcopy(self.load_valid())
        data["performance"]["profile"] = "unlimited"
        self.assertTrue(any("performance profile" in error for error in self.validate(data)))

    def test_geography_requires_provenance_and_attribution(self) -> None:
        data = self.load_valid()
        data["admission"]["lane"] = "data-spatial"
        data["assets"]["geodata"] = {"provenance": "", "license": "", "attribution": ""}
        errors = self.validate(data)
        self.assertTrue(any("geodata" in error for error in errors))

    def test_semantic_route_and_postprocess_accounting_are_required(self) -> None:
        data = self.load_valid()
        data["accessibility"]["indexable_source_html"] = False
        data["performance"]["postprocess"] = []
        errors = self.validate(data)
        self.assertTrue(any("indexable" in error for error in errors))
        self.assertTrue(any("postprocess" in error for error in errors))

    def test_asset_rights_deep_links_and_catalog_ids_are_enforced(self) -> None:
        data = self.load_valid()
        data["assets"] = {"format": "glb"}
        data["accessibility"]["deep_links"] = False
        data["stack"]["pattern_ids"] = ["invented-pattern"]
        data["stack"]["source_ids"] = ["INVENTED-SOURCE"]
        errors = self.validate(data)
        self.assertTrue(any("asset provenance" in error for error in errors))
        self.assertTrue(any("deep links" in error for error in errors))
        self.assertTrue(any("unknown pattern" in error for error in errors))
        self.assertTrue(any("unknown source" in error for error in errors))

    def test_schema_scene_state_qa_and_postprocess_contracts_are_enforced(self) -> None:
        data = self.load_valid()
        data["schema_version"] = "0.0.0"
        data["scene"] = {"x": 1}
        data["application_state"] = {"x": 1}
        data["qa"] = {"x": 1}
        data["performance"]["postprocess"] = {}
        errors = self.validate(data)
        self.assertTrue(any("schema version" in error for error in errors))
        self.assertTrue(any("scene contract" in error for error in errors))
        self.assertTrue(any("application state" in error for error in errors))
        self.assertTrue(any("QA contract" in error for error in errors))
        self.assertTrue(any("postprocess" in error for error in errors))

    def test_complex_react_scene_requires_r3f_and_drei(self) -> None:
        data = self.load_valid()
        data["scene"]["complexity"] = "complex"
        data["stack"]["framework"] = "react"
        data["stack"]["renderer"] = "three-webgl"
        errors = self.validate(data)
        self.assertTrue(any("R3F" in error and "Drei" in error for error in errors))

    def test_effect_stack_requires_selective_admission_and_mobile_route(self) -> None:
        data = self.load_valid()
        data["scene"]["effect_policy"] = {
            "baseline_reviewed_without_effects": False,
            "enable_all_available": True,
            "effects": [
                {"id": "bloom", "role": "", "off_comparison": "", "mobile": ""}
            ],
            "mobile_route": "",
        }
        errors = self.validate(data)
        self.assertTrue(any("all available effects" in error for error in errors))
        self.assertTrue(any("effect admission" in error for error in errors))

    def test_postprocess_passes_must_fit_selected_budget(self) -> None:
        data = self.load_valid()
        data["performance"]["postprocess"]["passes"] = 99
        self.assertTrue(any("postprocess budget" in error for error in self.validate(data)))


if __name__ == "__main__":
    unittest.main()
