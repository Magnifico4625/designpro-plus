#!/usr/bin/env python3
"""Validate a DesignPro+ artifact bundle without third-party dependencies."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date, datetime
from itertools import product
from pathlib import Path
from typing import Any
from urllib.parse import urlparse


PLUGIN_ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = PLUGIN_ROOT / "schemas"
REGISTRY = PLUGIN_ROOT / "execution" / "registry.json"
KNOWLEDGE = PLUGIN_ROOT / "knowledge" / "registry.json"

SCHEMA_FILES = {
    "project": "project-contract.schema.json",
    "direction": "direction-contract.schema.json",
    "asset": "asset-plan.schema.json",
    "build": "build-receipt.schema.json",
    "qa": "qa-manifest.schema.json",
    "finding": "finding.schema.json",
    "correction": "correction-receipt.schema.json",
    "learning": "learning-proposal.schema.json",
    "evidence_source": "evidence-source.schema.json",
    "generation_brief": "generation-brief.schema.json",
    "generation_receipt": "generation-receipt.schema.json",
    "critique": "design-critique.schema.json",
    "studio_plan": "studio-plan.schema.json",
    "agent_run_receipt": "agent-run-receipt.schema.json",
    "page_architecture": "page-architecture-contract.schema.json",
    "visual_iteration": "visual-iteration.schema.json",
    "studio_preview": "studio-preview-manifest.schema.json",
    "cross_project_critique": "cross-project-critique.schema.json",
}

PACK_STATUSES = {
    "guidance",
    "desk-reviewed",
    "prototype-verified",
    "browser-verified",
    "pilot-validated",
    "eligible-for-plugin",
}

WORKFLOW_MODES = {"direct", "governed", "studio"}


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def json_type_matches(value: Any, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    return False


def canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def resolve_inside(base: Path, relative: str) -> Path:
    resolved_base = base.resolve()
    resolved = (resolved_base / relative).resolve()
    if resolved != resolved_base and resolved_base not in resolved.parents:
        raise ValueError(f"path escapes declared root: {relative}")
    return resolved


def resolve_ref(root: dict[str, Any], ref: str) -> dict[str, Any]:
    if not ref.startswith("#/"):
        raise ValueError(f"only local schema refs are supported: {ref}")
    current: Any = root
    for raw_part in ref[2:].split("/"):
        part = raw_part.replace("~1", "/").replace("~0", "~")
        current = current[part]
    if not isinstance(current, dict):
        raise ValueError(f"schema ref does not resolve to an object: {ref}")
    return current


def format_valid(value: str, format_name: str) -> bool:
    try:
        if format_name == "date":
            date.fromisoformat(value)
            return True
        if format_name == "date-time":
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return parsed.tzinfo is not None
        if format_name == "uri":
            parsed = urlparse(value)
            return bool(parsed.scheme and (parsed.netloc or parsed.scheme == "file"))
    except ValueError:
        return False
    return True


def schema_errors(
    instance: Any,
    schema: dict[str, Any],
    *,
    root: dict[str, Any] | None = None,
    path: str = "<root>",
) -> list[str]:
    root = root or schema
    errors: list[str] = []

    if "$ref" in schema:
        target = resolve_ref(root, str(schema["$ref"]))
        return schema_errors(instance, target, root=root, path=path)

    expected = schema.get("type")
    if expected is not None:
        expected_types = [expected] if isinstance(expected, str) else list(expected)
        if not any(json_type_matches(instance, item) for item in expected_types):
            return [f"{path}: expected type {expected_types}, got {type(instance).__name__}"]

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: expected constant {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        errors.append(f"{path}: value {instance!r} is not in {schema['enum']!r}")

    if isinstance(instance, dict):
        if len(instance) < int(schema.get("minProperties", 0)):
            errors.append(f"{path}: too few properties")
        required = schema.get("required", [])
        for key in required:
            if key not in instance:
                errors.append(f"{path}: missing required property {key!r}")
        properties = schema.get("properties", {})
        for key, value in instance.items():
            child = properties.get(key)
            if isinstance(child, dict):
                errors.extend(
                    schema_errors(value, child, root=root, path=f"{path}/{key}")
                )
                continue
            additional = schema.get("additionalProperties", True)
            if additional is False:
                errors.append(f"{path}: unexpected property {key!r}")
            elif isinstance(additional, dict):
                errors.extend(
                    schema_errors(value, additional, root=root, path=f"{path}/{key}")
                )

    if isinstance(instance, list):
        if len(instance) < int(schema.get("minItems", 0)):
            errors.append(f"{path}: too few items")
        if "maxItems" in schema and len(instance) > int(schema["maxItems"]):
            errors.append(f"{path}: too many items")
        if schema.get("uniqueItems"):
            values = [canonical(item) for item in instance]
            if len(values) != len(set(values)):
                errors.append(f"{path}: items must be unique")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                errors.extend(
                    schema_errors(item, item_schema, root=root, path=f"{path}/{index}")
                )
        contains = schema.get("contains")
        if isinstance(contains, dict) and not any(
            not schema_errors(item, contains, root=root, path=path)
            for item in instance
        ):
            errors.append(f"{path}: no item satisfies contains")

    if isinstance(instance, str):
        if len(instance) < int(schema.get("minLength", 0)):
            errors.append(f"{path}: string is too short")
        if "pattern" in schema and re.search(str(schema["pattern"]), instance) is None:
            errors.append(f"{path}: string does not match {schema['pattern']!r}")
        if "format" in schema and not format_valid(instance, str(schema["format"])):
            errors.append(f"{path}: invalid {schema['format']} value")

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append(f"{path}: value is below minimum {schema['minimum']}")
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append(f"{path}: value is above maximum {schema['maximum']}")
        if "exclusiveMinimum" in schema and instance <= schema["exclusiveMinimum"]:
            errors.append(
                f"{path}: value is not above exclusive minimum "
                f"{schema['exclusiveMinimum']}"
            )
        if "exclusiveMaximum" in schema and instance >= schema["exclusiveMaximum"]:
            errors.append(
                f"{path}: value is not below exclusive maximum "
                f"{schema['exclusiveMaximum']}"
            )

    for clause in schema.get("allOf", []):
        errors.extend(schema_errors(instance, clause, root=root, path=path))

    any_of = schema.get("anyOf")
    if isinstance(any_of, list) and not any(
        not schema_errors(instance, clause, root=root, path=path)
        for clause in any_of
    ):
        errors.append(f"{path}: value does not satisfy anyOf")

    one_of = schema.get("oneOf")
    if isinstance(one_of, list):
        matching = sum(
            not schema_errors(instance, clause, root=root, path=path)
            for clause in one_of
        )
        if matching != 1:
            errors.append(f"{path}: value does not satisfy exactly one oneOf")

    condition = schema.get("if")
    then = schema.get("then")
    if isinstance(condition, dict) and isinstance(then, dict):
        if not schema_errors(instance, condition, root=root, path=path):
            errors.extend(schema_errors(instance, then, root=root, path=path))

    return errors


def locate_root(path: Path) -> Path:
    resolved = path.resolve()
    nested = resolved / ".designpro"
    return nested if nested.is_dir() else resolved


def load_optional(path: Path, errors: list[str]) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        value = load_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{path.name}: cannot read JSON: {exc}")
        return None
    if not isinstance(value, dict):
        errors.append(f"{path.name}: root must be an object")
        return None
    return value


def collect_bundle(root: Path, errors: list[str]) -> dict[str, Any]:
    direction_paths = sorted((root / "directions").glob("*.json"))
    if not direction_paths and (root / "direction-contract.json").is_file():
        direction_paths = [root / "direction-contract.json"]

    finding_paths = sorted((root / "findings").glob("*.json"))
    if not finding_paths and (root / "finding.json").is_file():
        finding_paths = [root / "finding.json"]

    directions = [
        item
        for path in direction_paths
        if (item := load_optional(path, errors)) is not None
    ]
    findings = [
        item
        for path in finding_paths
        if (item := load_optional(path, errors)) is not None
    ]
    evidence_source_paths = sorted((root / "evidence-sources").glob("*.json"))
    evidence_sources = [
        item
        for path in evidence_source_paths
        if (item := load_optional(path, errors)) is not None
    ]
    generation_brief_paths = sorted(
        (root / "generation" / "briefs").glob("*.json")
    )
    generation_receipt_paths = sorted(
        (root / "generation" / "receipts").glob("*.json")
    )
    generation_briefs = [
        item
        for path in generation_brief_paths
        if (item := load_optional(path, errors)) is not None
    ]
    generation_receipts = [
        item
        for path in generation_receipt_paths
        if (item := load_optional(path, errors)) is not None
    ]
    agent_run_paths = sorted((root / "runs").glob("*.json"))
    agent_runs = [
        item
        for path in agent_run_paths
        if (item := load_optional(path, errors)) is not None
    ]
    visual_iteration_paths = sorted((root / "visual-iterations").glob("*.json"))
    visual_iterations = [
        item
        for path in visual_iteration_paths
        if (item := load_optional(path, errors)) is not None
    ]
    return {
        "root": root,
        "project": load_optional(root / "project-contract.json", errors),
        "directions": directions,
        "asset": load_optional(root / "asset-plan.json", errors),
        "build": load_optional(root / "build-receipt.json", errors),
        "qa": load_optional(root / "qa-manifest.json", errors),
        "findings": findings,
        "evidence_sources": evidence_sources,
        "generation_briefs": generation_briefs,
        "generation_receipts": generation_receipts,
        "studio_plan": load_optional(root / "studio-plan.json", errors),
        "agent_runs": agent_runs,
        "page_architecture": load_optional(
            root / "page-architecture-contract.json", errors
        ),
        "visual_iterations": visual_iterations,
        "studio_preview": load_optional(
            root / "studio-preview-manifest.json", errors
        ),
        "cross_project_critique": load_optional(
            root / "cross-project-critique.json", errors
        ),
        "critique": load_optional(root / "design-critique.json", errors),
        "correction": load_optional(root / "correction-receipt.json", errors),
        "learning": load_optional(root / "learning-proposal.json", errors),
        "decision_path": root / "direction-decision.md",
    }


def validate_schemas(bundle: dict[str, Any], errors: list[str]) -> None:
    schemas = {name: load_json(SCHEMAS / filename) for name, filename in SCHEMA_FILES.items()}
    artifacts: list[tuple[str, str, dict[str, Any]]] = []
    for key in (
        "project",
        "asset",
        "build",
        "qa",
        "critique",
        "correction",
        "learning",
        "studio_plan",
        "page_architecture",
        "studio_preview",
        "cross_project_critique",
    ):
        value = bundle[key]
        if value is not None:
            artifacts.append((key, key, value))
    artifacts.extend(("direction", "direction", value) for value in bundle["directions"])
    artifacts.extend(("finding", "finding", value) for value in bundle["findings"])
    artifacts.extend(
        ("evidence_source", "evidence_source", value)
        for value in bundle["evidence_sources"]
    )
    artifacts.extend(
        ("generation_brief", "generation_brief", value)
        for value in bundle["generation_briefs"]
    )
    artifacts.extend(
        ("generation_receipt", "generation_receipt", value)
        for value in bundle["generation_receipts"]
    )
    artifacts.extend(
        ("agent_run_receipt", "agent_run_receipt", value)
        for value in bundle["agent_runs"]
    )
    artifacts.extend(
        ("visual_iteration", "visual_iteration", value)
        for value in bundle["visual_iterations"]
    )
    for label, schema_key, artifact in artifacts:
        errors.extend(
            f"{label}: {message}"
            for message in schema_errors(artifact, schemas[schema_key])
        )


def workflow_mode(bundle: dict[str, Any], requested_mode: str | None) -> str:
    if requested_mode is not None:
        return requested_mode
    project = bundle.get("project")
    if isinstance(project, dict):
        workflow = project.get("workflow")
        if isinstance(workflow, dict) and workflow.get("mode") in WORKFLOW_MODES:
            return str(workflow["mode"])
    root = bundle.get("root")
    if isinstance(root, Path) and (root / "direct-brief.md").is_file():
        return "direct"
    return "legacy-governed"


def declared_artifacts(bundle: dict[str, Any], mode: str) -> list[str]:
    if mode == "legacy-governed":
        return [
            "asset-plan",
            "build-receipt",
            "qa-manifest",
            "design-critique",
            "direction-contract",
            "direction-decision",
        ]
    project = bundle.get("project")
    workflow = project.get("workflow") if isinstance(project, dict) else None
    if not isinstance(workflow, dict):
        return []
    return [
        str(item.get("artifact"))
        for item in workflow.get("required_artifacts", [])
        if isinstance(item, dict)
    ]


def required_artifact_errors(
    bundle: dict[str, Any], allow_incomplete: bool, mode: str
) -> list[str]:
    errors: list[str] = []
    if mode != "direct" and bundle["project"] is None:
        errors.append("missing project-contract.json")
    if allow_incomplete:
        return errors
    if mode == "direct":
        return errors

    project = bundle.get("project")
    workflow = project.get("workflow") if isinstance(project, dict) else None
    if isinstance(workflow, dict):
        entries = workflow.get("required_artifacts", [])
        artifact_names = [
            str(item.get("artifact")) for item in entries if isinstance(item, dict)
        ]
        if len(artifact_names) != len(set(artifact_names)):
            errors.append("workflow required_artifacts repeats an artifact")

    required = set(declared_artifacts(bundle, mode))
    file_requirements = {
        "asset-plan": ("asset", "asset-plan.json"),
        "build-receipt": ("build", "build-receipt.json"),
        "qa-manifest": ("qa", "qa-manifest.json"),
        "design-critique": ("critique", "design-critique.json"),
        "correction-receipt": ("correction", "correction-receipt.json"),
        "page-architecture": ("page_architecture", "page-architecture-contract.json"),
        "studio-plan": ("studio_plan", "studio-plan.json"),
        "studio-preview": ("studio_preview", "studio-preview-manifest.json"),
    }
    for artifact, (key, filename) in file_requirements.items():
        if artifact in required and bundle[key] is None:
            errors.append(f"missing {filename}")
    if "visual-iteration" in required and not bundle["visual_iterations"]:
        errors.append("missing visual-iterations/*.json")
    if "direction-contract" in required:
        count = len(bundle["directions"])
        if mode == "legacy-governed":
            if count < 1:
                errors.append("workflow requires at least one Direction Contract")
        elif count < 1:
            errors.append("governed gate requires at least one Direction Contract")
    if "direction-decision" in required and not bundle["decision_path"].is_file():
        errors.append("missing direction-decision.md")
    return errors


def tuple_cell(
    cell: dict[str, Any],
) -> tuple[str, str, str, str, str, str, str, str]:
    return (
        str(cell.get("route")),
        str(cell.get("viewport")),
        str(cell.get("state")),
        str(cell.get("input_mode")),
        str(cell.get("motion_mode")),
        str(cell.get("theme")),
        str(cell.get("locale")),
        str(cell.get("network_profile")),
    )


def asset_record_errors(bundle: dict[str, Any]) -> list[str]:
    """Validate explicit generated-asset links without requiring a project contract."""
    errors: list[str] = []
    briefs = {
        str(item["brief_id"]): item for item in bundle["generation_briefs"]
    }
    receipts = {
        str(item["receipt_id"]): item for item in bundle["generation_receipts"]
    }
    asset = bundle["asset"]
    directions = bundle["directions"]
    direction_by_id = {
        str(item["direction_id"]): item for item in directions
    }
    if asset is not None:
        for record in asset.get("assets", []):
            if not record["integrity"]["synthetic"]:
                continue
            asset_id = str(record["id"])
            if record["role"] == "proof":
                errors.append(f"synthetic asset {asset_id} cannot use the proof role")
            generation = record.get("generation")
            if not isinstance(generation, dict):
                errors.append(f"synthetic asset {asset_id} has no generation record")
                continue
            brief = briefs.get(str(generation.get("brief_id")))
            receipt = receipts.get(str(generation.get("receipt_id")))
            if brief is None or brief.get("asset_id") != asset_id:
                errors.append(
                    f"synthetic asset {asset_id} lacks a matching Generation Brief"
                )
            if receipt is None or receipt.get("asset_id") != asset_id:
                errors.append(
                    f"synthetic asset {asset_id} lacks a matching Generation Receipt"
                )
            elif receipt.get("status") != "approved":
                errors.append(f"synthetic asset {asset_id} uses an unapproved Generation Receipt")
            elif record["production"]["state"] == "ready" and receipt.get("approval_scope") != "production":
                errors.append(f"synthetic asset {asset_id} is production-ready but its receipt is prototype-only")
            elif (record["source"]["location"], record["source"]["sha256"]) not in {
                (output["path"], output["sha256"])
                for output in receipt["outputs"] if output["verdict"] == "approved"
            }:
                errors.append(f"synthetic asset {asset_id} source is not an approved receipt output")
            project = bundle["project"]
            if project is not None:
                policy = project["creative_policy"]["generative_assets"]
                if policy["mode"] == "forbidden":
                    errors.append(f"synthetic asset {asset_id} violates forbidden generation policy")
                if record["role"] not in policy["allowed_roles"]:
                    errors.append(f"synthetic asset {asset_id} role is not allowed by Project Contract")

    return errors


def candidate_asset_errors(
    asset: dict[str, Any], project: dict[str, Any], directions: list[dict[str, Any]]
) -> list[str]:
    """Validate asset feasibility links that exist before a direction is chosen."""
    errors: list[str] = []
    if asset.get("project_id") != project["project_id"]:
        errors.append("Asset Plan project_id mismatch")
    if asset.get("project_revision") != project["revision"]:
        errors.append("Asset Plan project_revision mismatch")
    asset_records = {str(item["id"]): item for item in asset.get("assets", [])}
    if len(asset_records) != len(asset.get("assets", [])):
        errors.append("Asset Plan contains duplicate asset IDs")
    feasibility_records = asset.get("directions", [])
    feasibility_ids = [str(item["direction_id"]) for item in feasibility_records]
    if len(feasibility_ids) != len(set(feasibility_ids)):
        errors.append("Asset Plan contains duplicate direction feasibility")
    direction_ids = {str(item.get("direction_id")) for item in directions}
    if directions and set(feasibility_ids) != direction_ids:
        errors.append(
            "Asset Plan direction feasibility does not cover every Direction Contract"
        )
    for item in directions:
        reference = item.get("asset_feasibility_ref")
        if reference is not None and reference != asset.get("revision"):
            errors.append(
                f"direction {item.get('direction_id')}: Asset Plan revision mismatch"
            )
    for asset_id, record in asset_records.items():
        unknown_directions = sorted(set(record["directions"]) - direction_ids)
        if directions and unknown_directions:
            errors.append(
                f"asset {asset_id} references unknown directions {unknown_directions}"
            )
    return errors


def cross_errors(bundle: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    project = bundle["project"]
    directions = bundle["directions"]
    asset = bundle["asset"]
    build = bundle["build"]
    qa = bundle["qa"]
    critique = bundle["critique"]
    findings = bundle["findings"]
    evidence_sources = bundle["evidence_sources"]
    generation_briefs = bundle["generation_briefs"]
    generation_receipts = bundle["generation_receipts"]
    correction = bundle["correction"]
    learning = bundle["learning"]
    studio_preview = bundle["studio_preview"]

    registry = load_json(REGISTRY)
    packs = {str(item["id"]): item for item in registry["packs"]}
    if len(packs) != len(registry["packs"]):
        errors.append("execution registry contains duplicate pack IDs")
    for pack_id, pack in packs.items():
        status = str(pack.get("status"))
        if status not in PACK_STATUSES:
            errors.append(f"execution pack {pack_id}: unknown status {status}")
        if status not in {"guidance", "eligible-for-plugin"}:
            errors.append(
                f"execution pack {pack_id}: non-admitted capability is bundled"
            )
        if pack.get("automatic_selection") and status not in {
            "guidance",
            "eligible-for-plugin",
        }:
            errors.append(
                f"execution pack {pack_id}: automatic selection exceeds maturity"
            )

    direction_ids = [str(item.get("direction_id")) for item in directions]
    if len(direction_ids) != len(set(direction_ids)):
        errors.append("Direction Contracts contain duplicate direction IDs")
    if studio_preview is not None and len(directions) != 4:
        errors.append(
            "Studio Preview requires exactly four Direction Contracts for its "
            "bundled comparison surface"
        )
    selected = [item for item in directions if item.get("status") == "selected"]
    if len(selected) > 1:
        errors.append("at most one Direction Contract may be selected")
    direction = selected[0] if len(selected) == 1 else None

    project_id = project["project_id"] if project is not None else None
    project_revision = project["revision"] if project is not None else None
    if direction is not None and project is not None:
        understanding_status = project["business_logic"]["understanding_status"]
        if understanding_status not in {"user-provided", "user-confirmed", "deferred"}:
            errors.append(
                "selected direction requires a user-provided, user-confirmed, or "
                "explicitly deferred business logic"
            )
        if (
            understanding_status == "deferred"
            and not project["autonomy"]["enabled"]
        ):
            errors.append(
                "deferred business logic requires an authorized autonomous run"
            )
        if (
            understanding_status == "deferred"
            and project["autonomy"]["enabled"]
            and not project["autonomy"]["allow_business_logic_deferral"]
        ):
            errors.append(
                "autonomy scope does not authorize business-logic deferral"
            )
    if project is not None:
        claim_ids = [
            str(item["id"]) for item in project["content"]["claims"]
        ]
        if len(claim_ids) != len(set(claim_ids)):
            errors.append("Project Contract contains duplicate claim IDs")
        proof_ids = [
            str(item["id"]) for item in project["content"]["proof_inventory"]
        ]
        if len(proof_ids) != len(set(proof_ids)):
            errors.append("Project Contract contains duplicate proof IDs")
        knowledge = load_json(KNOWLEDGE)
        bundled_sources = {
            str(item["id"]): item for item in knowledge.get("sources", [])
        }
        local_sources = {str(item["id"]): item for item in evidence_sources}
        if len(local_sources) != len(evidence_sources):
            errors.append("project Evidence Sources contain duplicate IDs")
        source_records = {**bundled_sources, **local_sources}
        allowed_sources = set(project["references"]["allowed_ids"])
        unresolved_allowed = sorted(allowed_sources - set(source_records))
        if unresolved_allowed:
            errors.append(
                f"Project Contract allowed_ids do not resolve {unresolved_allowed}"
            )
        if allowed_sources & set(bundled_sources):
            if project["references"]["library_revision"] != knowledge["library_revision"]:
                errors.append(
                    "Project Contract library_revision does not match bundled knowledge"
                )
        for source_id, source in local_sources.items():
            if source.get("status") == "blocked" and source_id in allowed_sources:
                errors.append(f"blocked Evidence Source is allowed: {source_id}")
            for evidence in source.get("evidence_files", []):
                try:
                    path = resolve_inside(bundle["root"], evidence["path"])
                except ValueError as exc:
                    errors.append(f"Evidence Source {source_id}: {exc}")
                    continue
                if not path.is_file():
                    errors.append(
                        f"Evidence Source {source_id} file is missing: "
                        f"{evidence['path']}"
                    )
                elif sha256(path) != evidence["sha256"]:
                    errors.append(
                        f"Evidence Source {source_id} hash mismatch: "
                        f"{evidence['path']}"
                    )
    for item in directions:
        if project is not None and item.get("project_id") != project_id:
            errors.append(f"direction {item.get('direction_id')}: project_id mismatch")
        if project is not None and item.get("project_revision") != project_revision:
            errors.append(
                f"direction {item.get('direction_id')}: project_revision mismatch"
            )
        for contribution in item.get("contributions", []) if project is not None else []:
            if contribution.get("source_id") not in allowed_sources:
                errors.append(
                    f"direction {item.get('direction_id')}: unapproved source "
                    f"{contribution.get('source_id')}"
                )
            elif contribution.get("source_id") not in source_records:
                errors.append(
                    f"direction {item.get('direction_id')}: unresolved source "
                    f"{contribution.get('source_id')}"
                )
        prototype = item.get("creative_reasoning", {}).get(
            "visual_prototype", {}
        )
        for evidence in prototype.get("evidence", []):
            try:
                evidence_path = resolve_inside(bundle["root"], evidence["path"])
            except ValueError as exc:
                errors.append(
                    f"direction {item.get('direction_id')} visual prototype: {exc}"
                )
                continue
            if not evidence_path.is_file():
                errors.append(
                    f"direction {item.get('direction_id')} visual prototype "
                    f"is missing: {evidence['path']}"
                )
            elif sha256(evidence_path) != evidence["sha256"]:
                errors.append(
                    f"direction {item.get('direction_id')} visual prototype "
                    f"hash mismatch: {evidence['path']}"
                )

    if asset is not None and (project is None or direction is None):
        errors.extend(asset_record_errors(bundle))
        if project is not None:
            errors.extend(candidate_asset_errors(asset, project, directions))

    direction_id = direction["direction_id"] if direction is not None else None
    direction_revision = direction["revision"] if direction is not None else None
    decision_path: Path = bundle["decision_path"]
    if direction is not None and decision_path.is_file():
        decision = decision_path.read_text(encoding="utf-8")
        if direction_id not in decision or direction_revision not in decision:
            errors.append("direction-decision.md does not identify selected revision")

    required_packs = direction["execution"]["required_packs"] if direction is not None else []
    required_pack_ids = [str(item["id"]) for item in required_packs]
    unknown = sorted(set(required_pack_ids) - set(packs))
    if unknown:
        errors.append(f"selected direction references unknown packs {unknown}")
    if len(required_pack_ids) != len(set(required_pack_ids)):
        errors.append("selected direction repeats an execution pack")
    local_implementations = (direction["execution"].get(
        "project_local_implementations", []
    ) if direction is not None else [])
    local_implementation_ids = [
        str(item["id"]) for item in local_implementations
    ]
    if len(local_implementation_ids) != len(set(local_implementation_ids)):
        errors.append("selected direction repeats a project-local implementation")

    direction_by_id = {
        str(item["direction_id"]): item for item in directions
    }
    brief_by_id = {
        str(item["brief_id"]): item for item in generation_briefs
    }
    if len(brief_by_id) != len(generation_briefs):
        errors.append("Generation Briefs contain duplicate brief IDs")
    receipt_by_id = {
        str(item["receipt_id"]): item for item in generation_receipts
    }
    if len(receipt_by_id) != len(generation_receipts):
        errors.append("Generation Receipts contain duplicate receipt IDs")

    for brief_id, brief in brief_by_id.items():
        if project is not None and brief.get("project_id") != project_id:
            errors.append(f"Generation Brief {brief_id} project_id mismatch")
        if project is not None and brief.get("project_revision") != project_revision:
            errors.append(
                f"Generation Brief {brief_id} project_revision mismatch"
            )
        target_direction = direction_by_id.get(str(brief.get("direction_id")))
        if target_direction is None and directions:
            errors.append(
                f"Generation Brief {brief_id} references unknown direction"
            )
        elif target_direction is not None and brief.get("direction_revision") != target_direction.get("revision"):
            errors.append(
                f"Generation Brief {brief_id} direction_revision mismatch"
            )
        if project is not None:
            generation_mode = project["creative_policy"]["generative_assets"]["mode"]
            authorization = brief.get("authorization", {})
            if generation_mode == "forbidden":
                errors.append(
                    f"Generation Brief {brief_id} violates forbidden generation policy"
                )
            elif authorization.get("policy_mode") != generation_mode:
                errors.append(
                    f"Generation Brief {brief_id} authorization policy mismatch"
                )
            elif (
                generation_mode == "approval-required"
                and authorization.get("decision") != "user-approved"
            ):
                errors.append(
                    f"Generation Brief {brief_id} lacks recorded user approval"
                )
            if (
                brief["generation"].get("mode") == "delegated"
                and not project["creative_policy"]["generation_delegation"]["allowed"]
            ):
                errors.append(
                    f"Generation Brief {brief_id} violates disabled delegation policy"
                )
            preferred_model = project["creative_policy"]["generation_delegation"][
                "preferred_model"
            ]
            if (
                brief["generation"].get("mode") == "delegated"
                and preferred_model
                and brief["generation"].get("agent_model") != preferred_model
                and not brief["generation"].get("profile_exception")
            ):
                errors.append(
                    f"Generation Brief {brief_id} changes the preferred agent "
                    "without a recorded exception"
                )
        for source in brief["prompt_contract"]["source_assets"]:
            try:
                source_path = resolve_inside(bundle["root"], source["path"])
            except ValueError as exc:
                errors.append(f"Generation Brief {brief_id}: {exc}")
                continue
            if not source_path.is_file():
                errors.append(
                    f"Generation Brief {brief_id} source asset is missing: "
                    f"{source['path']}"
                )
            elif sha256(source_path) != source["sha256"]:
                errors.append(
                    f"Generation Brief {brief_id} source hash mismatch: "
                    f"{source['path']}"
                )

    for receipt_id, receipt in receipt_by_id.items():
        brief = brief_by_id.get(str(receipt.get("brief_id")))
        if brief is None:
            errors.append(
                f"Generation Receipt {receipt_id} references unknown brief"
            )
            continue
        if receipt.get("brief_revision") != brief.get("revision"):
            errors.append(
                f"Generation Receipt {receipt_id} brief_revision mismatch"
            )
        if (
            receipt.get("status") == "approved"
            and brief.get("status") != "approved"
        ):
            errors.append(
                f"Generation Receipt {receipt_id} uses an unapproved brief"
            )
        if (
            brief.get("use_case") == "concept-frame"
            and receipt.get("approval_scope") != "prototype"
        ):
            errors.append(
                f"Generation Receipt {receipt_id} for a concept frame must remain "
                "prototype-only"
            )
        for key in (
            "project_id",
            "project_revision",
            "direction_id",
            "direction_revision",
            "asset_id",
        ):
            if receipt.get(key) != brief.get(key):
                errors.append(
                    f"Generation Receipt {receipt_id} {key} mismatch"
                )
        for key in (
            "mode",
            "agent_model",
            "reasoning_effort",
            "image_tool",
        ):
            if receipt.get(key) != brief["generation"].get(key):
                errors.append(
                    f"Generation Receipt {receipt_id} {key} does not match brief"
                )
        generated_at = datetime.fromisoformat(
            receipt["generated_at"].replace("Z", "+00:00")
        )
        approved_at = datetime.fromisoformat(
            brief["authorization"]["approved_at"].replace("Z", "+00:00")
        )
        if generated_at < approved_at:
            errors.append(
                f"Generation Receipt {receipt_id} predates authorization"
            )
        expected_prompt_hash = hashlib.sha256(
            canonical(brief["prompt_contract"]).encode("utf-8")
        ).hexdigest()
        if receipt.get("prompt_sha256") != expected_prompt_hash:
            errors.append(
                f"Generation Receipt {receipt_id} prompt hash mismatch"
            )
        approved_outputs = 0
        for output in receipt.get("outputs", []):
            try:
                output_path = resolve_inside(bundle["root"], output["path"])
            except ValueError as exc:
                errors.append(f"Generation Receipt {receipt_id}: {exc}")
                continue
            if not output_path.is_file():
                errors.append(
                    f"Generation Receipt {receipt_id} output is missing: "
                    f"{output['path']}"
                )
            elif sha256(output_path) != output["sha256"]:
                errors.append(
                    f"Generation Receipt {receipt_id} output hash mismatch: "
                    f"{output['path']}"
                )
            if output.get("verdict") == "approved":
                approved_outputs += 1
        if receipt.get("status") == "approved" and approved_outputs == 0:
            errors.append(
                f"Generation Receipt {receipt_id} has no approved output"
            )

    feasibility: dict[str, Any] | None = None
    if asset is not None and project is not None and direction is not None:
        if asset.get("project_id") != project_id:
            errors.append("Asset Plan project_id mismatch")
        if asset.get("project_revision") != project_revision:
            errors.append("Asset Plan project_revision mismatch")
        if direction.get("asset_feasibility_ref") != asset.get("revision"):
            errors.append("selected Direction Contract does not reference Asset Plan revision")
        asset_records = {
            str(item["id"]): item for item in asset.get("assets", [])
        }
        if len(asset_records) != len(asset.get("assets", [])):
            errors.append("Asset Plan contains duplicate asset IDs")
        proof_inventory_ids = {
            str(item["id"]) for item in project["content"]["proof_inventory"]
        }
        missing_proof_assets = sorted(proof_inventory_ids - set(asset_records))
        if missing_proof_assets:
            errors.append(
                f"Asset Plan misses Project Contract proof {missing_proof_assets}"
            )
        claim_by_id = {
            str(item["id"]): item for item in project["content"]["claims"]
        }
        for claim_id, claim in claim_by_id.items():
            for proof_id in claim["proof_ids"]:
                proof = asset_records.get(proof_id)
                if proof is None:
                    errors.append(
                        f"claim {claim_id} references missing proof asset {proof_id}"
                    )
                    continue
                if claim_id not in proof["integrity"]["claim_ids"]:
                    errors.append(
                        f"proof asset {proof_id} does not bind claim {claim_id}"
                    )
                if (
                    claim["status"] == "supported"
                    and proof["integrity"]["synthetic"] is True
                ):
                    errors.append(
                        f"synthetic proof asset {proof_id} supports a real claim"
                    )

        feasibility_records = asset.get("directions", [])
        feasibility_ids = [
            str(item["direction_id"]) for item in feasibility_records
        ]
        if len(feasibility_ids) != len(set(feasibility_ids)):
            errors.append("Asset Plan contains duplicate direction feasibility")
        if set(feasibility_ids) != set(direction_ids):
            errors.append(
                "Asset Plan direction feasibility does not cover every Direction Contract"
            )
        feasibility = {
            item["direction_id"]: item for item in feasibility_records
        }.get(direction_id)
        for item in directions:
            if item.get("asset_feasibility_ref") != asset.get("revision"):
                errors.append(
                    f"direction {item.get('direction_id')}: "
                    "Asset Plan revision mismatch"
                )
        for asset_id, record in asset_records.items():
            unknown_directions = sorted(
                set(record["directions"]) - set(direction_ids)
            )
            if unknown_directions:
                errors.append(
                    f"asset {asset_id} references unknown directions "
                    f"{unknown_directions}"
                )
            if record["integrity"]["synthetic"] is True:
                if (
                    project["creative_policy"]["generative_assets"]["mode"]
                    == "forbidden"
                ):
                    errors.append(
                        f"synthetic asset {asset_id} violates forbidden "
                        "generation policy"
                    )
                if record["role"] == "proof":
                    errors.append(
                        f"synthetic asset {asset_id} cannot use the proof role"
                    )
                allowed_roles = set(
                    project["creative_policy"]["generative_assets"][
                        "allowed_roles"
                    ]
                )
                if record["role"] not in allowed_roles:
                    errors.append(
                        f"synthetic asset {asset_id} role {record['role']} "
                        "is not allowed by Project Contract"
                    )
                generation = record.get("generation")
                if not isinstance(generation, dict):
                    errors.append(
                        f"synthetic asset {asset_id} has no generation record"
                    )
                    continue
                brief = brief_by_id.get(str(generation.get("brief_id")))
                receipt = receipt_by_id.get(str(generation.get("receipt_id")))
                if brief is None:
                    errors.append(
                        f"synthetic asset {asset_id} references missing "
                        "Generation Brief"
                    )
                elif brief.get("asset_id") != asset_id:
                    errors.append(
                        f"synthetic asset {asset_id} Generation Brief mismatch"
                    )
                if receipt is None:
                    errors.append(
                        f"synthetic asset {asset_id} references missing "
                        "Generation Receipt"
                    )
                elif (
                    receipt.get("asset_id") != asset_id
                    or receipt.get("status") != "approved"
                ):
                    errors.append(
                        f"synthetic asset {asset_id} Generation Receipt "
                        "is not approved for this asset"
                    )
                elif (
                    record["production"]["state"] == "ready"
                    and receipt.get("approval_scope") != "production"
                ):
                    errors.append(
                        f"synthetic asset {asset_id} is production-ready but "
                        "its Generation Receipt is prototype-only"
                    )
                else:
                    approved_outputs = {
                        (str(item["path"]), str(item["sha256"]))
                        for item in receipt["outputs"]
                        if item["verdict"] == "approved"
                    }
                    source_identity = (
                        str(record["source"]["location"]),
                        str(record["source"]["sha256"]),
                    )
                    if source_identity not in approved_outputs:
                        errors.append(
                            f"synthetic asset {asset_id} source is not an "
                            "approved Generation Receipt output"
                        )
        if feasibility is None:
            errors.append("Asset Plan lacks selected direction feasibility")
        elif feasibility.get("status") == "blocked":
            errors.append("selected direction is blocked by Asset Plan")
        elif feasibility.get("status") == "ready":
            if not feasibility.get("primary_proof_ready"):
                errors.append("ready selected direction lacks primary proof")
            if feasibility.get("missing_assets") or feasibility.get("rights_blocks"):
                errors.append("ready selected direction retains asset blockers")
            if not feasibility.get("critical_assets"):
                errors.append("ready selected direction has no critical proof assets")
            if not any(
                asset_records.get(str(asset_id), {}).get("role") == "proof"
                for asset_id in feasibility.get("critical_assets", [])
            ):
                errors.append(
                    "ready selected direction has no critical asset with proof role"
                )
            for asset_id in feasibility.get("critical_assets", []):
                record = asset_records.get(str(asset_id))
                if record is None:
                    errors.append(
                        f"ready selected direction references missing asset {asset_id}"
                    )
                    continue
                if direction_id not in record["directions"]:
                    errors.append(
                        f"critical asset {asset_id} is not assigned to selected direction"
                    )
                rights = record["rights"]
                if rights["status"] not in {"approved", "restricted"}:
                    errors.append(
                        f"critical asset {asset_id} has unapproved rights "
                        f"{rights['status']}"
                    )
                if record["production"]["state"] != "ready":
                    errors.append(f"critical asset {asset_id} is not production-ready")
                if not record["derivatives"]:
                    errors.append(f"critical asset {asset_id} has no derivatives")
                source_location = str(record["source"]["location"])
                if not record["source"].get("sha256"):
                    errors.append(
                        f"critical asset {asset_id} has no source hash"
                    )
                if not urlparse(source_location).scheme:
                    try:
                        source_path = resolve_inside(
                            bundle["root"], source_location
                        )
                    except ValueError as exc:
                        errors.append(f"critical asset {asset_id}: {exc}")
                        continue
                    if not source_path.is_file():
                        errors.append(
                            f"critical asset {asset_id} source is missing: "
                            f"{source_location}"
                        )
                    elif sha256(source_path) != record["source"]["sha256"]:
                        errors.append(
                            f"critical asset {asset_id} source hash mismatch"
                        )
                license_record = rights.get("license_record")
                if (
                    isinstance(license_record, str)
                    and not urlparse(license_record).scheme
                ):
                    try:
                        license_path = resolve_inside(
                            bundle["root"], license_record
                        )
                    except ValueError as exc:
                        errors.append(f"critical asset {asset_id}: {exc}")
                        continue
                    if not license_path.is_file():
                        errors.append(
                            f"critical asset {asset_id} rights record is missing: "
                            f"{license_record}"
                        )
                fallback_id = record["fallback"].get("asset_id")
                if fallback_id == asset_id:
                    errors.append(
                        f"critical asset {asset_id} cannot be its own fallback"
                    )
                if fallback_id and fallback_id not in asset_records:
                    errors.append(
                        f"critical asset {asset_id} fallback {fallback_id} is missing"
                    )

    if build is not None:
        if directions:
            target_direction = direction_by_id.get(str(build.get("direction_id")))
            if target_direction is None:
                errors.append("Build Receipt references an unknown Direction Contract")
            elif build.get("outcome") == "passed" and target_direction.get("status") != "selected":
                errors.append("passed Build Receipt references an unselected Direction Contract")
        expected = {
            "project_id": project_id,
            "project_revision": project_revision,
            "direction_id": direction_id,
            "direction_revision": direction_revision,
            "asset_plan_revision": asset.get("revision") if asset else None,
        }
        for key, value in expected.items():
            if value is not None and build.get(key) != value:
                errors.append(f"Build Receipt {key} mismatch")
        build_pack_ids = [
            str(item["id"]) for item in build["execution_packs"]
        ]
        if len(build_pack_ids) != len(set(build_pack_ids)):
            errors.append("Build Receipt contains duplicate execution packs")
        build_packs = {str(item["id"]): item for item in build["execution_packs"]}
        if direction is not None and set(build_packs) != set(required_pack_ids):
            errors.append("Build Receipt execution packs differ from selected direction")
        build_local_implementations = build.get(
            "project_local_implementations", []
        )
        build_local_ids = [
            str(item["id"]) for item in build_local_implementations
        ]
        if len(build_local_ids) != len(set(build_local_ids)):
            errors.append("Build Receipt repeats a project-local implementation")
        if direction is not None and set(build_local_ids) != set(local_implementation_ids):
            errors.append(
                "Build Receipt project-local implementations differ from "
                "selected direction"
            )
        for pack_id, receipt in build_packs.items():
            known = packs.get(pack_id)
            if known is None:
                errors.append(f"Build Receipt references unknown pack {pack_id}")
                continue
            if receipt.get("status") != known.get("status"):
                errors.append(f"Build Receipt pack {pack_id} status drift")
            status = str(known["status"])
            admission = str(receipt["admission"])
            if status == "guidance" and admission != "baseline":
                errors.append(
                    f"guidance pack {pack_id} must use baseline admission"
                )
            if status == "eligible-for-plugin" and admission == "baseline":
                errors.append(
                    f"executable pack {pack_id} cannot use baseline admission"
                )
            if status == "desk-reviewed" and build.get("outcome") == "passed":
                errors.append(
                    f"desk-reviewed pack {pack_id} cannot appear in a passed build"
                )
            if status == "prototype-verified" and admission == "production":
                errors.append(
                    f"prototype-verified pack {pack_id} needs project-prototype admission"
                )
        if build.get("outcome") == "passed":
            if (
                asset is not None
                and feasibility is not None
                and feasibility.get("status") == "conditional"
                and any(
                    task["due_before"] in {"direction-gate", "execution"}
                    for task in feasibility.get("unresolved_tasks", [])
                )
            ):
                errors.append(
                    "passed Build Receipt retains an unresolved pre-execution "
                    "asset task"
                )
            preview = build["preview"]
            command_ids = [str(item["id"]) for item in build["commands"]]
            if len(command_ids) != len(set(command_ids)):
                errors.append("Build Receipt contains duplicate command IDs")
            output_paths = [str(item["path"]) for item in build["outputs"]]
            if len(output_paths) != len(set(output_paths)):
                errors.append("Build Receipt contains duplicate output paths")
            if preview["mode"] == "server" and not preview["healthy"]:
                errors.append("passed Build Receipt has unhealthy preview")
            if preview["mode"] == "none" and any(
                preview[field] is not None
                for field in ("handle", "health_url", "healthy")
            ):
                errors.append("no-preview Build Receipt retains preview values")
            if any(
                command["outcome"] in {"failed", "blocked"}
                or (
                    command["outcome"] == "passed"
                    and command["exit_code"] != 0
                )
                for command in build["commands"]
            ):
                errors.append("passed Build Receipt contains failed command")
            if any(budget["outcome"] != "passed" for budget in build["budgets"]):
                errors.append("passed Build Receipt contains non-passing budget")
            stop = build["stop_receipt"]
            if stop["attempted"] and (
                stop["stopped"] is not True or not stop["evidence"]
            ):
                errors.append("Build Receipt lacks successful stop evidence")

        adapter = build["adapter"]
        if adapter.get("kind") == "project-local":
            project_root = bundle["root"].parent if bundle["root"].name == ".designpro" else bundle["root"]
            try:
                local_root = resolve_inside(project_root, str(adapter["project_root"]))
            except ValueError as exc:
                errors.append(f"project-local adapter root is invalid: {exc}")
            else:
                if not local_root.is_dir():
                    errors.append("project-local adapter root is not a directory")
        else:
            adapter_root = PLUGIN_ROOT / "adapters" / adapter["id"]
            if not adapter_root.is_dir():
                errors.append(f"Build Receipt references unknown adapter {adapter['id']}")
            elif adapter["id"] == "generic-static":
                project_root = bundle["root"].parent if bundle["root"].name == ".designpro" else bundle["root"]
                manifest_path = bundle["root"] / "adapter-manifest.json"
                if not manifest_path.is_file():
                    errors.append("generic-static build lacks adapter-manifest.json")
                else:
                    try:
                        manifest = load_json(manifest_path)
                        manifest_schema = load_json(
                            adapter_root / "adapter-manifest.schema.json"
                        )
                    except (OSError, json.JSONDecodeError) as exc:
                        errors.append(
                            f"generic-static adapter manifest cannot load: {exc}"
                        )
                    else:
                        errors.extend(
                            f"adapter-manifest: {message}"
                            for message in schema_errors(manifest, manifest_schema)
                        )
                        if manifest.get("adapter_id") != adapter["id"]:
                            errors.append("Build Receipt adapter ID differs from manifest")
                        if manifest.get("revision") != adapter["manifest_revision"]:
                            errors.append(
                                "Build Receipt adapter manifest revision mismatch"
                            )
                        manifest_routes = {
                            str(item["path"]) for item in manifest.get("routes", [])
                        }
                        if project is not None and not set(project["scope"]["routes"]).issubset(manifest_routes):
                            errors.append(
                                "adapter manifest misses Project Contract routes"
                            )
                        if build.get("outcome") == "passed":
                            try:
                                output_path = resolve_inside(
                                    project_root, str(manifest["output_dir"])
                                )
                            except (KeyError, ValueError) as exc:
                                errors.append(
                                    f"generic-static output is invalid: {exc}"
                                )
                            else:
                                if not output_path.is_dir():
                                    errors.append(
                                        "passed generic-static build lacks output directory"
                                    )
                                for route in manifest.get("routes", []):
                                    try:
                                        entry = resolve_inside(
                                            output_path, str(route["entry"])
                                        )
                                    except (KeyError, ValueError) as exc:
                                        errors.append(
                                            f"generic-static route is invalid: {exc}"
                                        )
                                        continue
                                    if not entry.is_file():
                                        errors.append(
                                            "passed generic-static build lacks route entry "
                                            f"{route.get('path')}"
                                        )

    if critique is not None:
        expected = {
            "project_id": project_id,
            "project_revision": project_revision,
            "direction_id": direction_id,
            "direction_revision": direction_revision,
            "asset_plan_revision": asset.get("revision") if asset else None,
            "build_id": build.get("build_id") if build else None,
            "build_revision": build.get("revision") if build else None,
            "source_revision": build.get("source_revision") if build else None,
        }
        for key, value in expected.items():
            if value is not None and critique.get(key) != value:
                errors.append(f"Design Critique {key} mismatch")

        evidence_viewports = {
            str(item["viewport"]) for item in critique["evidence"]
        }
        if evidence_viewports != {"desktop", "mobile"}:
            errors.append(
                "Design Critique requires desktop and mobile rendered evidence"
            )
        reviewed_at = datetime.fromisoformat(
            critique["reviewed_at"].replace("Z", "+00:00")
        )
        for item in critique["evidence"]:
            width = int(item["width_px"])
            if item["viewport"] == "desktop" and width < 1024:
                errors.append(
                    "Design Critique desktop evidence is below 1024 pixels"
                )
            if item["viewport"] == "mobile" and width > 480:
                errors.append(
                    "Design Critique mobile evidence is above 480 pixels"
                )
            captured_at = datetime.fromisoformat(
                item["captured_at"].replace("Z", "+00:00")
            )
            if captured_at > reviewed_at:
                errors.append(
                    "Design Critique uses evidence captured after the review"
                )
            try:
                evidence_path = resolve_inside(bundle["root"], item["path"])
            except ValueError as exc:
                errors.append(f"Design Critique: {exc}")
                continue
            if not evidence_path.is_file():
                errors.append(
                    f"Design Critique evidence is missing: {item['path']}"
                )
            elif sha256(evidence_path) != item["sha256"]:
                errors.append(
                    f"Design Critique evidence hash mismatch: {item['path']}"
                )

        dimension_verdicts = [
            str(item["verdict"])
            for item in critique["dimensions"].values()
        ]
        verdict = critique["verdict"]
        if verdict in {"rework", "blocked"}:
            errors.append(
                f"Design Critique verdict {verdict} blocks completion"
            )
        if verdict == "approved" and any(
            item != "pass" for item in dimension_verdicts
        ):
            errors.append(
                "approved Design Critique contains a non-passing dimension"
            )
        if verdict == "approved-with-corrections":
            if any(item == "rework" for item in dimension_verdicts):
                errors.append(
                    "approved-with-corrections Design Critique contains rework"
                )
            if not critique["finding_ids"]:
                errors.append(
                    "approved-with-corrections Design Critique lacks finding IDs"
                )

    if qa is not None:
        expected = {
            "project_id": project_id,
            "project_revision": project_revision,
            "direction_id": direction_id,
            "direction_revision": direction_revision,
            "asset_plan_revision": asset.get("revision") if asset else None,
            "build_receipt": build.get("build_id") if build else None,
            "build_revision": build.get("revision") if build else None,
        }
        for key, value in expected.items():
            if value is not None and qa.get(key) != value:
                errors.append(f"QA Manifest {key} mismatch")
        if build is not None:
            qa_adapter = qa["adapter"]
            build_adapter = build["adapter"]
            if qa_adapter.get("kind") == "project-local" or build_adapter.get("kind") == "project-local":
                if qa_adapter.get("kind") != build_adapter.get("kind"):
                    errors.append("QA Manifest adapter kind mismatch")
                else:
                    for key in ("project_root", "health_url"):
                        if qa_adapter.get(key) != build_adapter.get(key):
                            errors.append(f"QA Manifest adapter {key} mismatch")
            else:
                for key in ("id", "version", "manifest_revision"):
                    if qa_adapter.get(key) != build_adapter.get(key):
                        errors.append(f"QA Manifest adapter {key} mismatch")

        mandatory_lanes = {
            "build",
            "semantic",
            "accessibility",
            "responsive",
            "visual-direction",
            "asset-integrity",
            "performance",
        }
        missing_lanes = sorted(
            mandatory_lanes - set(qa["required_lanes"])
        )
        if missing_lanes:
            errors.append(
                f"QA Manifest misses mandatory lanes {missing_lanes}"
            )

        project_routes = set(project["scope"]["routes"]) if project is not None else set()
        route_ids = [str(item["path"]) for item in qa["routes"]]
        if len(route_ids) != len(set(route_ids)):
            errors.append("QA Manifest contains duplicate routes")
        qa_routes = {str(item["path"]): item for item in qa["routes"]}
        missing_routes = sorted(project_routes - set(qa_routes))
        if missing_routes:
            errors.append(f"QA Manifest misses project routes {missing_routes}")

        viewport_ids = [str(item["id"]) for item in qa["viewports"]]
        if len(viewport_ids) != len(set(viewport_ids)):
            errors.append("QA Manifest contains duplicate viewport IDs")
        qa_widths = {int(item["width"]) for item in qa["viewports"]}
        required_widths = set(direction["verification"]["required_viewports"]) if direction is not None else set()
        if not required_widths.issubset(qa_widths):
            errors.append("QA Manifest misses Direction Contract viewports")

        required_states = set(direction["verification"]["required_states"]) if direction is not None else set()
        for route in qa["routes"]:
            if not required_states.issubset(set(route["required_states"])):
                errors.append(
                    f"QA route {route['path']} misses Direction Contract states"
                )

        expected_cells = {
            (
                route["path"],
                viewport["id"],
                state,
                input_mode,
                motion_mode,
                theme,
                locale,
                network,
            )
            for route in qa["routes"]
            for (
                viewport,
                state,
                input_mode,
                motion_mode,
                theme,
                locale,
                network,
            ) in product(
                qa["viewports"],
                route["required_states"],
                qa["input_modes"],
                qa["motion_modes"],
                qa["themes"],
                qa["locales"],
                qa["network_profiles"],
            )
        }
        actual_cells = [tuple_cell(cell) for cell in qa["cells"]]
        actual_set = set(actual_cells)
        if len(actual_cells) != len(actual_set):
            errors.append("QA Manifest contains duplicate cells")
        missing_cells = sorted(expected_cells - actual_set)
        extra_cells = sorted(actual_set - expected_cells)
        if missing_cells:
            errors.append(f"QA Manifest misses {len(missing_cells)} required cells")
        if extra_cells:
            errors.append(f"QA Manifest contains {len(extra_cells)} undeclared cells")
        required_lanes = set(qa["required_lanes"])
        for cell in qa["cells"]:
            missing_lanes = sorted(required_lanes - set(cell["lanes"]))
            if missing_lanes:
                errors.append(
                    f"QA cell {tuple_cell(cell)} misses required lanes {missing_lanes}"
                )

        artifact_by_path = {
            str(item["path"]): item for item in qa["artifacts"]
        }
        if len(artifact_by_path) != len(qa["artifacts"]):
            errors.append("QA Manifest contains duplicate artifact paths")
        for relative, artifact in artifact_by_path.items():
            try:
                evidence_path = resolve_inside(bundle["root"], relative)
            except ValueError as exc:
                errors.append(f"QA artifact: {exc}")
                continue
            if not evidence_path.is_file():
                errors.append(f"QA evidence file is missing: {relative}")
            elif sha256(evidence_path) != artifact["sha256"]:
                errors.append(f"QA evidence hash mismatch: {relative}")
        for command in qa["commands"]:
            unknown_refs = sorted(
                set(command["artifact_refs"]) - set(artifact_by_path)
            )
            if unknown_refs:
                errors.append(
                    f"QA command {command['id']} has unknown artifacts {unknown_refs}"
                )
        for cell in qa["cells"]:
            unknown_refs = sorted(set(cell["evidence"]) - set(artifact_by_path))
            if unknown_refs:
                errors.append(
                    f"QA cell {tuple_cell(cell)} has unknown evidence {unknown_refs}"
                )
        if qa.get("outcome") == "passed" and any(
            cell["status"] in {"failed", "blocked"} for cell in qa["cells"]
        ):
            errors.append("passed QA Manifest contains failed or blocked cells")
        if qa.get("outcome") == "passed" and any(
            item["outcome"] != "passed" for item in qa["commands"]
        ):
            errors.append("passed QA Manifest contains non-passing commands")
        command_ids = [str(item["id"]) for item in qa["commands"]]
        if len(command_ids) != len(set(command_ids)):
            errors.append("QA Manifest contains duplicate command IDs")
        if qa.get("outcome") == "passed" and any(
            item["exit_code"] != 0 for item in qa["commands"]
        ):
            errors.append("passed QA Manifest contains nonzero command exit")
        if qa.get("outcome") == "passed" and any(
            item["outcome"] != "passed" for item in qa["budgets"]
        ):
            errors.append("passed QA Manifest contains non-passing budgets")
        if qa.get("outcome") == "passed" and qa["blocked_evidence"]:
            errors.append("passed QA Manifest retains blocked evidence")
        if (
            qa.get("outcome") == "passed"
            and asset is not None
            and feasibility is not None
            and feasibility.get("status") == "conditional"
            and any(
                task["due_before"] in {"direction-gate", "execution", "qa"}
                for task in feasibility.get("unresolved_tasks", [])
            )
        ):
            errors.append(
                "passed QA Manifest retains an unresolved pre-QA asset task"
            )

        finding_ids = [str(item["finding_id"]) for item in findings]
        if len(finding_ids) != len(set(finding_ids)):
            errors.append("Finding artifacts contain duplicate IDs")
        finding_by_id = {str(item["finding_id"]): item for item in findings}
        if set(qa["finding_ids"]) != set(finding_by_id):
            errors.append("QA finding_ids differ from Finding artifacts")
        for finding_id, finding in finding_by_id.items():
            if finding.get("run_id") != qa.get("run_id"):
                errors.append(f"Finding {finding_id} run_id mismatch")
            if tuple_cell(finding["cell"]) not in actual_set:
                errors.append(f"Finding {finding_id} references undeclared QA cell")
            for field in ("affected_cells", "retest_scope"):
                for cell in finding[field]:
                    if tuple_cell(cell) not in actual_set:
                        errors.append(
                            f"Finding {finding_id} {field} references "
                            "undeclared QA cell"
                        )
            for evidence in finding["evidence"]:
                if evidence["artifact"] not in artifact_by_path:
                    errors.append(
                        f"Finding {finding_id} references unknown evidence "
                        f"{evidence['artifact']}"
                    )
        resolved_statuses = {"accepted", "fixed", "verified", "rejected"}
        if qa.get("outcome") == "passed" and any(
            item["severity"] in {"critical", "high"}
            and item["status"] not in resolved_statuses
            for item in findings
        ):
            errors.append("passed QA Manifest retains open Critical/High findings")

    finding_by_id = {str(item["finding_id"]): item for item in findings}
    if critique is not None:
        critique_findings = set(critique["finding_ids"])
        unknown_critique_findings = sorted(
            critique_findings - set(finding_by_id)
        )
        if unknown_critique_findings:
            errors.append(
                "Design Critique references unknown findings "
                f"{unknown_critique_findings}"
            )
        if (
            critique["verdict"] == "approved-with-corrections"
            and any(
                finding_by_id[finding_id]["status"]
                not in {"accepted", "fixed", "verified"}
                for finding_id in critique_findings
                if finding_id in finding_by_id
            )
        ):
            errors.append(
                "Design Critique corrections are not resolved"
            )
    verified_findings = {
        finding_id
        for finding_id, finding in finding_by_id.items()
        if finding.get("status") in {"fixed", "verified"}
    }
    mode = bundle.get("validation_mode", workflow_mode(bundle, None))
    if verified_findings and correction is None and mode == "legacy-governed":
        errors.append(
            "fixed or verified findings require a Correction Receipt"
        )
    if correction is not None:
        expected = {
            "project_id": project_id,
            "project_revision": project_revision,
            "direction_id": direction_id,
            "direction_revision": direction_revision,
            "asset_plan_revision": asset.get("revision") if asset else None,
            "corrected_build_id": build.get("build_id") if build else None,
            "corrected_build_revision": build.get("revision") if build else None,
            "corrected_source_revision": (
                build.get("source_revision") if build else None
            ),
            "verified_qa_run_id": qa.get("run_id") if qa else None,
        }
        for key, value in expected.items():
            if value is not None and correction.get(key) != value:
                errors.append(f"Correction Receipt {key} mismatch")
        for finding_id in correction["fixed_findings"]:
            finding = finding_by_id.get(finding_id)
            if finding is None:
                errors.append(f"Correction Receipt references unknown {finding_id}")
            elif finding.get("status") not in {"fixed", "verified"}:
                errors.append(
                    f"Correction Receipt references unverified fix {finding_id}"
                )
        if (
            correction["fixed_findings"]
            and correction["source_build_id"] is not None
            and correction["source_build_id"] == correction["corrected_build_id"]
        ):
            errors.append(
                "Correction Receipt fixed findings without a new corrected build"
            )
        if qa is not None:
            qa_cells = {tuple_cell(cell) for cell in qa["cells"]}
            for cell in correction["retest_cells"]:
                if tuple_cell(cell) not in qa_cells:
                    errors.append("Correction Receipt retest cell is absent from QA")
            qa_artifacts = {str(item["path"]) for item in qa["artifacts"]}
            unknown_evidence = sorted(
                set(correction["verification_evidence"]) - qa_artifacts
            )
            if unknown_evidence:
                errors.append(
                    "Correction Receipt references unknown verification evidence "
                    f"{unknown_evidence}"
                )
            implemented_at = datetime.fromisoformat(
                correction["implemented_at"].replace("Z", "+00:00")
            )
            qa_artifact_by_path = {
                str(item["path"]): item for item in qa["artifacts"]
            }
            for relative in correction["verification_evidence"]:
                artifact = qa_artifact_by_path.get(relative)
                if artifact is None:
                    continue
                captured_at = datetime.fromisoformat(
                    artifact["captured_at"].replace("Z", "+00:00")
                )
                if captured_at < implemented_at:
                    errors.append(
                        "Correction Receipt uses evidence captured before "
                        "implementation"
                    )

    if learning is not None:
        unknown_findings = sorted(
            set(learning["source_findings"]) - set(finding_by_id)
        )
        if unknown_findings:
            errors.append(
                f"Learning Proposal references unknown findings {unknown_findings}"
            )

    return errors


def validate(
    path: Path,
    *,
    allow_incomplete: bool = False,
    mode: str | None = None,
) -> list[str]:
    errors: list[str] = []
    if mode is not None and mode not in WORKFLOW_MODES:
        return [f"unknown workflow mode: {mode}"]
    root = locate_root(path)
    if not root.is_dir():
        return [f"artifact path is not a directory: {root}"]
    bundle = collect_bundle(root, errors)
    project = bundle.get("project")
    declared_workflow = project.get("workflow") if isinstance(project, dict) else None
    if (
        mode is not None
        and isinstance(declared_workflow, dict)
        and declared_workflow.get("mode") not in {None, mode}
    ):
        return [
            "CLI mode conflicts with the declared workflow; "
            "update the project profile explicitly"
        ]
    active_mode = workflow_mode(bundle, mode)
    bundle["validation_mode"] = active_mode
    errors.extend(required_artifact_errors(bundle, allow_incomplete, active_mode))
    schema_error_start = len(errors)
    validate_schemas(bundle, errors)
    if len(errors) > schema_error_start:
        return errors
    studio_plan = bundle.get("studio_plan")
    if studio_plan is not None:
        exploration = studio_plan["direction_exploration"]
        if exploration["candidate_count"] != len(exploration["candidates"]):
            errors.append("Studio Plan candidate_count differs from candidates")
    errors.extend(cross_errors(bundle))
    return errors


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate DesignPro+ artifacts and cross-artifact invariants."
    )
    parser.add_argument(
        "path",
        type=Path,
        help="Project root containing .designpro/ or the .designpro directory itself.",
    )
    parser.add_argument(
        "--mode",
        choices=sorted(WORKFLOW_MODES),
        help="Supply the workflow profile when absent; a declared profile must match.",
    )
    parser.add_argument(
        "--allow-incomplete",
        action="store_true",
        help="Validate artifacts produced so far without requiring the full workflow.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    errors = validate(
        args.path, allow_incomplete=args.allow_incomplete, mode=args.mode
    )
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    active_mode = workflow_mode(collect_bundle(locate_root(args.path), []), args.mode)
    if active_mode == "direct":
        print(
            "OK: Direct workflow consistency checked; no rendered QA result is "
            "claimed unless a QA Manifest was supplied."
        )
    else:
        print(f"OK: DesignPro+ artifacts valid at {locate_root(args.path)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
