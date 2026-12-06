import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN_ROOT / "scripts"))
import search_shaders
import validate_shader_catalog


class ShaderCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog, cls.provenance = search_shaders.load_data()

    def test_full_catalog_and_provenance_validate(self):
        self.assertEqual(self.catalog["component_count"], 199)
        self.assertEqual(validate_shader_catalog.validate(PLUGIN_ROOT), [])

    def test_tampered_catalog_is_detected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "knowledge" / "external" / "shaders"
            target.mkdir(parents=True)
            for filename in ("catalog.json", "LICENSE", "provenance.json"):
                (target / filename).write_bytes((PLUGIN_ROOT / "knowledge" / "external" / "shaders" / filename).read_bytes())
            catalog_path = target / "catalog.json"
            catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
            catalog["components"][0]["description"] += " changed"
            catalog_path.write_text(json.dumps(catalog), encoding="utf-8")
            errors = validate_shader_catalog.validate(root)
            self.assertIn("catalog SHA-256 mismatch", errors)

    def test_search_abstains_for_empty_punctuation_and_no_match(self):
        for query in ("", "... !!!", "---", "___", "qzxvkjw zzqvkjm"):
            result = search_shaders.search(self.catalog, self.provenance, query)
            self.assertFalse(result["matched"], query)
            self.assertEqual(result["results"], [], query)

    def test_category_is_exact_and_limit_is_bounded(self):
        result = search_shaders.search(self.catalog, self.provenance, "gradient", category="Textures", limit=999)
        self.assertTrue(result["matched"])
        self.assertLessEqual(len(result["results"]), 20)
        self.assertTrue(all(item["category"] == "Textures" for item in result["results"]))
        self.assertFalse(search_shaders.search(self.catalog, self.provenance, "gradient", category="textures")["matched"])

    def test_results_expose_literal_props_and_pinned_urls(self):
        result = search_shaders.search(self.catalog, self.provenance, "Aurora", limit=1)
        item = result["results"][0]
        self.assertIsInstance(item["props_names"], list)
        self.assertIn(self.provenance["revision"], item["source_url"])
        self.assertTrue(item["source_url"].startswith("https://github.com/shader-effects-inc/shaders/blob/"))
        self.assertNotIn("upstream", item["source_url"])

    def test_portable_source_path_rejects_absolute_and_traversal_paths(self):
        for value in ("../outside/index.ts", "C:/outside/index.ts", "\\\\server\\share\\index.ts", "packages\\core\\src\\index.ts", "/absolute/index.ts"):
            self.assertFalse(validate_shader_catalog.portable_source_path(value), value)
        self.assertTrue(validate_shader_catalog.portable_source_path("packages/core/src/shaders/Aurora/index.ts"))

    def test_script_resolves_plugin_root_from_its_own_path(self):
        with tempfile.TemporaryDirectory() as temporary:
            completed = subprocess.run(
                [sys.executable, str(PLUGIN_ROOT / "scripts" / "search_shaders.py"), "Aurora", "--limit", "1"],
                cwd=temporary,
                check=True,
                text=True,
                capture_output=True,
            )
        payload = json.loads(completed.stdout)
        self.assertTrue(payload["matched"])
        self.assertEqual(payload["results"][0]["name"], "Aurora")


if __name__ == "__main__":
    unittest.main()
