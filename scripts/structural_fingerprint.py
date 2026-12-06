from __future__ import annotations

import argparse
import hashlib
import json
import sys
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any


ALGORITHM = "designpro-structural-v1"


def canonical_json(value: object) -> str:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )


def fingerprint_payload(contract: dict[str, Any]) -> dict[str, Any]:
    sections = contract.get("sections", [])
    closure = contract.get("authored_closure", {})
    footer = contract.get("authored_footer", {})
    proof_sequence: list[str] = []
    for section in sections:
        proof_sequence.extend(section.get("claim_ids", []))
        proof_sequence.extend(section.get("proof_ids", []))

    return {
        "entry_model": contract.get("entry_model"),
        "governing_relationship": contract.get("governing_relationship"),
        "section_roles": [section.get("role") for section in sections],
        "layout_families": [
            section.get("layout_family") for section in sections
        ],
        "proof_sequence": list(dict.fromkeys(proof_sequence)),
        "rhythm_pattern": [section.get("rhythm") for section in sections],
        "responsive_modes": [
            section.get("mobile_transformation") for section in sections
        ],
        "cta_rhythm": contract.get("cta_rhythm", []),
        "closure_model": closure.get("model"),
        "footer_model": footer.get("model"),
    }


def compute_structural_fingerprint(
    contract: dict[str, Any],
) -> dict[str, Any]:
    payload = fingerprint_payload(contract)
    signature = canonical_json(payload)
    return {
        "algorithm": ALGORITHM,
        "canonical_signature": signature,
        "sha256": hashlib.sha256(signature.encode("utf-8")).hexdigest(),
        **payload,
    }


def validate_structural_fingerprint(
    contract: dict[str, Any],
) -> list[str]:
    declared = contract.get("structural_fingerprint")
    if not isinstance(declared, dict):
        return ["structural_fingerprint is missing"]
    expected = compute_structural_fingerprint(contract)
    errors: list[str] = []
    for field, expected_value in expected.items():
        if declared.get(field) != expected_value:
            errors.append(f"structural_fingerprint.{field} does not match")
    return errors


def _sequence_similarity(left: list[Any], right: list[Any]) -> float:
    return SequenceMatcher(a=left, b=right, autojunk=False).ratio()


def _set_similarity(left: list[Any], right: list[Any]) -> float:
    left_set = {canonical_json(value) for value in left}
    right_set = {canonical_json(value) for value in right}
    if not left_set and not right_set:
        return 1.0
    return len(left_set & right_set) / len(left_set | right_set)


def compare_structural_fingerprints(
    left: dict[str, Any],
    right: dict[str, Any],
) -> dict[str, Any]:
    dimensions = {
        "section-sequence": _sequence_similarity(
            left["section_roles"],
            right["section_roles"],
        ),
        "layout-family": _sequence_similarity(
            left["layout_families"],
            right["layout_families"],
        ),
        "proof-sequence": _set_similarity(
            left["proof_sequence"],
            right["proof_sequence"],
        ),
        "rhythm": _sequence_similarity(
            left["rhythm_pattern"],
            right["rhythm_pattern"],
        ),
        "responsive-mode": _set_similarity(
            left["responsive_modes"],
            right["responsive_modes"],
        ),
        "cta-rhythm": _sequence_similarity(
            left["cta_rhythm"],
            right["cta_rhythm"],
        ),
        "entry-model": float(left["entry_model"] == right["entry_model"]),
        "closure": float(left["closure_model"] == right["closure_model"]),
        "footer": float(left["footer_model"] == right["footer_model"]),
        "governing-relationship": float(
            left["governing_relationship"]
            == right["governing_relationship"]
        ),
    }
    weights = {
        "section-sequence": 0.18,
        "layout-family": 0.14,
        "proof-sequence": 0.12,
        "rhythm": 0.08,
        "responsive-mode": 0.08,
        "cta-rhythm": 0.08,
        "entry-model": 0.08,
        "closure": 0.08,
        "footer": 0.06,
        "governing-relationship": 0.10,
    }
    score = sum(
        dimensions[name] * weights[name] for name in dimensions
    )
    return {
        "algorithm": "designpro-cross-project-v1",
        "dimensions": {
            name: round(value, 4)
            for name, value in dimensions.items()
        },
        "diagnostic_score": round(score, 4),
        "automatic_score_is_decisive": False,
        "qualitative_review_required": True,
    }


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute or check a DesignPro structural fingerprint."
    )
    parser.add_argument("contract", type=Path)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the embedded fingerprint differs",
    )
    args = parser.parse_args()
    contract = load_json(args.contract)
    if args.check:
        errors = validate_structural_fingerprint(contract)
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            return 1
    print(
        json.dumps(
            compute_structural_fingerprint(contract),
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
