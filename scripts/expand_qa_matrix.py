#!/usr/bin/env python3
"""Check or safely expand the declared DesignPro+ QA matrix."""

from __future__ import annotations

import argparse
import json
import sys
from itertools import product
from pathlib import Path
from typing import Any


def key(cell: dict[str, Any]) -> tuple[str, str, str, str, str, str, str, str]:
    return (
        str(cell["route"]),
        str(cell["viewport"]),
        str(cell["state"]),
        str(cell["input_mode"]),
        str(cell["motion_mode"]),
        str(cell["theme"]),
        str(cell["locale"]),
        str(cell["network_profile"]),
    )


def expected_cells(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "route": route["path"],
            "viewport": viewport["id"],
            "state": state,
            "input_mode": input_mode,
            "motion_mode": motion_mode,
            "theme": theme,
            "locale": locale,
            "network_profile": network,
        }
        for route in manifest["routes"]
        for (
            viewport,
            state,
            input_mode,
            motion_mode,
            theme,
            locale,
            network,
        ) in product(
            manifest["viewports"],
            route["required_states"],
            manifest["input_modes"],
            manifest["motion_modes"],
            manifest["themes"],
            manifest["locales"],
            manifest["network_profiles"],
        )
    ]


def analyze(manifest: dict[str, Any]) -> dict[str, Any]:
    expected = expected_cells(manifest)
    expected_by_key = {key(cell): cell for cell in expected}
    actual_keys = [key(cell) for cell in manifest.get("cells", [])]
    actual_set = set(actual_keys)
    return {
        "expected": len(expected),
        "actual": len(actual_keys),
        "duplicate_count": len(actual_keys) - len(actual_set),
        "missing": [
            expected_by_key[item]
            for item in sorted(set(expected_by_key) - actual_set)
        ],
        "extra": [
            {
                "route": item[0],
                "viewport": item[1],
                "state": item[2],
                "input_mode": item[3],
                "motion_mode": item[4],
                "theme": item[5],
                "locale": item[6],
                "network_profile": item[7],
            }
            for item in sorted(actual_set - set(expected_by_key))
        ],
    }


def apply_missing(manifest: dict[str, Any], report: dict[str, Any]) -> None:
    for dimensions in report["missing"]:
        manifest.setdefault("cells", []).append(
            {
                **dimensions,
                "status": "blocked",
                "lanes": list(manifest["required_lanes"]),
                "evidence": [],
                "reason": "Evidence has not been captured for this declared QA cell.",
            }
        )
    manifest["cells"].sort(key=key)
    if report["missing"]:
        manifest["outcome"] = "blocked"
        blocked = manifest.setdefault("blocked_evidence", [])
        marker = {
            "dimension": "qa-matrix",
            "reason": (
                f"{len(report['missing'])} declared cells await evidence capture."
            ),
        }
        if marker not in blocked:
            blocked.append(marker)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check or add blocked placeholders for missing QA cells."
    )
    parser.add_argument("manifest", type=Path)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Add missing cells as blocked; never fabricates passed evidence.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    report = analyze(manifest)
    if args.apply:
        if report["duplicate_count"] or report["extra"]:
            print(
                "ERROR: fix duplicate or extra cells before expansion.",
                file=sys.stderr,
            )
            return 1
        apply_missing(manifest, report)
        temporary = args.manifest.with_suffix(args.manifest.suffix + ".tmp")
        temporary.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(args.manifest)
        report = analyze(manifest)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["duplicate_count"] or report["missing"] or report["extra"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
