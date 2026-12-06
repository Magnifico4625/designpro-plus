#!/usr/bin/env python3
"""Check integrity/attribution of the external reference corpus, not design quality."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVISION = "09170eec67eefd46a7ae85de61b40c194020f997"


def validate_corpus(root: Path = ROOT) -> list[str]:
    folder = root / "knowledge" / "external" / "ui-ux-pro-max"
    errors = []
    try:
        manifest = json.loads((folder / "SNAPSHOT.json").read_text(encoding="utf-8-sig"))
        if manifest.get("revision") != REVISION:
            errors.append("external corpus revision mismatch")
        if manifest.get("source") != "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill":
            errors.append("external corpus source mismatch")
        expected = set()
        for item in manifest["files"]:
            relative = item["path"]
            path = (folder / relative).resolve()
            if not path.is_relative_to(folder.resolve()) or relative in expected:
                errors.append(f"external corpus unsafe/duplicate path: {relative}")
                continue
            expected.add(relative)
            if not path.is_file():
                errors.append(f"external corpus missing file: {relative}")
                continue
            payload = path.read_bytes()
            if len(payload) != item["bytes"] or hashlib.sha256(payload).hexdigest() != item["sha256"]:
                errors.append(f"external corpus hash mismatch: {relative}")
        actual = {path.relative_to(folder).as_posix() for path in (folder / "data").rglob("*") if path.is_file()}
        actual.add("LICENSE")
        if actual != expected or manifest.get("data_file_count") != len(actual) - 1:
            errors.append("external corpus manifest/file-set mismatch")
        for path in (folder / "data").rglob("*.csv"):
            with path.open(encoding="utf-8-sig", newline="") as stream:
                for index, row in enumerate(csv.DictReader(stream), 1):
                    if None in row or None in row.values():
                        errors.append(f"external corpus malformed CSV: {path.name} record {index}")
        for path in (folder / "data").glob("*.json"):
            json.loads(path.read_text(encoding="utf-8-sig"))
        if not (root / "THIRD_PARTY_NOTICES.md").is_file() or not (folder / "PHOSPHOR-LICENSE").is_file():
            errors.append("external corpus missing third-party notices")
    except (OSError, ValueError, KeyError, TypeError) as error:
        errors.append(f"external corpus validation failed: {error}")
    return errors


if __name__ == "__main__":
    errors = validate_corpus()
    print("\n".join(errors) if errors else "OK: pinned external corpus hashes, CSV structure, JSON and attribution")
    raise SystemExit(bool(errors))
