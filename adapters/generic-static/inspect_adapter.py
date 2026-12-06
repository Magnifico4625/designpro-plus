#!/usr/bin/env python3
"""Inspect a generic static adapter manifest without executing project code."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import unquote, urlsplit


PLUGIN_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PLUGIN_ROOT / "scripts"))

from validate_artifacts import schema_errors  # noqa: E402


SCHEMA = Path(__file__).with_name("adapter-manifest.schema.json")
ASSET_PATTERN = re.compile(
    r"""(?:src|href)\s*=\s*["']([^"'<>]+)["']""",
    re.IGNORECASE,
)


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def resolve_inside(project: Path, relative: str) -> Path:
    base = project.resolve()
    resolved = (base / relative).resolve()
    if resolved != base and base not in resolved.parents:
        raise ValueError(f"path escapes project root: {relative}")
    return resolved


def local_reference_path(
    entry: Path, output_root: Path, raw: str
) -> Path | None:
    parsed = urlsplit(raw)
    if parsed.scheme or parsed.netloc or raw.startswith(("#", "data:", "mailto:", "tel:")):
        return None
    path = unquote(parsed.path)
    if not path:
        return None
    if path.startswith("/"):
        return (output_root / path.lstrip("/")).resolve()
    return (entry.parent / path).resolve()


def inspect_html(entry: Path, output_root: Path) -> dict[str, Any]:
    text = entry.read_text(encoding="utf-8", errors="replace")
    lowered = text.casefold()
    missing_assets: list[str] = []
    for raw in ASSET_PATTERN.findall(text):
        candidate = local_reference_path(entry, output_root, raw)
        if candidate is None:
            continue
        if candidate != output_root and output_root not in candidate.parents:
            missing_assets.append(f"outside-output:{raw}")
        elif not candidate.exists():
            missing_assets.append(raw)
    return {
        "doctype": bool(re.search(r"<!doctype\s+html", text, re.IGNORECASE)),
        "document_language": bool(
            re.search(r"<html\b[^>]*\blang\s*=", text, re.IGNORECASE)
        ),
        "title": "<title" in lowered and "</title>" in lowered,
        "main_landmark": bool(re.search(r"<main(?:\s|>)", text, re.IGNORECASE)),
        "h1": bool(re.search(r"<h1(?:\s|>)", text, re.IGNORECASE)),
        "missing_local_assets": sorted(set(missing_assets)),
    }


def inspect_project(
    project: Path,
    *,
    manifest_relative: str = ".designpro/adapter-manifest.json",
    require_output: bool = False,
) -> dict[str, Any]:
    project = project.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    try:
        manifest_path = resolve_inside(project, manifest_relative)
    except ValueError as exc:
        return {"status": "failed", "errors": [str(exc)], "warnings": []}
    if not manifest_path.is_file():
        return {
            "status": "failed",
            "errors": [f"missing adapter manifest: {manifest_path}"],
            "warnings": [],
        }
    try:
        manifest = load_json(manifest_path)
        schema = load_json(SCHEMA)
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "failed", "errors": [str(exc)], "warnings": []}
    if not isinstance(manifest, dict):
        return {
            "status": "failed",
            "errors": ["adapter manifest root must be an object"],
            "warnings": [],
        }
    errors.extend(schema_errors(manifest, schema))
    if errors:
        return {"status": "failed", "errors": errors, "warnings": []}

    try:
        source_root = resolve_inside(project, manifest["source_dir"])
        output_root = resolve_inside(project, manifest["output_dir"])
        collect_paths = [
            str(resolve_inside(project, item).relative_to(project)).replace("\\", "/")
            for item in manifest["collect"]
        ]
    except ValueError as exc:
        return {"status": "failed", "errors": [str(exc)], "warnings": []}

    if not source_root.exists():
        warnings.append(f"source_dir does not exist: {manifest['source_dir']}")

    route_inventory: list[dict[str, Any]] = []
    output_exists = output_root.is_dir()
    if not output_exists:
        message = f"output_dir does not exist: {manifest['output_dir']}"
        if require_output:
            errors.append(message)
        else:
            warnings.append(message)
    for route in manifest["routes"]:
        try:
            entry = resolve_inside(output_root, route["entry"])
        except ValueError as exc:
            errors.append(str(exc))
            continue
        record: dict[str, Any] = {
            "path": route["path"],
            "entry": route["entry"],
            "exists": entry.is_file(),
            "inspection": None,
        }
        if output_exists and not entry.is_file():
            errors.append(f"route {route['path']} entry is missing: {route['entry']}")
        elif entry.is_file():
            record["inspection"] = inspect_html(entry, output_root)
            failed_checks = [
                name
                for name in ("doctype", "document_language", "title", "main_landmark", "h1")
                if not record["inspection"][name]
            ]
            if failed_checks:
                warnings.append(
                    f"route {route['path']} lacks baseline checks {failed_checks}"
                )
            if record["inspection"]["missing_local_assets"]:
                errors.append(
                    f"route {route['path']} has unresolved local assets "
                    f"{record['inspection']['missing_local_assets']}"
                )
        route_inventory.append(record)

    return {
        "status": "failed" if errors else ("ready" if output_exists else "planned"),
        "adapter_id": manifest["adapter_id"],
        "revision": manifest["revision"],
        "mode": manifest["mode"],
        "project_root": str(project),
        "manifest": str(manifest_path.relative_to(project)).replace("\\", "/"),
        "commands": manifest["commands"],
        "collect": collect_paths,
        "routes": route_inventory,
        "errors": errors,
        "warnings": warnings,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Inspect a DesignPro+ generic static adapter manifest."
    )
    parser.add_argument("project", type=Path)
    parser.add_argument(
        "--manifest",
        default=".designpro/adapter-manifest.json",
        help="Project-relative manifest path.",
    )
    parser.add_argument(
        "--require-output",
        action="store_true",
        help="Fail when the declared output or route entries do not exist.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    report = inspect_project(
        args.project,
        manifest_relative=args.manifest,
        require_output=args.require_output,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["status"] == "failed" else 0


if __name__ == "__main__":
    raise SystemExit(main())
