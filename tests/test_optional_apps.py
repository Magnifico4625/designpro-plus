from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PLUGIN / "scripts"))
from validate_plugin_knowledge import validate_optional_apps  # noqa: E402


class OptionalAppsTests(unittest.TestCase):
    def test_packaged_connection_is_optional(self) -> None:
        manifest = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text("utf-8"))
        self.assertEqual(validate_optional_apps(PLUGIN, manifest), [])

    def test_missing_mapping_and_escaping_path_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.assertTrue(validate_optional_apps(root, {"apps": "./.app.json"}))
            self.assertTrue(validate_optional_apps(root, {"apps": "../.app.json"}))

    def test_malformed_and_wrong_type_mappings_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / ".app.json"
            for value in ("{", "[]", '{"apps": []}', '{"apps": {"figma": null}}'):
                with self.subTest(value=value):
                    path.write_text(value, encoding="utf-8")
                    self.assertTrue(validate_optional_apps(root, {"apps": "./.app.json"}))

    def test_required_connection_invalid_id_and_extra_fields_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = {"id": "connector_example", "optional": True, "required": False}
            mutations = (
                {"required": True}, {"optional": False}, {"optional": 1},
                {"id": "https://example.com/mcp"}, {"id": "connector_"},
                {"access_token": "not-a-credential"},
            )
            for mutation in mutations:
                with self.subTest(mutation=mutation):
                    (root / ".app.json").write_text(
                        json.dumps({"apps": {"figma": {**base, **mutation}}}),
                        encoding="utf-8",
                    )
                    self.assertTrue(validate_optional_apps(root, {"apps": "./.app.json"}))


if __name__ == "__main__":
    unittest.main()
