"""Observable retrieval boundaries for the independently written corpus lookup."""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
import search_reference as search
from validate_reference_corpus import validate_corpus


class ExternalReferenceTests(unittest.TestCase):
    def test_bundle_and_license_integrity(self):
        self.assertEqual(validate_corpus(PLUGIN), [])

    def test_lookup_from_unrelated_project_directory(self):
        with tempfile.TemporaryDirectory() as cwd:
            run = subprocess.run([sys.executable, "-X", "utf8", str(PLUGIN / "scripts/search_reference.py"), "Inter", "--domain", "font", "--subset", "cyrillic", "--json"], cwd=cwd, text=True, capture_output=True, check=True)
        first = json.loads(run.stdout)["candidates"][0]
        self.assertEqual(first["title"], "Inter")
        self.assertEqual(first["evidence_status"], "external_unverified")
        self.assertEqual(first["source"]["revision"], search.REVISION)

    def test_all_catalog_domains_and_unique_icon_inventory(self):
        overview = search.catalog()
        self.assertEqual(len(overview["stacks"]), 22)
        self.assertEqual(sum(overview["stacks"].values()), 1271)
        self.assertEqual({r["domain"] for r in overview["domains"]}, set(search.DOMAINS) - {"stack"})
        icons = search.records("icon")
        self.assertEqual(len(icons), 1517)
        self.assertEqual(len({r["title"] for r in icons}), len(icons))

    def test_font_subset_and_license_filter(self):
        self.assertTrue(search.retrieve("ABeeZee", "font", subsets=("cyrillic",))["abstained"])
        meta = copy.deepcopy(search.metadata())
        meta[0]["Inter"]["license"] = "unknown"
        with patch.object(search, "metadata", return_value=meta):
            result = search.retrieve("Inter", "font")
        self.assertNotIn("Inter", [r["title"] for r in result["candidates"]])

    def test_pairing_checks_both_family_scripts(self):
        result = search.retrieve("elegant serif", "typography", subsets=("cyrillic",))
        self.assertFalse(result["abstained"])
        for candidate in result["candidates"]:
            for family in candidate["font_metadata"]:
                self.assertIn("cyrillic", family["subsets"].split(" | "))

    def test_active_style_filter_and_explicit_historical_lookup(self):
        item = next(r for r in search.records("style") if r["row"]["Status"] == "deprecated")
        normal = search.retrieve(item["title"], "style", limit=5)
        self.assertNotIn(item["id"], [r["id"] for r in normal["candidates"]])
        explicit = search.retrieve(item["title"], "style", legacy=True, limit=5)
        self.assertIn(item["id"], [r["id"] for r in explicit["candidates"]])
        for candidate in explicit["candidates"]:
            self.assertFalse(search.STYLE_PROMPT_FIELDS & candidate["details"].keys())

    def test_missing_or_mismatched_stack_version_does_not_guess(self):
        with self.assertRaises(ValueError):
            search.retrieve("state local", "stack", stack="react")
        self.assertTrue(search.retrieve("state local", "stack", stack="react", version="18")["abstained"])
        matched = search.retrieve("state local", "stack", stack="react", version="19.2")["candidates"][0]
        self.assertEqual(matched["id"], "stack:react:1")
        self.assertEqual(matched["evidence_status"], "external_unverified")
        self.assertIn("requires_docs", matched["version_scope_match"])
        self.assertFalse(search.EXAMPLE_FIELDS & matched["details"].keys())

    def test_explicit_svelte_legacy_range_does_not_mix_active_generation(self):
        item = next(r for r in search.records("stack", "svelte") if r["row"]["Status"] == "deprecated")
        result = search.retrieve(item["title"], "stack", stack="svelte", version="4")
        self.assertFalse(result["abstained"])
        self.assertTrue(all(r["details"]["Status"] == "deprecated" for r in result["candidates"]))

    def test_full_icon_inventory_beyond_curated_rows_and_explicit_examples(self):
        result = search.retrieve("acorn", "icon")["candidates"][0]
        self.assertTrue(result["source"]["file"].endswith("phosphor-icons-upstream.json"))
        self.assertNotIn("clientImport", result["details"])
        self.assertTrue(result["semantic_context"])
        example = search.retrieve("acorn", "icon", examples=True)["candidates"][0]
        self.assertIn("clientImport", example["details"])

    def test_motion_tier_selects_feedback_not_a_dramatic_preset(self):
        candidates = search.retrieve("Hover Micro-interaction", "motion", tier="Subtle")["candidates"]
        self.assertEqual([r["id"] for r in candidates], ["motion:1"])
        self.assertNotIn("GSAP Snippet", candidates[0]["details"])

    def test_shared_icon_keeps_ssr_metadata_and_guidance_is_not_an_asset(self):
        icon = search.retrieve("arrow-right", "icon", examples=True)["candidates"][0]
        self.assertEqual(icon["record_type"], "icon")
        self.assertIn("/ssr", icon["details"]["ssrImport"])
        self.assertIn("Published In", icon["details"])
        self.assertEqual(len(icon["details"]["Weights"]), 6)
        self.assertTrue(icon["inventory_source"]["record_index"])
        guidance = search.retrieve("bold-typography-icon-system", "icon")["candidates"][0]
        self.assertEqual(guidance["record_type"], "usage_guidance")
        self.assertEqual(guidance["role"], "context_guidance")
        self.assertNotIn("inventory_source", guidance)

    def test_opaque_srgb_contrast_known_values_and_palette_output(self):
        self.assertAlmostEqual(search.contrast_ratio("#000000", "#FFFFFF"), 21)
        self.assertAlmostEqual(search.contrast_ratio("#777777", "#FFFFFF"), 4.47808945)
        with self.assertRaises(ValueError):
            search.contrast_ratio("rgba(0,0,0,.5)", "#FFFFFF")
        result = search.retrieve("SaaS (General)", "palette")["candidates"][0]
        self.assertEqual(len(result["opaque_srgb_contrast"]), 7)
        self.assertEqual(result["applicability"], "unverified")

    def test_weak_query_abstains_without_category_defaults(self):
        for domain in ("style", "product", "reasoning", "palette", "ux"):
            for query in ("quantum mango submarine", "", "   ", "the and for"):
                result = search.retrieve(query, domain)
                self.assertTrue(result["abstained"], domain)
                self.assertEqual(result["candidates"], [])

    def test_corpus_tampering_and_extra_files_are_detected(self):
        with tempfile.TemporaryDirectory() as elsewhere:
            root = Path(elsewhere)
            vendor = root / "knowledge/external/ui-ux-pro-max"
            shutil.copytree(search.CORPUS, vendor)
            shutil.copyfile(PLUGIN / "THIRD_PARTY_NOTICES.md", root / "THIRD_PARTY_NOTICES.md")
            path = vendor / "data/colors.csv"
            path.write_bytes(path.read_bytes() + b"\n")
            (vendor / "data/untracked.csv").write_text("unexpected", encoding="utf-8")
            errors = validate_corpus(root)
        self.assertTrue(any("hash mismatch" in r for r in errors))
        self.assertTrue(any("file-set mismatch" in r for r in errors))


if __name__ == "__main__":
    unittest.main()
