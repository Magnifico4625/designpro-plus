#!/usr/bin/env python3
"""Validate bundled shader catalog identity, hashes, and portable source metadata."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path, PurePosixPath, PureWindowsPath

ROOT = Path(__file__).resolve().parents[1]
SHADER_DIR = Path("knowledge") / "external" / "shaders"
EXPECTED_SOURCE_PREFIX = "https://github.com/shader-effects-inc/shaders/tree/"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def is_sha256(value: object) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def portable_source_path(value: object) -> bool:
    if not isinstance(value, str) or not value or "\\" in value:
        return False
    posix = PurePosixPath(value)
    windows = PureWindowsPath(value)
    return (
        not posix.is_absolute()
        and not windows.is_absolute()
        and not windows.drive
        and ".." not in posix.parts
        and ".git" not in posix.parts
        and len(posix.parts) >= 2
    )


def validate(root: Path = ROOT) -> list[str]:
    root = root.resolve()
    shader_root = root / SHADER_DIR
    catalog_path = shader_root / "catalog.json"
    license_path = shader_root / "LICENSE"
    provenance_path = shader_root / "provenance.json"
    errors: list[str] = []
    try:
        catalog_bytes = catalog_path.read_bytes()
        license_bytes = license_path.read_bytes()
        provenance = json.loads(provenance_path.read_text(encoding="utf-8-sig"))
        catalog = json.loads(catalog_bytes.decode("utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        return [f"shader catalog: cannot read bundled metadata: {exc}"]

    if provenance.get("catalog_sha256") != sha256(catalog_bytes):
        errors.append("catalog SHA-256 mismatch")
    if provenance.get("license_sha256") != sha256(license_bytes):
        errors.append("license SHA-256 mismatch")
    for key in ("catalog_sha256", "license_sha256", "archive_sha256"):
        if not is_sha256(provenance.get(key)):
            errors.append(f"invalid provenance {key}")
    revision = provenance.get("revision")
    if not isinstance(revision, str) or re.fullmatch(r"[0-9a-f]{40}", revision) is None:
        errors.append("invalid pinned Git revision")
    elif provenance.get("source") != EXPECTED_SOURCE_PREFIX + revision:
        errors.append("source must point to the pinned upstream GitHub revision")
    if catalog.get("revision") != revision:
        errors.append("catalog revision differs from provenance")
    if catalog.get("source") != "https://github.com/shader-effects-inc/shaders":
        errors.append("catalog source identity mismatch")
    if catalog.get("captured_at") != provenance.get("date"):
        errors.append("catalog capture date differs from provenance")
    if provenance.get("evidence_status") != "external_unverified":
        errors.append("provenance evidence_status must remain external_unverified")
    if not isinstance(provenance.get("version"), str) or not provenance["version"]:
        errors.append("missing upstream version")
    try:
        date.fromisoformat(provenance.get("date", ""))
    except (TypeError, ValueError):
        errors.append("invalid provenance date")

    components = catalog.get("components")
    if not isinstance(components, list):
        return errors + ["catalog components must be a list"]
    if provenance.get("component_count") != len(components) or catalog.get("component_count") != len(components):
        errors.append("component count does not match provenance/catalog")
    names = [item.get("name") for item in components if isinstance(item, dict)]
    if len(names) != len(components):
        errors.append("catalog contains a malformed component record")
    if len(names) != len(set(names)) or len({name.casefold() for name in names if isinstance(name, str)}) != len(names):
        errors.append("duplicate component names")
    for item in components:
        if not isinstance(item, dict):
            continue
        name = item.get("name")
        source_path = item.get("source_path")
        if not portable_source_path(source_path):
            errors.append(f"{name}: source_path is not portable and relative")
        elif not source_path.startswith("packages/core/src/shaders/") or not source_path.endswith("/index.ts"):
            errors.append(f"{name}: source_path is outside the pinned component source layout")
        elif isinstance(name, str) and PurePosixPath(source_path).parts[-2] != name:
            errors.append(f"{name}: source_path component directory mismatch")
        if not is_sha256(item.get("source_sha256")):
            errors.append(f"{name}: invalid source SHA-256")
        if not isinstance(item.get("component_props_names"), list) or not all(isinstance(prop, str) for prop in item["component_props_names"]):
            errors.append(f"{name}: component_props_names must be literal-name strings")
        if item.get("evidence_status") != "external_unverified":
            errors.append(f"{name}: evidence must remain external_unverified")
        if not isinstance(item.get("docs_url"), str) or not item["docs_url"].startswith("https://shaders.com/docs/components/"):
            errors.append(f"{name}: missing official component docs URL")
    return errors


if __name__ == "__main__":
    findings = validate()
    for finding in findings:
        print(f"ERROR: {finding}", file=sys.stderr)
    if not findings:
        print("OK: portable external shader catalog provenance and integrity")
    raise SystemExit(bool(findings))
