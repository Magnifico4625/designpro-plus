from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))

import validate_plugin_knowledge as knowledge_validator  # noqa: E402
from validate_plugin_knowledge import validate_structure  # noqa: E402


class PluginStructureTests(unittest.TestCase):
    def test_plugin_structure_is_valid(self) -> None:
        self.assertEqual(validate_structure(), [])

    def test_capability_note_hash_drift_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            copy = Path(temp) / "designpro-plus"
            shutil.copytree(
                PLUGIN,
                copy,
                ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"),
            )
            note = (
                copy
                / "knowledge"
                / "capabilities"
                / "generative-visual-production.md"
            )
            note.write_text(
                note.read_text(encoding="utf-8") + "\nUnreviewed drift.\n",
                encoding="utf-8",
            )
            with mock.patch.object(knowledge_validator, "ROOT", copy):
                errors = knowledge_validator.validate_structure()
            self.assertTrue(
                any("capability note hash mismatch" in error for error in errors)
            )

    def test_capability_admission_rejects_unapproved_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            copy = Path(temp) / "designpro-plus"
            shutil.copytree(
                PLUGIN,
                copy,
                ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"),
            )
            path = copy / "knowledge" / "capability-admissions.json"
            admissions = json.loads(path.read_text(encoding="utf-8"))
            admissions["policy"]["admitted_runtime_ids"].append("three-scene")
            path.write_text(
                json.dumps(admissions, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            with mock.patch.object(knowledge_validator, "ROOT", copy):
                errors = knowledge_validator.validate_structure()
            self.assertTrue(
                any(
                    "only approved bounded runtime IDs" in error
                    for error in errors
                )
            )

    def test_cinematic_pack_is_opt_in(self) -> None:
        registry = json.loads(
            (PLUGIN / "execution" / "registry.json").read_text(encoding="utf-8")
        )
        cinematic = next(
            pack
            for pack in registry["packs"]
            if pack["id"] == "cinematic-scroll-experience"
        )
        self.assertEqual(cinematic["status"], "eligible-for-plugin")
        self.assertFalse(cinematic["automatic_selection"])

    def test_production_3d_pack_is_explicit_and_eligible(self) -> None:
        registry = json.loads(
            (PLUGIN / "execution" / "registry.json").read_text(encoding="utf-8")
        )
        pack = next(
            item for item in registry["packs"]
            if item["id"] == "production-3d-experience"
        )
        self.assertEqual(pack["status"], "eligible-for-plugin")
        self.assertFalse(pack["automatic_selection"])
        orchestration = (
            PLUGIN / "skills" / "orchestrate-premium-web-design" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("activates\n`$direct-production-3d`", orchestration)
        self.assertIn("does not waive", orchestration)

    def test_data_visualization_pack_is_explicit_and_bounded(self) -> None:
        registry = json.loads(
            (PLUGIN / "execution" / "registry.json").read_text(encoding="utf-8")
        )
        pack = next(
            item for item in registry["packs"]
            if item["id"] == "data-visualization-experience"
        )
        self.assertEqual(pack["status"], "eligible-for-plugin")
        self.assertFalse(pack["automatic_selection"])
        skill = (
            PLUGIN / "skills" / "direct-data-visualization" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("D3 is a modular", skill)
        self.assertIn("must not become a second DOM", skill)

    def test_direct_build_is_default_and_studio_is_explicit(self) -> None:
        orchestration = (
            PLUGIN
            / "skills"
            / "orchestrate-premium-web-design"
            / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("### Direct Build — default", orchestration)
        self.assertIn("### Studio — explicit only", orchestration)
        self.assertIn(
            "Do not invoke a specialist merely because it exists.",
            orchestration,
        )
        self.assertNotIn(
            "Studio Mode is opt-in for a new site",
            orchestration,
        )

    def test_visual_generation_does_not_require_four_candidates(self) -> None:
        production = (
            PLUGIN / "skills" / "produce-web-visuals" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "one establishing composition",
            production,
        )
        self.assertIn(
            "not treat any candidate or family count as a quality gate",
            production,
        )

    def test_v12_fast_path_and_design_lint_are_wired(self) -> None:
        host_manifest = json.loads(
            (PLUGIN / "plugin.json").read_text(encoding="utf-8")
        )
        codex_manifest = json.loads(
            (PLUGIN / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        claude_manifest = json.loads(
            (PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        self.assertEqual(host_manifest.get("version"), "1.3.2")
        self.assertEqual(codex_manifest.get("version"), "1.3.2")
        self.assertEqual(claude_manifest.get("version"), "1.3.2")
        craft_guide_path = PLUGIN / "references" / "direct-build-craft.md"
        self.assertTrue(craft_guide_path.is_file())
        craft_guide = craft_guide_path.read_text(encoding="utf-8")
        self.assertIn("Hero Archetype", craft_guide)
        self.assertIn("Hero Archetype & Composition Geometry", craft_guide)
        self.assertIn("Surface & Visual Finish", craft_guide)
        self.assertIn("Lint Run Budget", craft_guide)
        self.assertIn("SVG Restraint", craft_guide)
        media_guide_path = PLUGIN / "references" / "media-sourcing.md"
        self.assertTrue(media_guide_path.is_file())
        media_guide = media_guide_path.read_text(encoding="utf-8")
        self.assertIn('decoding="sync"', media_guide)
        self.assertIn("SVG Restraint", media_guide)
        self.assertTrue((PLUGIN / "scripts" / "design_lint.mjs").is_file())
        self.assertTrue((PLUGIN / "scripts" / "fetch_media.mjs").is_file())
        lint_src = (PLUGIN / "scripts" / "design_lint.mjs").read_text(encoding="utf-8")
        self.assertIn("floor-blocked-media-origin", lint_src)
        self.assertIn("reflex-hero-async-decode", lint_src)
        self.assertIn("reflex-large-inline-svg-with-photos", lint_src)
        orchestration = (
            PLUGIN / "skills" / "orchestrate-premium-web-design" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("references/direct-build-craft.md", orchestration)
        self.assertIn("scripts/design_lint.mjs", orchestration)
        self.assertIn("scripts/fetch_media.mjs", orchestration)
        plan_assets = (
            PLUGIN / "skills" / "plan-web-assets" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("scripts/fetch_media.mjs", plan_assets)
        audit = (
            PLUGIN / "skills" / "audit-web-experience" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("scripts/design_lint.mjs", audit)


if __name__ == "__main__":
    unittest.main()
