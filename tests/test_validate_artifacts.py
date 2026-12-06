from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))

from validate_artifacts import schema_errors, validate  # noqa: E402


FIXTURE = PLUGIN / "tests" / "fixtures" / "valid"


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save(path: Path, value: dict) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


class ArtifactValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "project"
        shutil.copytree(FIXTURE, self.root)
        self.artifacts = self.root / ".designpro"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_valid_vertical_slice_passes(self) -> None:
        self.assertEqual(validate(self.root), [])

    def test_full_workflow_requires_design_critique_receipt(self) -> None:
        (self.artifacts / "design-critique.json").unlink()
        errors = validate(self.root)
        self.assertTrue(
            any("missing design-critique.json" in error for error in errors)
        )

    def test_design_critique_rework_blocks_completion(self) -> None:
        path = self.artifacts / "design-critique.json"
        critique = load(path)
        critique["verdict"] = "rework"
        critique["dimensions"]["brand_specificity"]["verdict"] = "rework"
        save(path, critique)
        errors = validate(self.root)
        self.assertTrue(
            any("verdict rework blocks completion" in error for error in errors)
        )

    def test_design_critique_requires_desktop_and_mobile_evidence(self) -> None:
        path = self.artifacts / "design-critique.json"
        critique = load(path)
        critique["evidence"] = [critique["evidence"][0], critique["evidence"][0]]
        save(path, critique)
        errors = validate(self.root)
        self.assertTrue(
            any(
                "requires desktop and mobile rendered evidence" in error
                for error in errors
            )
        )

    def test_selected_direction_requires_business_logic_confirmation(self) -> None:
        path = self.artifacts / "project-contract.json"
        project = load(path)
        project["business_logic"]["understanding_status"] = "agent-stated"
        project["business_logic"]["confirmation"]["response"] = None
        save(path, project)
        errors = validate(self.root)
        self.assertTrue(
            any("requires a user-provided, user-confirmed" in error for error in errors)
        )

    def test_deferred_business_logic_requires_authorized_autonomy(self) -> None:
        path = self.artifacts / "project-contract.json"
        project = load(path)
        project["business_logic"]["understanding_status"] = "deferred"
        project["business_logic"]["confirmation"]["response"] = None
        project["business_logic"]["confirmation"][
            "deferred_reason"
        ] = "Configured run may continue with a reversible assumption"
        save(path, project)
        errors = validate(self.root)
        self.assertTrue(
            any(
                "requires an authorized autonomous run" in error
                for error in errors
            )
        )

    def test_unrelated_autonomy_scope_cannot_defer_business_logic(self) -> None:
        path = self.artifacts / "project-contract.json"
        project = load(path)
        project["autonomy"] = {
            "enabled": True,
            "authorized_by": "Project owner",
            "authorized_at": "2026-07-27T10:00:00+03:00",
            "scope": ["Generate images only"],
            "allow_business_logic_deferral": False,
        }
        project["business_logic"]["understanding_status"] = "deferred"
        project["business_logic"]["confirmation"]["response"] = None
        project["business_logic"]["confirmation"][
            "deferred_reason"
        ] = "Configured run may continue with a reversible assumption"
        save(path, project)
        errors = validate(self.root)
        self.assertTrue(
            any(
                "scope does not authorize business-logic deferral" in error
                for error in errors
            )
        )

    def test_scoped_autonomy_can_defer_business_logic(self) -> None:
        path = self.artifacts / "project-contract.json"
        project = load(path)
        project["autonomy"] = {
            "enabled": True,
            "authorized_by": "Project owner",
            "authorized_at": "2026-07-27T10:00:00+03:00",
            "scope": ["Defer business-logic confirmation for bounded pilot"],
            "allow_business_logic_deferral": True,
        }
        project["business_logic"]["understanding_status"] = "deferred"
        project["business_logic"]["confirmation"]["response"] = None
        project["business_logic"]["confirmation"][
            "deferred_reason"
        ] = "Configured run may continue with a reversible assumption"
        save(path, project)
        self.assertEqual(validate(self.root), [])

    def test_selected_direction_requires_reviewed_visual_evidence_file(self) -> None:
        (
            self.artifacts
            / "evidence"
            / "visuals"
            / "evidence-editorial.html"
        ).unlink()
        errors = validate(self.root)
        self.assertTrue(
            any("visual prototype is missing" in error for error in errors)
        )

    def test_expressive_avoid_requires_zero_intensity(self) -> None:
        path = self.artifacts / "directions" / "evidence-editorial.json"
        direction = load(path)
        direction["creative_reasoning"]["expressive_technology"][
            "decision"
        ] = "avoid"
        direction["creative_reasoning"]["expressive_technology"][
            "intensity"
        ] = "immersive"
        save(path, direction)
        errors = validate(self.root)
        self.assertTrue(
            any("expected constant 'none'" in error for error in errors)
        )

    def test_synthetic_asset_cannot_be_project_proof(self) -> None:
        path = self.artifacts / "asset-plan.json"
        asset_plan = load(path)
        generated = next(
            item
            for item in asset_plan["assets"]
            if item["id"] == "generated-evidence-field"
        )
        generated["role"] = "proof"
        generated["integrity"]["sample_state"] = True
        save(path, asset_plan)
        errors = validate(self.root)
        self.assertTrue(
            any("cannot use the proof role" in error for error in errors)
        )

    def test_synthetic_asset_requires_generation_receipt(self) -> None:
        (
            self.artifacts
            / "generation"
            / "receipts"
            / "generated-evidence-field.json"
        ).unlink()
        errors = validate(self.root)
        self.assertTrue(
            any("references missing Generation Receipt" in error for error in errors)
        )

    def test_generation_receipt_output_hash_is_verified(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "receipts"
            / "generated-evidence-field.json"
        )
        receipt = load(path)
        receipt["outputs"][0]["sha256"] = "0" * 64
        save(path, receipt)
        errors = validate(self.root)
        self.assertTrue(
            any("output hash mismatch" in error for error in errors)
        )

    def test_generation_receipt_prompt_hash_is_verified(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "receipts"
            / "generated-evidence-field.json"
        )
        receipt = load(path)
        receipt["prompt_sha256"] = "0" * 64
        save(path, receipt)
        errors = validate(self.root)
        self.assertTrue(
            any("prompt hash mismatch" in error for error in errors)
        )

    def test_generation_receipt_must_match_delegated_agent_profile(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "receipts"
            / "generated-evidence-field.json"
        )
        receipt = load(path)
        receipt["agent_model"] = "unreviewed-agent"
        save(path, receipt)
        errors = validate(self.root)
        self.assertTrue(
            any("agent_model does not match brief" in error for error in errors)
        )

    def test_prototype_generation_cannot_back_production_ready_asset(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "receipts"
            / "generated-evidence-field.json"
        )
        receipt = load(path)
        receipt["approval_scope"] = "prototype"
        save(path, receipt)
        errors = validate(self.root)
        self.assertTrue(
            any("Generation Receipt is prototype-only" in error for error in errors)
        )

    def test_generation_cannot_predate_authorization(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "receipts"
            / "generated-evidence-field.json"
        )
        receipt = load(path)
        receipt["generated_at"] = "2026-07-27T14:00:00+03:00"
        save(path, receipt)
        errors = validate(self.root)
        self.assertTrue(
            any("predates authorization" in error for error in errors)
        )

    def test_approval_required_generation_needs_user_authorization(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = load(project_path)
        project["creative_policy"]["generative_assets"]["mode"] = "approval-required"
        save(project_path, project)
        brief_path = (
            self.artifacts
            / "generation"
            / "briefs"
            / "generated-evidence-field.json"
        )
        brief = load(brief_path)
        brief["authorization"]["policy_mode"] = "approval-required"
        brief["authorization"]["decision"] = "auto-policy"
        save(brief_path, brief)
        errors = validate(self.root)
        self.assertTrue(
            any(
                "expected constant 'user-approved'" in error
                or "lacks recorded user approval" in error
                for error in errors
            )
        )

    def test_generation_candidate_count_respects_schema_maximum(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "briefs"
            / "generated-evidence-field.json"
        )
        brief = load(path)
        brief["generation"]["candidate_count"] = 9
        save(path, brief)
        errors = validate(self.root)
        self.assertTrue(
            any("value is above maximum 8" in error for error in errors)
        )

    def test_concept_frame_brief_can_use_verified_source_copy(self) -> None:
        brief = load(
            self.artifacts
            / "generation"
            / "briefs"
            / "generated-evidence-field.json"
        )
        brief["schema_version"] = "1.1.0"
        brief["use_case"] = "concept-frame"
        brief["prompt_contract"]["typography_policy"] = (
            "illustrative-source-copy"
        )
        schema = load(PLUGIN / "schemas" / "generation-brief.schema.json")
        self.assertEqual(schema_errors(brief, schema), [])

    def test_production_asset_brief_rejects_generated_interface_copy(self) -> None:
        brief = load(
            self.artifacts
            / "generation"
            / "briefs"
            / "generated-evidence-field.json"
        )
        brief["schema_version"] = "1.1.0"
        brief["use_case"] = "production-asset"
        brief["prompt_contract"]["typography_policy"] = (
            "illustrative-source-copy"
        )
        schema = load(PLUGIN / "schemas" / "generation-brief.schema.json")
        errors = schema_errors(brief, schema)
        self.assertTrue(
            any("expected constant 'no-generated-text-or-logos'" in error for error in errors)
        )

    def test_concept_frame_receipt_cannot_claim_production_scope(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "briefs"
            / "generated-evidence-field.json"
        )
        brief = load(path)
        brief["schema_version"] = "1.1.0"
        brief["use_case"] = "concept-frame"
        save(path, brief)
        errors = validate(self.root)
        self.assertTrue(
            any("concept frame must remain prototype-only" in error for error in errors)
        )

    def test_disabled_delegation_policy_blocks_delegated_generation(self) -> None:
        path = self.artifacts / "project-contract.json"
        project = load(path)
        project["creative_policy"]["generation_delegation"]["allowed"] = False
        save(path, project)
        errors = validate(self.root)
        self.assertTrue(
            any("violates disabled delegation policy" in error for error in errors)
        )

    def test_preferred_generation_agent_change_requires_exception(self) -> None:
        path = (
            self.artifacts
            / "generation"
            / "briefs"
            / "generated-evidence-field.json"
        )
        brief = load(path)
        brief["generation"]["agent_model"] = "alternate-agent"
        save(path, brief)
        receipt_path = (
            self.artifacts
            / "generation"
            / "receipts"
            / "generated-evidence-field.json"
        )
        receipt = load(receipt_path)
        receipt["agent_model"] = "alternate-agent"
        save(receipt_path, receipt)
        errors = validate(self.root)
        self.assertTrue(
            any(
                "without a recorded exception" in error
                for error in errors
            )
        )

    def test_unknown_execution_pack_fails(self) -> None:
        path = self.artifacts / "directions" / "evidence-editorial.json"
        direction = load(path)
        direction["execution"]["required_packs"][0]["id"] = "unknown-pack"
        save(path, direction)
        errors = validate(self.root)
        self.assertTrue(any("unknown packs" in error for error in errors))

    def test_missing_qa_cell_fails(self) -> None:
        path = self.artifacts / "qa-manifest.json"
        qa = load(path)
        qa["cells"].pop()
        save(path, qa)
        errors = validate(self.root)
        self.assertTrue(any("misses 1 required cells" in error for error in errors))

    def test_qa_manifest_cannot_drop_design_lanes(self) -> None:
        path = self.artifacts / "qa-manifest.json"
        qa = load(path)
        qa["required_lanes"] = ["build"]
        for cell in qa["cells"]:
            cell["lanes"] = ["build"]
        save(path, qa)
        errors = validate(self.root)
        self.assertTrue(
            any("misses mandatory lanes" in error for error in errors)
        )

    def test_revision_drift_fails(self) -> None:
        path = self.artifacts / "build-receipt.json"
        build = load(path)
        build["direction_revision"] = "stale"
        save(path, build)
        errors = validate(self.root)
        self.assertTrue(any("direction_revision mismatch" in error for error in errors))

    def test_arbitrary_reference_id_cannot_satisfy_provenance(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = load(project_path)
        project["references"]["allowed_ids"] = ["invented-source"]
        save(project_path, project)
        for path in (self.artifacts / "directions").glob("*.json"):
            direction = load(path)
            direction["contributions"][0]["source_id"] = "invented-source"
            save(path, direction)
        errors = validate(self.root)
        self.assertTrue(
            any("allowed_ids do not resolve" in error for error in errors)
        )

    def test_ready_asset_gate_requires_real_critical_asset(self) -> None:
        path = self.artifacts / "asset-plan.json"
        asset_plan = load(path)
        asset_plan["assets"] = []
        selected = next(
            item
            for item in asset_plan["directions"]
            if item["direction_id"] == "evidence-editorial"
        )
        selected["critical_assets"] = []
        save(path, asset_plan)
        errors = validate(self.root)
        self.assertTrue(
            any(
                "critical_assets" in error
                or "no critical proof assets" in error
                for error in errors
            )
        )

    def test_passed_qa_cell_requires_evidence(self) -> None:
        path = self.artifacts / "qa-manifest.json"
        qa = load(path)
        qa["cells"][0]["evidence"] = []
        save(path, qa)
        errors = validate(self.root)
        self.assertTrue(any("evidence" in error for error in errors))

    def test_missing_qa_evidence_file_fails(self) -> None:
        (self.artifacts / "evidence" / "fixture-qa-report.json").unlink()
        errors = validate(self.root)
        self.assertTrue(any("QA evidence file is missing" in error for error in errors))

    def test_duplicate_viewport_id_fails(self) -> None:
        path = self.artifacts / "qa-manifest.json"
        qa = load(path)
        qa["viewports"][1]["id"] = qa["viewports"][0]["id"]
        save(path, qa)
        errors = validate(self.root)
        self.assertTrue(
            any("duplicate viewport IDs" in error for error in errors)
        )

    def test_adapter_manifest_revision_drift_fails(self) -> None:
        path = self.artifacts / "build-receipt.json"
        build = load(path)
        build["adapter"]["manifest_revision"] = "stale"
        save(path, build)
        errors = validate(self.root)
        self.assertTrue(
            any("adapter manifest revision mismatch" in error for error in errors)
        )

    def test_fixed_finding_requires_a_new_build(self) -> None:
        path = self.artifacts / "correction-receipt.json"
        correction = load(path)
        correction["source_build_id"] = correction["corrected_build_id"]
        save(path, correction)
        errors = validate(self.root)
        self.assertTrue(
            any("without a new corrected build" in error for error in errors)
        )

    def test_correction_source_revision_must_match_corrected_build(self) -> None:
        path = self.artifacts / "correction-receipt.json"
        correction = load(path)
        correction["corrected_source_revision"] = "stale-source"
        save(path, correction)
        errors = validate(self.root)
        self.assertTrue(
            any("corrected_source_revision mismatch" in error for error in errors)
        )

    def test_correction_evidence_must_postdate_implementation(self) -> None:
        path = self.artifacts / "correction-receipt.json"
        correction = load(path)
        correction["implemented_at"] = "2026-07-27T13:00:00+03:00"
        save(path, correction)
        errors = validate(self.root)
        self.assertTrue(
            any("captured before implementation" in error for error in errors)
        )

    def test_passed_qa_requires_zero_exit_code(self) -> None:
        path = self.artifacts / "qa-manifest.json"
        qa = load(path)
        qa["commands"][0]["exit_code"] = 1
        save(path, qa)
        errors = validate(self.root)
        self.assertTrue(
            any("nonzero command exit" in error for error in errors)
        )

    def test_pre_execution_asset_task_blocks_passed_build(self) -> None:
        path = self.artifacts / "asset-plan.json"
        asset_plan = load(path)
        selected = next(
            item
            for item in asset_plan["directions"]
            if item["direction_id"] == "evidence-editorial"
        )
        selected["status"] = "conditional"
        selected["unresolved_tasks"] = [
            {
                "owner": "Asset Director",
                "action": "Replace the unverified proof source",
                "acceptance_test": "The replacement passes rights review",
                "due_before": "execution",
            }
        ]
        save(path, asset_plan)
        errors = validate(self.root)
        self.assertTrue(
            any("unresolved pre-execution asset task" in error for error in errors)
        )

    def test_malformed_artifact_returns_schema_errors_without_crashing(self) -> None:
        path = self.artifacts / "qa-manifest.json"
        qa = load(path)
        qa["routes"] = "not-an-array"
        save(path, qa)
        errors = validate(self.root)
        self.assertTrue(any("expected type" in error for error in errors))

    def test_unverified_correction_fails(self) -> None:
        path = (
            self.artifacts
            / "findings"
            / "finding-mobile-proof-order.json"
        )
        finding = load(path)
        finding["status"] = "open"
        save(path, finding)
        errors = validate(self.root)
        self.assertTrue(
            any("unverified fix finding-mobile-proof-order" in error for error in errors)
        )

    def test_incomplete_intake_can_be_validated(self) -> None:
        for name in (
            "directions",
            "findings",
            "asset-plan.json",
            "build-receipt.json",
            "qa-manifest.json",
            "design-critique.json",
            "correction-receipt.json",
            "learning-proposal.json",
            "direction-decision.md",
        ):
            path = self.artifacts / name
            if path.is_dir():
                shutil.rmtree(path)
            elif path.exists():
                path.unlink()
        self.assertEqual(validate(self.root, allow_incomplete=True), [])


if __name__ == "__main__":
    unittest.main()
