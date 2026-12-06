#!/usr/bin/env python3
"""Validate the installed Cinematic Scroll Director package and project plans."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any


MIN_JSONSCHEMA = (4, 18, 0)
MAX_JSONSCHEMA_MAJOR = 5

REQUIRED_PRESETS = {
    "cinematic-fade",
    "depth-parallax",
    "camera-push-in",
    "camera-pull-back",
    "slow-pan",
    "masked-reveal",
    "clip-reveal",
    "foreground-crossing",
    "background-drift",
    "focus-shift",
    "blur-to-sharp",
    "light-sweep",
    "text-line-reveal",
    "word-stagger",
    "scene-crossfade",
    "scale-transition",
    "darkness-to-light",
    "atmospheric-particles",
    "pinned-scene",
    "scroll-scrubbed-progress",
}

REQUIRED_PROFILES = {"conservative", "balanced", "showcase"}

REQUIRED_BUDGET_DIMENSIONS = {
    "initial_media",
    "total_media",
    "preload_resources",
    "image_resolution",
    "concurrent_layers",
    "active_filters",
    "will_change",
    "pinned_sections",
    "scroll_distance",
    "main_thread",
    "react_renders",
    "gpu_memory",
    "mobile_memory",
    "lcp",
    "cls",
    "inp",
    "frame_pacing",
}

EXPECTED_BUDGET_UNITS = {
    "initial_media": "percent-of-LCP-time-budget",
    "total_media": "MB-transferred-per-cinematic-experience",
    "preload_resources": "resources",
    "image_resolution": "megapixels-per-raster-layer",
    "concurrent_layers": "active-visual-layers",
    "active_filters": "large-live-filter-layers",
    "will_change": "simultaneous-elements",
    "pinned_sections": "sections-per-page",
    "scroll_distance": "viewport-heights-per-pin",
    "main_thread": "ms-long-task-threshold",
    "react_renders": "component-renders-per-animation-frame",
    "gpu_memory": "MB-estimated-active-raster-memory",
    "mobile_memory": "MB-estimated-active-scene-memory",
    "lcp": "ms-p75",
    "cls": "score-p75",
    "inp": "ms-p75",
    "frame_pacing": "ms-target-at-60Hz",
}

REQUIRED_DESIGN_QA = {
    "design-story-comprehension",
    "design-emotional-arc",
    "design-visual-language",
    "design-subject-continuity",
    "design-motion-meaning",
    "design-motion-competition",
    "design-text-readability",
    "design-cta-visibility",
    "design-reverse-scroll",
    "design-visual-stability",
    "design-pattern-variety",
    "design-not-library-demo",
    "design-premium-coherence",
    "design-originality",
}

REQUIRED_TECH_QA = {
    "tech-desktop",
    "tech-tablet",
    "tech-mobile",
    "tech-touch",
    "tech-wheel",
    "tech-trackpad",
    "tech-resize",
    "tech-orientation",
    "tech-slow-network",
    "tech-disabled-animation",
    "tech-reduced-motion",
    "tech-console-errors",
    "tech-hydration",
    "tech-listener-cleanup",
    "tech-timeline-cleanup",
    "tech-memory-leaks",
    "tech-repeated-navigation",
    "tech-routing-architecture",
    "tech-reverse-scroll",
    "tech-keyboard-focus",
    "tech-semantic-order",
    "tech-no-js-route",
    "tech-performance-profile",
    "tech-core-web-vitals",
}

ALLOWED_QA = {
    "specified",
    "requires-browser",
    "blocked",
    "not-applicable",
    "measured",
}


class DependencyError(RuntimeError):
    """Raised when the deterministic validator dependency is unavailable."""


def _version_tuple(raw: str) -> tuple[int, int, int]:
    parts = [int(item) for item in re.findall(r"\d+", raw)[:3]]
    return tuple((parts + [0, 0, 0])[:3])  # type: ignore[return-value]


def _load_jsonschema():
    try:
        raw_version = version("jsonschema")
    except PackageNotFoundError as exc:
        raise DependencyError(
            "jsonschema>=4.18,<5 is required; install requirements-dev.txt"
        ) from exc

    parsed = _version_tuple(raw_version)
    if parsed < MIN_JSONSCHEMA or parsed[0] >= MAX_JSONSCHEMA_MAJOR:
        raise DependencyError(
            f"jsonschema>=4.18,<5 is required; found {raw_version}"
        )

    from jsonschema import Draft202012Validator

    return Draft202012Validator


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def copy_validation_surface(source: Path, target: Path) -> None:
    """Copy a package for mutation-based unit tests."""

    shutil.copytree(
        source,
        target,
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )


def _schema_errors(
    validator_class: Any, schema_path: Path, instance_path: Path
) -> list[str]:
    errors: list[str] = []
    try:
        schema = load_json(schema_path)
        instance = load_json(instance_path)
        validator_class.check_schema(schema)
    except (OSError, json.JSONDecodeError, Exception) as exc:
        return [f"{instance_path.name}: cannot load or validate schema: {exc}"]

    validator = validator_class(schema)
    for error in sorted(validator.iter_errors(instance), key=lambda item: list(item.path)):
        location = ".".join(str(part) for part in error.absolute_path) or "$"
        errors.append(f"{instance_path.name}:{location}: {error.message}")
    return errors


def _duplicates(values: list[str]) -> set[str]:
    seen: set[str] = set()
    duplicates: set[str] = set()
    for value in values:
        if value in seen:
            duplicates.add(value)
        seen.add(value)
    return duplicates


def _validate_motion_catalog(root: Path, data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    range_policy = data.get("range_policy")
    if range_policy != {
        "authority": "internal-policy",
        "provenance": "stage19-calibration-required",
        "maturity": "provisional-stage19",
    }:
        errors.append(
            "motion range policy must be internal-policy/provisional-stage19"
        )
    presets = data.get("presets", [])
    ids = [item.get("id") for item in presets if isinstance(item.get("id"), str)]
    for duplicate in sorted(_duplicates(ids)):
        errors.append(f"duplicate motion preset id: {duplicate}")
    for missing in sorted(REQUIRED_PRESETS - set(ids)):
        errors.append(f"missing required motion preset: {missing}")
    for preset in presets:
        if not isinstance(preset, dict):
            continue
        for key in (
            "purpose",
            "duration",
            "scroll_distance",
            "easing",
            "desktop",
            "mobile",
            "reduced_motion",
            "performance_cost",
            "contraindications",
        ):
            if key not in preset:
                errors.append(
                    f"motion preset {preset.get('id', '<unknown>')} missing field: {key}"
                )
        for range_key in ("duration", "scroll_distance"):
            value = preset.get(range_key)
            if (
                isinstance(value, dict)
                and isinstance(value.get("min"), (int, float))
                and isinstance(value.get("max"), (int, float))
                and value["min"] > value["max"]
            ):
                errors.append(
                    f"motion range min exceeds max: "
                    f"{preset.get('id', '<unknown>')}.{range_key}"
                )
            expected_unit = (
                "seconds" if range_key == "duration" else "viewport-heights"
            )
            if isinstance(value, dict) and value.get("unit") != expected_unit:
                errors.append(
                    f"{range_key} unit must be {expected_unit}: "
                    f"{preset.get('id', '<unknown>')}"
                )
    return errors


def _validate_performance_catalog(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    profiles = data.get("profiles", [])
    ids = [item.get("id") for item in profiles if isinstance(item.get("id"), str)]
    for duplicate in sorted(_duplicates(ids)):
        errors.append(f"duplicate performance profile id: {duplicate}")
    for missing in sorted(REQUIRED_PROFILES - set(ids)):
        errors.append(f"missing performance profile: {missing}")

    for profile in profiles:
        if not isinstance(profile, dict):
            continue
        budgets = profile.get("budgets", {})
        if not isinstance(budgets, dict):
            continue
        for missing in sorted(REQUIRED_BUDGET_DIMENSIONS - set(budgets)):
            errors.append(
                f"missing budget dimension in {profile.get('id', '<unknown>')}: {missing}"
            )
        for budget_id, budget in budgets.items():
            if not isinstance(budget, dict):
                continue
            if not isinstance(budget.get("value"), (int, float)) or isinstance(
                budget.get("value"), bool
            ):
                errors.append(
                    f"budget value must be numeric: "
                    f"{profile.get('id', '<unknown>')}.{budget_id}"
                )
            elif budget["value"] < 0:
                errors.append(
                    f"budget value must be nonnegative: "
                    f"{profile.get('id', '<unknown>')}.{budget_id}"
                )
            expected_unit = EXPECTED_BUDGET_UNITS.get(budget_id)
            if expected_unit is not None and budget.get("unit") != expected_unit:
                errors.append(
                    f"budget unit mismatch: "
                    f"{profile.get('id', '<unknown>')}.{budget_id} "
                    f"expected {expected_unit}"
                )
            if not budget.get("provenance") or not budget.get("maturity"):
                errors.append(
                    f"budget provenance or maturity missing: "
                    f"{profile.get('id', '<unknown>')}.{budget_id}"
                )
            if budget.get("authority") == "external-threshold":
                if not str(budget.get("provenance", "")).startswith(
                    ("https://", "http://")
                ):
                    errors.append(
                        f"external budget provenance must be URL: "
                        f"{profile.get('id')}.{budget_id}"
                    )
                if budget.get("maturity") != "published-external":
                    errors.append(
                        f"external budget maturity must be published-external: "
                        f"{profile.get('id')}.{budget_id}"
                    )
            elif budget.get("maturity") != "provisional-stage19":
                errors.append(
                    f"internal budget maturity must be provisional-stage19: "
                    f"{profile.get('id')}.{budget_id}"
                )
    return errors


def _validate_qa_catalog(data: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    checks = data.get("checks", [])
    ids = [item.get("id") for item in checks if isinstance(item.get("id"), str)]
    for duplicate in sorted(_duplicates(ids)):
        errors.append(f"duplicate QA check id: {duplicate}")

    required = REQUIRED_DESIGN_QA | REQUIRED_TECH_QA
    for missing in sorted(required - set(ids)):
        errors.append(f"missing required QA check: {missing}")

    for check in checks:
        if not isinstance(check, dict):
            continue
        check_id = check.get("id", "<unknown>")
        category = check.get("category")
        if (
            isinstance(check_id, str)
            and (
                (check_id.startswith("design-") and category != "design")
                or (check_id.startswith("tech-") and category != "technical")
            )
        ):
            errors.append(f"QA id/category mismatch: {check_id}={category}")
        status = check.get("status")
        if status not in ALLOWED_QA:
            errors.append(f"invalid QA status: {check_id}={status}")
        if status == "measured" and not check.get("evidence"):
            errors.append(f"measured QA requires evidence: {check_id}")
        if status in {"blocked", "not-applicable"} and not str(
            check.get("rationale", "")
        ).strip():
            errors.append(f"QA rationale required for {status}: {check_id}")
    return errors


def _validate_skill_links(root: Path) -> list[str]:
    errors: list[str] = []
    skill_path = root / "SKILL.md"
    try:
        text = skill_path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"SKILL.md missing or unreadable: {exc}"]

    references = re.findall(r"\((references/[^)#\s]+\.md)(?:#[^)]+)?\)", text)
    for relative in sorted(set(references)):
        if not (root / relative).is_file():
            errors.append(f"broken local reference: {relative}")
    return errors


def _validate_scene_cross_refs(
    scene: dict[str, Any],
    motion_ids: set[str],
    profile_ids: set[str],
) -> list[str]:
    errors: list[str] = []
    profile = scene.get("performance_profile")
    if profile not in profile_ids:
        errors.append(f"unknown performance profile: {profile}")

    runtime = scene.get("runtime", {})
    if isinstance(runtime, dict) and not runtime.get("cleanup"):
        errors.append("runtime cleanup must contain at least one owned duty")

    scene_ids: list[str] = []
    for item in scene.get("scenes", []):
        if not isinstance(item, dict):
            continue
        item_id = item.get("id", "<unknown>")
        if isinstance(item_id, str):
            scene_ids.append(item_id)

        scroll_range = item.get("scroll_range")
        if (
            isinstance(scroll_range, list)
            and len(scroll_range) == 2
            and all(isinstance(value, (int, float)) for value in scroll_range)
            and scroll_range[0] >= scroll_range[1]
        ):
            errors.append(f"scene {item_id} scroll range must increase")

        motion = item.get("motion", {})
        primary = motion.get("primary") if isinstance(motion, dict) else None
        if not isinstance(primary, str) or not primary:
            errors.append(f"scene {item_id} must have exactly one primary motion")
        elif primary not in motion_ids:
            errors.append(f"unknown motion preset in scene {item_id}: {primary}")

        secondary = motion.get("secondary", []) if isinstance(motion, dict) else []
        if isinstance(primary, str) and isinstance(secondary, list):
            if primary in secondary:
                errors.append(
                    f"scene {item_id} primary motion repeated as secondary"
                )
        for preset_id in secondary if isinstance(secondary, list) else []:
            if preset_id not in motion_ids:
                errors.append(
                    f"unknown motion preset in scene {item_id}: {preset_id}"
                )

        for required_route in ("desktop", "mobile", "reduced_motion"):
            if required_route not in item:
                errors.append(f"scene {item_id} missing {required_route} behavior")

        layer_ids = [
            layer.get("id")
            for layer in item.get("layers", [])
            if isinstance(layer, dict) and isinstance(layer.get("id"), str)
        ]
        for duplicate in sorted(_duplicates(layer_ids)):
            errors.append(f"duplicate layer id in scene {item_id}: {duplicate}")

        text_ids = [
            block.get("id")
            for block in item.get("text_blocks", [])
            if isinstance(block, dict) and isinstance(block.get("id"), str)
        ]
        for duplicate in sorted(_duplicates(text_ids)):
            errors.append(f"duplicate text block id in scene {item_id}: {duplicate}")

    for duplicate in sorted(_duplicates(scene_ids)):
        errors.append(f"duplicate scene id: {duplicate}")
    return errors


def _resolve_artifact_ref(root: Path, scene_path: Path, raw: Any) -> Path | None:
    if not isinstance(raw, str) or not raw.strip():
        return None
    supplied = Path(raw)
    if supplied.is_absolute():
        return supplied.resolve()
    candidates = [
        (Path.cwd() / supplied).resolve(),
        (root / supplied).resolve(),
        (scene_path.parent / supplied).resolve(),
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return candidates[0]


def validate_package(
    root: Path,
    scene_path: Path | None = None,
    qa_path: Path | None = None,
) -> list[str]:
    root = Path(root).resolve()
    validator_class = _load_jsonschema()
    errors: list[str] = []

    surfaces = [
        (
            root / "schemas" / "motion-presets.schema.json",
            root / "catalogs" / "motion-presets.json",
        ),
        (
            root / "schemas" / "performance-budgets.schema.json",
            root / "catalogs" / "performance-budgets.json",
        ),
        (
            root / "schemas" / "qa-evidence.schema.json",
            root / "catalogs" / "qa-matrix.json",
        ),
    ]
    for schema_path, instance_path in surfaces:
        errors.extend(_schema_errors(validator_class, schema_path, instance_path))

    motion_data = load_json(root / "catalogs" / "motion-presets.json")
    performance_data = load_json(root / "catalogs" / "performance-budgets.json")
    qa_data = load_json(root / "catalogs" / "qa-matrix.json")
    errors.extend(_validate_motion_catalog(root, motion_data))
    errors.extend(_validate_performance_catalog(performance_data))
    errors.extend(_validate_qa_catalog(qa_data))
    errors.extend(_validate_skill_links(root))

    selected_scene = (
        Path(scene_path).resolve()
        if scene_path is not None
        else root / "fixtures" / "valid-scene-plan.json"
    )
    errors.extend(
        _schema_errors(
            validator_class,
            root / "schemas" / "cinematic-scene.schema.json",
            selected_scene,
        )
    )

    try:
        scene_data = load_json(selected_scene)
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"scene plan cannot be loaded: {exc}")
        return errors

    motion_ids = {
        item["id"] for item in motion_data.get("presets", []) if "id" in item
    }
    profile_ids = {
        item["id"] for item in performance_data.get("profiles", []) if "id" in item
    }
    errors.extend(_validate_scene_cross_refs(scene_data, motion_ids, profile_ids))

    continuity_path = _resolve_artifact_ref(
        root, selected_scene, scene_data.get("visual_continuity_ref")
    )
    if continuity_path is None or not continuity_path.is_file():
        errors.append(
            f"visual continuity artifact missing: "
            f"{scene_data.get('visual_continuity_ref')}"
        )

    selected_qa = (
        Path(qa_path).resolve()
        if qa_path is not None
        else _resolve_artifact_ref(root, selected_scene, scene_data.get("qa_ref"))
    )
    if selected_qa is None or not selected_qa.is_file():
        errors.append(f"QA artifact missing: {scene_data.get('qa_ref')}")
    else:
        errors.extend(
            _schema_errors(
                validator_class,
                root / "schemas" / "qa-evidence.schema.json",
                selected_qa,
            )
        )
        try:
            project_qa = load_json(selected_qa)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"QA artifact cannot be loaded: {exc}")
        else:
            errors.extend(_validate_qa_catalog(project_qa))
    return sorted(set(errors))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate Cinematic Scroll Director package and project artifacts."
    )
    parser.add_argument(
        "--scene",
        type=Path,
        help="Optional project scene plan; defaults to the valid contract fixture.",
    )
    parser.add_argument(
        "--qa",
        type=Path,
        help="Optional project QA plan; otherwise resolve scene.qa_ref.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    try:
        errors = validate_package(root, args.scene, args.qa)
    except DependencyError as exc:
        print(f"DEPENDENCY ERROR: {exc}", file=sys.stderr)
        return 2
    except (OSError, json.JSONDecodeError) as exc:
        print(f"INVALID: package artifact cannot be loaded: {exc}", file=sys.stderr)
        return 1

    if errors:
        print("INVALID cinematic package")
        for error in errors:
            print(f"- {error}")
        return 1

    print("VALID cinematic package")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
