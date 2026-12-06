from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
SCRIPTS = PLUGIN / "scripts"
FIXTURE = PLUGIN / "tests" / "fixtures" / "valid"
sys.path.insert(0, str(SCRIPTS))

from structural_fingerprint import compute_structural_fingerprint  # noqa: E402
from validate_artifacts import (  # noqa: E402
    collect_bundle,
    cross_errors,
    load_json,
    schema_errors,
    validate,
)


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, value: dict) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


class WorkflowProfileTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "project"
        shutil.copytree(FIXTURE, self.root)
        self.artifacts = self.root / ".designpro"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_direct_initializer_creates_only_a_compact_brief(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "site"
            target.mkdir()
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "init_project.py"),
                    str(target),
                    "--project-id",
                    "compact-site",
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            workspace = target / ".designpro"
            self.assertTrue((workspace / "direct-brief.md").is_file())
            self.assertFalse((workspace / "project-contract.json").exists())

            validation = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "validate_artifacts.py"),
                    str(target),
                    "--mode",
                    "direct",
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(validation.returncode, 0, validation.stderr)
            self.assertIn("no rendered QA result is claimed", validation.stdout)

    def test_governed_business_gate_accepts_one_selected_direction(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = read(project_path)
        project["workflow"] = {
            "mode": "governed",
            "required_artifacts": [
                {
                    "artifact": "direction-contract",
                    "risk": "The selected direction must reflect the supplied business brief",
                }
            ],
        }
        project["business_logic"]["understanding_status"] = "user-provided"
        project["business_logic"]["confirmation"]["response"] = (
            "Owner brief: case evidence must lead the decision."
        )
        write(project_path, project)

        for name in (
            "asset-plan.json",
            "build-receipt.json",
            "qa-manifest.json",
            "design-critique.json",
            "correction-receipt.json",
            "learning-proposal.json",
            "direction-decision.md",
            "findings",
            "generation",
        ):
            candidate = self.artifacts / name
            if candidate.is_dir():
                shutil.rmtree(candidate)
            elif candidate.exists():
                candidate.unlink()
        (self.artifacts / "directions" / "cinematic-spatial.json").unlink()

        self.assertEqual(validate(self.root), [])

    def test_governed_gate_allows_multiple_candidates(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = read(project_path)
        project["workflow"] = {
            "mode": "governed",
            "required_artifacts": [
                {
                    "artifact": "direction-contract",
                    "risk": "The selected direction must reflect the supplied business brief",
                }
            ],
        }
        write(project_path, project)

        self.assertEqual(validate(self.root), [])

    def test_studio_can_hold_four_candidates_without_preview(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = read(project_path)
        project["workflow"] = {
            "mode": "studio",
            "required_artifacts": [
                {
                    "artifact": "direction-contract",
                    "risk": "The creator requested an explicit comparison set",
                }
            ],
        }
        project["business_logic"]["understanding_status"] = "user-provided"
        project["business_logic"]["confirmation"]["response"] = (
            "Owner brief: case evidence must lead the decision."
        )
        write(project_path, project)
        for name in (
            "asset-plan.json",
            "build-receipt.json",
            "qa-manifest.json",
            "design-critique.json",
            "correction-receipt.json",
            "learning-proposal.json",
            "direction-decision.md",
            "findings",
            "generation",
        ):
            candidate = self.artifacts / name
            if candidate.is_dir():
                shutil.rmtree(candidate)
            elif candidate.exists():
                candidate.unlink()

        source = read(self.artifacts / "directions" / "evidence-editorial.json")
        source["status"] = "draft"
        write(self.artifacts / "directions" / "evidence-editorial.json", source)
        for index in range(2, 5):
            candidate = json.loads(json.dumps(source))
            candidate["direction_id"] = f"candidate-{index}"
            candidate["revision"] = f"d{index}"
            candidate["status"] = "draft"
            write(self.artifacts / "directions" / f"candidate-{index}.json", candidate)

        self.assertEqual(validate(self.root, allow_incomplete=True), [])

    def test_governed_initializer_does_not_force_a_generation_model(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "site"
            target.mkdir()
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "init_project.py"),
                    str(target),
                    "--project-id",
                    "governed-site",
                    "--mode",
                    "governed",
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            contract = read(target / ".designpro" / "project-contract.json")
            delegation = contract["creative_policy"]["generation_delegation"]
            self.assertIsNone(delegation["preferred_model"])
            self.assertEqual(delegation["reasoning_effort"], "unknown")

    def test_governed_declared_asset_risk_requires_asset_plan(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = read(project_path)
        project["workflow"] = {
            "mode": "governed",
            "required_artifacts": [
                {
                    "artifact": "asset-plan",
                    "risk": "Rights and fallback of the critical proof asset",
                }
            ],
        }
        write(project_path, project)
        (self.artifacts / "asset-plan.json").unlink()

        errors = validate(self.root)
        self.assertTrue(any("missing asset-plan.json" in error for error in errors))

    def test_user_provided_status_rejects_boolean_style_confirmation(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = read(project_path)
        project["business_logic"]["understanding_status"] = "user-provided"
        project["business_logic"]["confirmation"]["response"] = "Yes"
        write(project_path, project)

        errors = validate(self.root)
        self.assertTrue(
            any("confirmation/response: string is too short" in error for error in errors)
        )

    def test_direct_keeps_synthetic_proof_truth_guard_when_asset_plan_exists(self) -> None:
        (self.artifacts / "project-contract.json").unlink()
        asset_path = self.artifacts / "asset-plan.json"
        asset = read(asset_path)
        generated = next(
            item for item in asset["assets"] if item["id"] == "generated-evidence-field"
        )
        generated["role"] = "proof"
        generated["integrity"]["sample_state"] = True
        write(asset_path, asset)

        errors = validate(self.root, mode="direct")
        self.assertTrue(
            any("synthetic asset generated-evidence-field cannot use the proof role" in error for error in errors)
        )

    def test_direct_build_and_qa_can_be_checked_without_direction_contracts(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = read(project_path)
        project["workflow"] = {"mode": "direct", "required_artifacts": []}
        write(project_path, project)
        shutil.rmtree(self.artifacts / "directions")
        (self.artifacts / "asset-plan.json").unlink()

        self.assertEqual(validate(self.root), [])

    def test_direct_build_local_implementation_must_match_known_direction(self) -> None:
        (self.artifacts / "project-contract.json").unlink()
        direction_path = self.artifacts / "directions" / "evidence-editorial.json"
        direction = read(direction_path)
        direction["execution"]["project_local_implementations"] = [
            {
                "id": "detail-popover",
                "purpose": "Reveal owned case detail on demand",
                "semantic_contract": "A button controls a labelled details region",
                "fallback": "The details remain visible as inline content",
                "lifecycle": "Listeners are removed when the component unmounts",
                "project_verification": "Keyboard and no-JS routes are checked",
            }
        ]
        write(direction_path, direction)
        build_path = self.artifacts / "build-receipt.json"
        build = read(build_path)
        build["project_local_implementations"] = []
        write(build_path, build)

        errors = validate(self.root, mode="direct")
        self.assertTrue(
            any("project-local implementations differ from" in error for error in errors)
        )

    def test_direct_passed_qa_cannot_hide_a_failed_cell(self) -> None:
        (self.artifacts / "project-contract.json").unlink()
        qa_path = self.artifacts / "qa-manifest.json"
        qa = read(qa_path)
        qa["cells"][0]["status"] = "failed"
        write(qa_path, qa)

        errors = validate(self.root, mode="direct")
        self.assertTrue(
            any("passed QA Manifest contains failed or blocked cells" in error for error in errors)
        )

    def test_present_predecessors_bind_nullable_refs_before_selection(self) -> None:
        project_path = self.artifacts / "project-contract.json"
        project = read(project_path)
        project["workflow"] = {"mode": "direct", "required_artifacts": []}
        write(project_path, project)
        for direction_path in (self.artifacts / "directions").glob("*.json"):
            direction = read(direction_path)
            direction["status"] = "draft"
            write(direction_path, direction)

        build_path = self.artifacts / "build-receipt.json"
        build = read(build_path)
        build["asset_plan_revision"] = None
        write(build_path, build)
        qa_path = self.artifacts / "qa-manifest.json"
        qa = read(qa_path)
        qa["build_receipt"] = None
        write(qa_path, qa)

        errors = validate(self.root)
        self.assertTrue(any("Build Receipt asset_plan_revision mismatch" in error for error in errors))
        self.assertTrue(any("QA Manifest build_receipt mismatch" in error for error in errors))

    def test_critique_and_correction_allow_absent_predecessor_refs(self) -> None:
        critique = read(self.artifacts / "design-critique.json")
        critique.pop("product_specificity")
        for key in (
            "asset_plan_revision",
            "build_id",
            "build_revision",
            "source_revision",
        ):
            critique[key] = None
        critique_schema = load_json(
            SCRIPTS.parent / "schemas" / "design-critique.schema.json"
        )
        self.assertEqual(schema_errors(critique, critique_schema), [])

        correction = read(self.artifacts / "correction-receipt.json")
        for key in (
            "asset_plan_revision",
            "source_build_id",
            "corrected_build_id",
            "corrected_build_revision",
            "verified_qa_run_id",
            "corrected_source_revision",
        ):
            correction[key] = None
        correction_schema = load_json(
            SCRIPTS.parent / "schemas" / "correction-receipt.schema.json"
        )
        self.assertEqual(schema_errors(correction, correction_schema), [])

    def test_local_adapter_is_validated_without_bundled_registry_entry(self) -> None:
        build_path = self.artifacts / "build-receipt.json"
        build = read(build_path)
        build["adapter"] = {
            "kind": "project-local",
            "project_root": ".",
            "start": ["npm", "run", "dev"],
            "stop": ["npm", "run", "stop"],
            "health_url": "http://127.0.0.1:4173/",
        }
        write(build_path, build)
        qa_path = self.artifacts / "qa-manifest.json"
        qa = read(qa_path)
        qa["adapter"] = {
            "kind": "project-local",
            "project_root": ".",
            "health_url": "http://127.0.0.1:4173/",
        }
        write(qa_path, qa)

        self.assertEqual(validate(self.root), [])

        qa["adapter"]["health_url"] = "http://127.0.0.1:3000/"
        write(qa_path, qa)
        errors = validate(self.root)
        self.assertTrue(any("QA Manifest adapter health_url mismatch" in error for error in errors))

    def test_project_local_implementation_is_checked_without_pack_maturity(self) -> None:
        direction_path = self.artifacts / "directions" / "evidence-editorial.json"
        direction = read(direction_path)
        direction["execution"]["required_packs"] = []
        direction["execution"]["project_local_implementations"] = [
            {
                "id": "detail-popover",
                "purpose": "Reveal owned case detail on demand",
                "semantic_contract": "A button controls a labelled details region",
                "fallback": "The details remain visible as inline content",
                "lifecycle": "Listeners are removed when the component unmounts",
                "project_verification": "Keyboard and no-JS routes are checked",
            }
        ]
        write(direction_path, direction)

        build_path = self.artifacts / "build-receipt.json"
        build = read(build_path)
        build["execution_packs"] = []
        build["project_local_implementations"] = [
            {
                "id": "detail-popover",
                "semantic_verification": "Keyboard semantics verified in the rendered route",
                "fallback_verification": "Details remain readable without JavaScript",
                "lifecycle_verification": "Mount and unmount leave no listeners",
                "project_verification": "Project build and accessibility checks passed",
            }
        ]
        write(build_path, build)
        self.assertEqual(validate(self.root), [])

        build.pop("project_local_implementations")
        write(build_path, build)
        errors = validate(self.root)
        self.assertTrue(
            any("project-local implementations differ" in error for error in errors)
        )

    def test_studio_preview_is_the_only_direction_count_four_gate(self) -> None:
        bundle = collect_bundle(self.artifacts, [])
        bundle["studio_preview"] = {"preview_id": "comparison-surface"}
        errors = cross_errors(bundle)
        self.assertTrue(
            any("Studio Preview requires exactly four Direction Contracts" in error for error in errors)
        )

    def test_visual_iteration_one_of_rejects_malformed_source_candidate(self) -> None:
        schema = load_json(SCRIPTS.parent / "schemas" / "visual-iteration.schema.json")
        errors = schema_errors({"source_candidate": {"receipt_id": "only-one-field"}}, schema)
        self.assertTrue(
            any("does not satisfy exactly one oneOf" in error for error in errors)
        )

    def test_approved_atmospheric_iteration_can_mark_category_not_applicable(self) -> None:
        schema = load_json(SCRIPTS.parent / "schemas" / "visual-iteration.schema.json")
        output = {
            "candidate_id": "atmosphere-one",
            "concept_family": "atmosphere",
            "path": "evidence/atmosphere.svg",
            "sha256": "a" * 64,
            "width_px": 640,
            "height_px": 640,
            "format": "svg",
        }
        artifact = {
            "schema_version": "1.0.0",
            "iteration_id": "atmosphere-refine",
            "project_id": "proof-studio",
            "project_revision": "p1",
            "direction_id": "evidence-editorial",
            "direction_revision": "d1",
            "round_type": "refinement",
            "iteration_number": 2,
            "parent_iteration_id": "atmosphere-explore",
            "source_candidate": {
                "receipt_id": "receipt-one",
                "candidate_id": "atmosphere-one",
                "path": "evidence/atmosphere.svg",
                "sha256": "a" * 64,
            },
            "edit_contract": {
                "instruction": "Keep the abstract atmosphere subordinate to content",
                "instruction_sha256": "b" * 64,
                "preserve": ["semantic content"],
                "change": ["background texture"],
                "rejection_triggers": ["claims become less legible"],
            },
            "requested_profile": {"model": "test", "reasoning_effort": "low"},
            "actual_profile": {"model": "test", "reasoning_effort": "low"},
            "profile_exception": None,
            "creator_agent_id": "creator",
            "reviewer_agent_id": "reviewer",
            "self_review": False,
            "outputs": [output],
            "selected_output": output,
            "parent_review": {
                "reviewer_agent_id": "reviewer",
                "verdict": "approved",
                "category_recognition": "not-applicable",
                "role_legibility": "pass",
                "truthfulness": "The image is decorative and makes no product claim",
                "composition": "It stays behind readable semantic content",
                "responsive_viability": "It can be removed on small screens",
                "notes": ["Atmosphere has no category-recognition duty here"],
            },
            "created_at": "2026-09-05T10:00:00+03:00",
            "status": "approved",
        }
        self.assertEqual(schema_errors(artifact, schema), [])

    def test_single_section_architecture_can_omit_closure_and_footer(self) -> None:
        contract = {
            "schema_version": "1.0.0",
            "architecture_id": "compact-architecture",
            "project_id": "proof-studio",
            "project_revision": "p1",
            "direction_id": "evidence-editorial",
            "direction_revision": "d1",
            "revision": "a1",
            "creator_agent_id": "creator",
            "reviewer_agent_id": "reviewer",
            "self_review": False,
            "entry_model": "direct-offer",
            "governing_relationship": "The sole section states the offer and action.",
            "cta_rhythm": ["contact"],
            "sections": [
                {
                    "section_id": "offer",
                    "role": "offer",
                    "purpose": "State the compact offer.",
                    "business_link": "It supports the primary action.",
                    "claim_ids": [],
                    "proof_ids": [],
                    "proof_duty": None,
                    "action_duty": "Contact",
                    "layout_family": "standard-stack",
                    "rhythm": "steady",
                    "transition_in": "Page start",
                    "transition_out": "Page end",
                    "mobile_transformation": "Single column",
                    "desktop_order": 1,
                    "mobile_order": 1,
                }
            ],
            "section_graph": [],
            "reading_orders": {"desktop": ["offer"], "mobile": ["offer"]},
            "responsive_transformations": ["Use a single readable column."],
            "verification": {
                "all_required_content_mapped": True,
                "all_claims_have_proof_or_status": True,
                "desktop_mobile_orders_complete": True,
                "fingerprint_recomputed": True,
                "review_notes": ["One section is sufficient for this compact page."],
            },
        }
        contract["structural_fingerprint"] = compute_structural_fingerprint(contract)
        schema = load_json(
            SCRIPTS.parent / "schemas" / "page-architecture-contract.schema.json"
        )
        self.assertEqual(schema_errors(contract, schema), [])


if __name__ == "__main__":
    unittest.main()
