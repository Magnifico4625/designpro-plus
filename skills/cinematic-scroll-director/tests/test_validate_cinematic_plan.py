import copy
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "validate_cinematic_plan.py"

spec = importlib.util.spec_from_file_location("validate_cinematic_plan", SCRIPT)
validator = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(validator)


class CinematicPlanValidatorTests(unittest.TestCase):
    def load_json(self, relative_path):
        return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))

    def write_package_copy(self):
        temporary = tempfile.TemporaryDirectory()
        package = Path(temporary.name) / "cinematic-scroll-director"
        validator.copy_validation_surface(ROOT, package)
        return temporary, package

    def assert_error_contains(self, errors, fragment):
        self.assertTrue(
            any(fragment in error for error in errors),
            f"Expected error containing {fragment!r}, got {errors!r}",
        )

    def test_repository_package_is_valid(self):
        self.assertEqual([], validator.validate_package(ROOT))

    def test_valid_fixture_is_valid(self):
        scene = ROOT / "fixtures" / "valid-scene-plan.json"
        self.assertEqual([], validator.validate_package(ROOT, scene))

    def test_invalid_fixture_fails_closed(self):
        scene = ROOT / "fixtures" / "invalid-scene-plan.json"
        errors = validator.validate_package(ROOT, scene)
        self.assertGreaterEqual(len(errors), 4)
        self.assert_error_contains(errors, "mobile")
        self.assert_error_contains(errors, "reduced")
        self.assert_error_contains(errors, "motion preset")
        self.assert_error_contains(errors, "performance profile")

    def test_duplicate_motion_preset_id_is_rejected(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "motion-presets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["presets"].append(copy.deepcopy(data["presets"][0]))
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "duplicate motion preset id"
        )

    def test_required_motion_preset_is_enforced(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "motion-presets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["presets"] = [
            item for item in data["presets"] if item["id"] != "camera-push-in"
        ]
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "missing required motion preset"
        )

    def test_motion_preset_required_field_is_enforced(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "motion-presets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        del data["presets"][0]["mobile"]
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "missing field: mobile"
        )

    def test_three_performance_profiles_are_required(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "performance-budgets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["profiles"] = [
            item for item in data["profiles"] if item["id"] != "balanced"
        ]
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "missing performance profile"
        )

    def test_measured_qa_requires_evidence(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "qa-matrix.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["checks"][0]["status"] = "measured"
        data["checks"][0]["evidence"] = []
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package),
            "measured QA requires evidence",
        )

    def test_passed_qa_status_is_never_allowed(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "qa-matrix.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["checks"][0]["status"] = "passed"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "invalid QA status"
        )

    def test_broken_skill_reference_is_rejected(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "SKILL.md"
        path.write_text(
            path.read_text(encoding="utf-8")
            + "\nRead [missing](references/missing.md).\n",
            encoding="utf-8",
        )
        self.assert_error_contains(
            validator.validate_package(package), "broken local reference"
        )

    def test_runtime_scene_requires_cleanup_contract(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        scene_path = package / "fixtures" / "valid-scene-plan.json"
        data = json.loads(scene_path.read_text(encoding="utf-8"))
        data["runtime"]["cleanup"] = []
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package, scene_path),
            "runtime cleanup"
        )

    def test_missing_budget_dimension_is_rejected(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "performance-budgets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        del data["profiles"][0]["budgets"]["gpu_memory"]
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "missing budget dimension"
        )

    def test_internal_budget_requires_provenance_and_maturity(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "performance-budgets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        del data["profiles"][0]["budgets"]["concurrent_layers"]["provenance"]
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "budget provenance"
        )

    def test_missing_required_qa_check_is_rejected(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "qa-matrix.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["checks"] = [
            item for item in data["checks"] if item["id"] != "tech-reverse-scroll"
        ]
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "missing required QA check"
        )

    def test_blocked_or_not_applicable_qa_requires_rationale(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "qa-matrix.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["checks"][0]["status"] = "blocked"
        data["checks"][0]["rationale"] = ""
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "QA rationale required"
        )

    def test_scene_allows_exactly_one_primary_motion(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        scene_path = package / "fixtures" / "valid-scene-plan.json"
        data = json.loads(scene_path.read_text(encoding="utf-8"))
        data["scenes"][0]["motion"]["primary"] = [
            "camera-push-in",
            "depth-parallax",
        ]
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package, scene_path),
            "exactly one primary motion"
        )

    def test_empty_or_reversed_scroll_range_is_rejected(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        scene_path = package / "fixtures" / "valid-scene-plan.json"
        data = json.loads(scene_path.read_text(encoding="utf-8"))
        data["scenes"][0]["scroll_range"] = []
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package, scene_path), "scroll_range"
        )

        data["scenes"][0]["scroll_range"] = [0.8, 0.2]
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package, scene_path),
            "scroll range must increase",
        )

    def test_visual_property_domains_are_enforced(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        scene_path = package / "fixtures" / "valid-scene-plan.json"
        data = json.loads(scene_path.read_text(encoding="utf-8"))
        layer = data["scenes"][0]["layers"][0]
        layer["opacity"] = {"from": 2, "to": -1}
        layer["scale"] = {"from": 0, "to": -3}
        layer["blur_px"] = {"from": -2, "to": 4}
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        errors = validator.validate_package(package, scene_path)
        self.assert_error_contains(errors, "opacity")
        self.assert_error_contains(errors, "scale")
        self.assert_error_contains(errors, "blur_px")

    def test_broken_continuity_and_qa_refs_are_rejected(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        scene_path = package / "fixtures" / "valid-scene-plan.json"
        data = json.loads(scene_path.read_text(encoding="utf-8"))
        data["visual_continuity_ref"] = "fixtures/missing-continuity.md"
        data["qa_ref"] = "fixtures/missing-qa.json"
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        errors = validator.validate_package(package, scene_path)
        self.assert_error_contains(errors, "visual continuity artifact missing")
        self.assert_error_contains(errors, "QA artifact missing")

    def test_duplicate_layer_and_text_ids_are_rejected(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        scene_path = package / "fixtures" / "valid-scene-plan.json"
        data = json.loads(scene_path.read_text(encoding="utf-8"))
        data["scenes"][0]["layers"].append(
            copy.deepcopy(data["scenes"][0]["layers"][0])
        )
        data["scenes"][0]["text_blocks"].append(
            copy.deepcopy(data["scenes"][0]["text_blocks"][0])
        )
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        errors = validator.validate_package(package, scene_path)
        self.assert_error_contains(errors, "duplicate layer id")
        self.assert_error_contains(errors, "duplicate text block id")

    def test_primary_motion_cannot_repeat_as_secondary(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        scene_path = package / "fixtures" / "valid-scene-plan.json"
        data = json.loads(scene_path.read_text(encoding="utf-8"))
        data["scenes"][0]["motion"]["secondary"].append(
            data["scenes"][0]["motion"]["primary"]
        )
        scene_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package, scene_path),
            "primary motion repeated as secondary",
        )

    def test_qa_id_must_match_category(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        qa_path = package / "catalogs" / "qa-matrix.json"
        data = json.loads(qa_path.read_text(encoding="utf-8"))
        data["checks"][0]["category"] = "technical"
        qa_path.write_text(json.dumps(data), encoding="utf-8")
        self.assert_error_contains(
            validator.validate_package(package), "QA id/category mismatch"
        )

    def test_motion_range_policy_and_order_are_enforced(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "motion-presets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data.pop("range_policy", None)
        data["presets"][0]["duration"] = {
            "min": 2,
            "max": 1,
            "unit": "seconds",
        }
        path.write_text(json.dumps(data), encoding="utf-8")
        errors = validator.validate_package(package)
        self.assert_error_contains(errors, "motion range policy")
        self.assert_error_contains(errors, "motion range min exceeds max")

    def test_budget_value_and_external_provenance_are_enforced(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "performance-budgets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["profiles"][0]["budgets"]["lcp"]["value"] = "fast"
        data["profiles"][0]["budgets"]["lcp"]["provenance"] = "someone said so"
        path.write_text(json.dumps(data), encoding="utf-8")
        errors = validator.validate_package(package)
        self.assert_error_contains(errors, "budget value must be numeric")
        self.assert_error_contains(errors, "external budget provenance must be URL")

    def test_budget_values_are_nonnegative_and_units_match_dimension(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "performance-budgets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["profiles"][0]["budgets"]["lcp"]["value"] = -1
        data["profiles"][0]["budgets"]["lcp"]["unit"] = "resources"
        path.write_text(json.dumps(data), encoding="utf-8")
        errors = validator.validate_package(package)
        self.assert_error_contains(errors, "budget value must be nonnegative")
        self.assert_error_contains(errors, "budget unit mismatch")

    def test_motion_units_match_duration_and_scroll_distance(self):
        temporary, package = self.write_package_copy()
        self.addCleanup(temporary.cleanup)
        path = package / "catalogs" / "motion-presets.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["presets"][0]["duration"]["unit"] = "viewport-heights"
        data["presets"][0]["scroll_distance"]["unit"] = "seconds"
        path.write_text(json.dumps(data), encoding="utf-8")
        errors = validator.validate_package(package)
        self.assert_error_contains(errors, "duration unit")
        self.assert_error_contains(errors, "scroll_distance unit")


if __name__ == "__main__":
    unittest.main()
