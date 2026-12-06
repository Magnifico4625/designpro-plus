from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
ADAPTER = PLUGIN / "adapters" / "generic-static"
SPEC = importlib.util.spec_from_file_location(
    "designpro_generic_static",
    ADAPTER / "inspect_adapter.py",
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def manifest() -> dict:
    return {
        "schema_version": "1.0.0",
        "adapter_id": "generic-static",
        "revision": "a1",
        "mode": "static-directory",
        "source_dir": "src",
        "output_dir": "dist",
        "routes": [{"path": "/", "entry": "index.html"}],
        "commands": {"build": None, "preview": None, "stop": None},
        "collect": ["dist", ".designpro"],
    }


class GenericStaticAdapterTests(unittest.TestCase):
    def test_vertical_fixture_output_is_ready(self) -> None:
        fixture = PLUGIN / "tests" / "fixtures" / "valid"
        report = MODULE.inspect_project(fixture, require_output=True)
        self.assertEqual(report["status"], "ready", report)
        self.assertEqual(report["errors"], [])

    def test_valid_static_output_is_ready(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            (project / "src").mkdir()
            (project / "dist").mkdir()
            (project / "dist" / "index.html").write_text(
                "<!doctype html><html lang=\"en\"><head><title>Test</title>"
                "</head><body><main><h1>Proof</h1></main></body></html>",
                encoding="utf-8",
            )
            write_json(project / ".designpro" / "adapter-manifest.json", manifest())
            report = MODULE.inspect_project(project, require_output=True)
            self.assertEqual(report["status"], "ready", report)
            self.assertEqual(report["errors"], [])

    def test_missing_output_is_planned_until_required(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            (project / "src").mkdir()
            write_json(project / ".designpro" / "adapter-manifest.json", manifest())
            planned = MODULE.inspect_project(project)
            required = MODULE.inspect_project(project, require_output=True)
            self.assertEqual(planned["status"], "planned")
            self.assertEqual(required["status"], "failed")

    def test_manifest_path_escape_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            report = MODULE.inspect_project(
                project,
                manifest_relative="../outside.json",
            )
            self.assertEqual(report["status"], "failed")
            self.assertTrue(any("escapes" in item for item in report["errors"]))

    def test_missing_root_relative_asset_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            (project / "src").mkdir()
            (project / "dist").mkdir()
            (project / "dist" / "index.html").write_text(
                (
                    "<!doctype html><html lang=\"en\"><head>"
                    "<title>Fixture</title></head><body><main><h1>Test</h1>"
                    "<img src=\"/assets/missing.webp\" alt=\"\">"
                    "</main></body></html>"
                ),
                encoding="utf-8",
            )
            write_json(project / ".designpro" / "adapter-manifest.json", manifest())
            report = MODULE.inspect_project(project, require_output=True)
            self.assertEqual(report["status"], "failed")
            self.assertTrue(
                any("missing.webp" in error for error in report["errors"])
            )


if __name__ == "__main__":
    unittest.main()
