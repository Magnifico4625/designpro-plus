#!/usr/bin/env python3
"""Create a non-destructive DesignPro+ project workspace."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize .designpro/ and a Project Contract."
    )
    parser.add_argument("target", type=Path, help="Target web project directory.")
    parser.add_argument("--project-id", required=True)
    parser.add_argument("--audience", default="To be confirmed")
    parser.add_argument("--primary-action", default="To be confirmed")
    parser.add_argument("--business-goal", default="To be confirmed")
    parser.add_argument(
        "--mode",
        choices=("direct", "governed", "studio"),
        default="direct",
        help="Use Direct for a compact brief, or declare governed/studio gates.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not ID_PATTERN.fullmatch(args.project_id):
        print(
            "ERROR: --project-id must use lowercase kebab-case.",
            file=sys.stderr,
        )
        return 2

    target = args.target.resolve()
    if not target.is_dir():
        print(f"ERROR: target directory does not exist: {target}", file=sys.stderr)
        return 2

    workspace = target / ".designpro"
    contract_path = workspace / "project-contract.json"
    direct_brief_path = workspace / "direct-brief.md"
    if contract_path.exists() or direct_brief_path.exists():
        print(
            f"ERROR: refusing to overwrite an existing DesignPro+ brief in: {workspace}",
            file=sys.stderr,
        )
        return 1

    if args.mode == "direct":
        workspace.mkdir(parents=True, exist_ok=True)
        direct_brief_path.write_text(
            "\n".join(
                (
                    f"# {args.project_id}",
                    "",
                    "## Direct brief",
                    "",
                    f"Audience: {args.audience}",
                    f"Primary action: {args.primary_action}",
                    f"Business goal: {args.business_goal}",
                    "",
                    "This compact Direct brief does not claim rendered QA has passed.",
                )
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"OK: initialized compact Direct brief at {direct_brief_path}")
        return 0

    (workspace / "directions").mkdir(parents=True, exist_ok=True)
    (workspace / "findings").mkdir(parents=True, exist_ok=True)
    contract = {
        "schema_version": "1.0.0",
        "project_id": args.project_id,
        "revision": "p1",
        "audience": {
            "primary": args.audience,
            "primary_action": args.primary_action,
            "secondary": [],
        },
        "autonomy": {
            "enabled": False,
            "authorized_by": None,
            "authorized_at": None,
            "scope": [],
            "allow_business_logic_deferral": False,
        },
        "business_logic": {
            "value_exchange": "To be confirmed",
            "business_model": "To be confirmed",
            "primary_user_problem": "To be confirmed",
            "primary_decision": args.primary_action,
            "decision_drivers": ["To be confirmed"],
            "trust_requirements": ["To be confirmed"],
            "category_native_signals": ["To be confirmed"],
            "audience_sensitivities": ["To be confirmed"],
            "misleading_signals": [],
            "understanding_status": "pending",
            "confirmation": {
                "prompt": "I understand the business logic as follows: To be confirmed. Is this correct?",
                "response": None,
                "deferred_reason": None,
            },
        },
        "creative_policy": {
            "generative_assets": {
                "mode": "approval-required",
                "preserve_user_assets": True,
                "allowed_roles": [
                    "identity",
                    "explanation",
                    "atmosphere",
                    "utility",
                ],
                "forbidden_uses": [
                    "Synthetic media must not impersonate proof, customers, staff, testimonials, results, places, metrics, or live product state"
                ],
            },
            "generation_delegation": {
                "allowed": True,
                "preferred_model": None,
                "reasoning_effort": "unknown",
                "parent_review_required": True,
            },
            "expressive_technology": {
                "selection_mode": "audience-calibrated",
                "audience_tolerance": "unknown",
                "default_intensity": "subtle",
                "assessment_factors": [
                    "Audience intent, anxiety, digital literacy, task frequency, brand posture, product meaning, performance, accessibility, and maintenance"
                ],
            },
        },
        "business_goals": [args.business_goal],
        "scope": {
            "routes": ["/"],
            "included": ["Initial website experience"],
            "excluded": [],
        },
        "content": {
            "required": ["Primary offer", "Primary action"],
            "claims": [],
            "proof_inventory": [],
        },
        "constraints": {
            "hard": [
                {
                    "id": "semantic-baseline",
                    "statement": "Primary content and action remain semantic",
                    "verification": "Inspect rendered DOM and static fallback",
                }
            ],
            "soft_preferences": [],
            "adoption_risks": [],
        },
        "targets": {
            "accessibility": "Project baseline to be confirmed",
            "performance": ["Project performance budgets to be confirmed"],
        },
        "ownership": {
            "delivery": "To be confirmed",
            "maintenance": "To be confirmed",
        },
        "references": {
            "library_revision": "none",
            "allowed_ids": [],
            "exclusions": ["No copied identity, content, media, or signature composition"],
        },
        "workflow": {
            "mode": args.mode,
            "required_artifacts": (
                [
                    {
                        "artifact": "direction-contract",
                        "risk": "Business logic must be grounded before a direction is selected",
                    }
                ]
                if args.mode == "governed"
                else []
            ),
        },
        "unknowns": [
            "Business logic confirmation",
            "Category-native and misleading signals",
            "Available proof assets",
            "Generative asset policy",
            "Audience tolerance for expressive technology",
            "Content obligations",
            "Target viewports and states",
            "Delivery and maintenance constraints",
        ],
    }
    contract_path.write_text(
        json.dumps(contract, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"OK: initialized {workspace}")
    print(
        "Next: select only the gates that address named project risks."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
