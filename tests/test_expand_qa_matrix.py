from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
EXPAND = PLUGIN / "scripts" / "expand_qa_matrix.py"
FIXTURE = PLUGIN / "tests" / "fixtures" / "valid" / ".designpro" / "qa-manifest.json"


class QAMatrixExpansionTests(unittest.TestCase):
    def test_missing_cell_is_added_as_blocked_not_passed(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            manifest_path = Path(temp) / "qa-manifest.json"
            shutil.copy2(FIXTURE, manifest_path)
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["cells"].pop()
            manifest_path.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            result = subprocess.run(
                [sys.executable, str(EXPAND), str(manifest_path), "--apply"],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            expanded = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(expanded["outcome"], "blocked")
            blocked = [cell for cell in expanded["cells"] if cell["status"] == "blocked"]
            self.assertEqual(len(blocked), 1)
            self.assertEqual(blocked[0]["evidence"], [])


if __name__ == "__main__":
    unittest.main()
