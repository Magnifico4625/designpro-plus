from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
INIT = PLUGIN / "scripts" / "init_project.py"
VALIDATE = PLUGIN / "scripts" / "validate_artifacts.py"


class ProjectInitializationTests(unittest.TestCase):
    def test_initializer_creates_valid_intake_and_refuses_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "site"
            target.mkdir()
            first = subprocess.run(
                [
                    sys.executable,
                    str(INIT),
                    str(target),
                    "--project-id",
                    "fixture-project",
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(first.returncode, 0, first.stderr)

            validation = subprocess.run(
                [
                    sys.executable,
                    str(VALIDATE),
                    str(target),
                    "--allow-incomplete",
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(validation.returncode, 0, validation.stderr)

            second = subprocess.run(
                [
                    sys.executable,
                    str(INIT),
                    str(target),
                    "--project-id",
                    "fixture-project",
                ],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(second.returncode, 1)
            self.assertIn("refusing to overwrite", second.stderr)


if __name__ == "__main__":
    unittest.main()
