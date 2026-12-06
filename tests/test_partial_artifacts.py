from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
from validate_artifacts import validate


class PartialArtifactTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "project"
        shutil.copytree(PLUGIN / "tests/fixtures/valid", self.root)
        self.artifacts = self.root / ".designpro"

    def tearDown(self):
        self.temp.cleanup()

    def read(self, relative):
        return json.loads((self.artifacts / relative).read_text(encoding="utf-8"))

    def write(self, relative, data):
        (self.artifacts / relative).write_text(json.dumps(data), encoding="utf-8")

    def retain(self, *names):
        for name in (
            "project-contract.json", "directions", "asset-plan.json", "build-receipt.json",
            "qa-manifest.json", "design-critique.json", "correction-receipt.json",
            "learning-proposal.json", "direction-decision.md", "findings", "generation",
        ):
            path = self.artifacts / name
            if name not in names and path.exists():
                if path.is_dir():
                    shutil.rmtree(path)
                else:
                    path.unlink()

    def test_direct_build_receipt_needs_no_formal_predecessors(self):
        self.retain("build-receipt.json")
        build = self.read("build-receipt.json")
        build["asset_plan_revision"] = None
        self.write("build-receipt.json", build)
        self.assertEqual(validate(self.root, mode="direct"), [])
        build["commands"][0]["exit_code"] = 7
        self.write("build-receipt.json", build)
        self.assertTrue(any("failed command" in e for e in validate(self.root, mode="direct")))

    def test_direct_build_pack_admission_is_still_checked(self):
        self.retain("build-receipt.json")
        build = self.read("build-receipt.json")
        build["execution_packs"][0]["id"] = "unregistered-pack"
        self.write("build-receipt.json", build)
        self.assertTrue(any("unknown pack" in e for e in validate(self.root, mode="direct")))

    def test_project_local_adapter_works_without_bundled_identity(self):
        self.retain("build-receipt.json")
        build = self.read("build-receipt.json")
        build["adapter"] = {
            "kind": "project-local", "project_root": ".",
            "start": None, "stop": None, "health_url": None,
        }
        self.write("build-receipt.json", build)
        self.assertEqual(validate(self.root, mode="direct"), [])
        build["adapter"]["project_root"] = "missing-root"
        self.write("build-receipt.json", build)
        self.assertTrue(any("root is not a directory" in e for e in validate(self.root, mode="direct")))

    def test_governed_qa_gate_needs_no_direction_asset_or_build_receipt(self):
        self.retain("project-contract.json", "qa-manifest.json")
        project = self.read("project-contract.json")
        project["workflow"] = {"mode": "governed", "required_artifacts": [
            {"artifact": "qa-manifest", "risk": "Reproducible release checks"},
        ]}
        self.write("project-contract.json", project)
        qa = self.read("qa-manifest.json")
        for key in ("asset_plan_revision", "build_receipt", "build_revision"):
            qa[key] = None
        qa["finding_ids"] = []
        self.write("qa-manifest.json", qa)
        self.assertEqual(validate(self.root), [])
        qa["cells"][0]["status"] = "failed"
        self.write("qa-manifest.json", qa)
        self.assertTrue(any("failed or blocked cells" in e for e in validate(self.root)))

    def test_direct_critique_is_optional_diagnostics_but_real_evidence(self):
        self.retain("design-critique.json")
        critique = self.read("design-critique.json")
        for key in ("asset_plan_revision", "build_id", "build_revision", "source_revision"):
            critique[key] = None
        critique.pop("product_specificity")
        critique["finding_ids"] = []
        self.write("design-critique.json", critique)
        self.assertEqual(validate(self.root, mode="direct"), [])
        critique["evidence"][0]["sha256"] = "0" * 64
        self.write("design-critique.json", critique)
        self.assertTrue(any("evidence hash mismatch" in e for e in validate(self.root, mode="direct")))

    def test_studio_drafts_are_valid_before_selection(self):
        self.retain("project-contract.json", "directions", "asset-plan.json", "generation")
        project = self.read("project-contract.json")
        project["workflow"] = {"mode": "studio", "required_artifacts": [
            {"artifact": "direction-contract", "risk": "Independent concept comparison"},
        ]}
        self.write("project-contract.json", project)
        direction = self.read("directions/evidence-editorial.json")
        direction["status"] = "draft"
        self.write("directions/evidence-editorial.json", direction)
        self.assertEqual(validate(self.root), [])

    def test_direct_generation_receipt_hash_remains_checked(self):
        self.retain("generation")
        self.assertEqual(validate(self.root, mode="direct"), [])
        receipt_path = next((self.artifacts / "generation/receipts").glob("*.json"))
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        receipt["outputs"][0]["sha256"] = "0" * 64
        receipt_path.write_text(json.dumps(receipt), encoding="utf-8")
        self.assertTrue(any("output hash mismatch" in e for e in validate(self.root, mode="direct")))

    def test_standalone_asset_gate_accepts_working_direction_ids(self):
        self.retain("project-contract.json", "asset-plan.json", "generation")
        project = self.read("project-contract.json")
        project["workflow"] = {"mode": "governed", "required_artifacts": [
            {"artifact": "asset-plan", "risk": "Rights of essential media"},
        ]}
        self.write("project-contract.json", project)
        self.assertEqual(validate(self.root), [])

    def test_direct_local_receipt_must_match_a_supplied_direction(self):
        self.retain("directions", "build-receipt.json")
        build = self.read("build-receipt.json")
        build["project_local_implementations"] = [{
            "id": "undeclared-local-effect",
            "semantic_verification": "Keyboard checked",
            "fallback_verification": "Static content checked",
            "lifecycle_verification": "Unmount checked",
            "project_verification": "Build passed",
        }]
        self.write("build-receipt.json", build)
        self.assertTrue(any("project-local implementations differ" in e for e in validate(self.root, mode="direct")))

    def test_direct_fixed_finding_does_not_force_a_correction_receipt(self):
        self.retain("findings")
        self.assertEqual(validate(self.root, mode="direct"), [])

    def test_standalone_correction_can_record_no_formal_predecessors(self):
        self.retain("correction-receipt.json")
        receipt = self.read("correction-receipt.json")
        for key in (
            "asset_plan_revision", "source_build_id", "corrected_build_id",
            "corrected_build_revision", "verified_qa_run_id", "corrected_source_revision",
        ):
            receipt[key] = None
        receipt["fixed_findings"] = []
        self.write("correction-receipt.json", receipt)
        self.assertEqual(validate(self.root, mode="direct"), [])


if __name__ == "__main__":
    unittest.main()
