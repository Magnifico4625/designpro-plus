"""Check heuristic metadata integrity; never infer effectiveness from a file."""
from __future__ import annotations

import json
from pathlib import Path

from validate_artifacts import schema_errors


def validate_heuristics(root: Path) -> list[str]:
    root = root.resolve()
    try:
        data = json.loads((root / "knowledge/heuristics.json").read_text(encoding="utf-8"))
        schema = json.loads((root / "knowledge/heuristics.schema.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"heuristics: cannot read metadata/schema: {exc}"]
    errors = schema_errors(data, schema)
    if errors:
        return [f"heuristics: {error}" for error in errors]
    seen: set[str] = set()
    for item in data["heuristics"]:
        label = item["id"]
        if label in seen:
            errors.append(f"{label}: duplicate heuristic ID")
        seen.add(label)
        evaluations = []
        for record in item["evidence"]:
            path = (root / record["path"]).resolve()
            if not path.is_relative_to(root):
                errors.append(f"{label}: evidence escapes plugin")
            elif not path.is_file():
                errors.append(f"{label}: missing evidence file")
            else:
                try:
                    contents = path.read_text(encoding="utf-8")
                except (OSError, UnicodeError) as exc:
                    errors.append(f"{label}: unreadable evidence: {exc}")
                else:
                    if record["locator"] not in contents:
                        errors.append(f"{label}: evidence locator is absent")
            if record["type"] == "comparative-evaluation":
                if not record.get("validated_at"):
                    errors.append(f"{label}: comparative evaluation needs validated_at")
                else:
                    evaluations.append(record["validated_at"])
            elif "validated_at" in record:
                errors.append(f"{label}: observation is not comparative validation")
        latest = max(evaluations) if evaluations else None
        if item["last_validated"] != latest:
            errors.append(f"{label}: last_validated must match the latest comparative evaluation or be null")
        if item["confidence"] != "unknown" and not evaluations:
            errors.append(f"{label}: model-guidance confidence requires comparative evidence")
    return errors


if __name__ == "__main__":
    import sys
    findings = validate_heuristics(Path(__file__).resolve().parents[1])
    for finding in findings:
        print(f"ERROR: {finding}", file=sys.stderr)
    if not findings:
        print("OK: heuristic metadata and evidence links; effectiveness is not inferred")
    raise SystemExit(bool(findings))
