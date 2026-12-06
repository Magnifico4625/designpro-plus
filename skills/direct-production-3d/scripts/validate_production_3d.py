#!/usr/bin/env python3
"""Validate the Direct Production 3D skill package and project plan."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


REQUIRED_FILES = (
    "SKILL.md",
    "agents/openai.yaml",
    "catalogs/patterns.json",
    "catalogs/performance-budgets.json",
    "references/stack-selection.md",
    "references/scene-craft-and-patterns.md",
    "references/assets-shaders-and-templates.md",
    "references/performance-mobile-accessibility.md",
    "references/visual-qa.md",
    "references/designpro-integration.md",
    "references/sources.md",
    "references/source-ledger.json",
    "schemas/production-3d-plan.schema.json",
    "templates/scene-runtime.ts",
    "templates/dispose-scene.ts",
    "templates/r3f-scene-canvas.tsx",
    "templates/edge-fresnel.glsl",
    "fixtures/valid-plan.json",
)
PROFILE_IDS = {"low-power", "mainstream-mobile", "flagship-desktop"}
LANES = {"bounded-material", "data-spatial", "central-product", "authored-world"}
RENDERERS = {
    "dom-css-svg",
    "model-viewer",
    "ogl-webgl",
    "three-webgl",
    "r3f-webgl",
    "maplibre-deckgl",
    "three-webgpu-tsl",
}


def load_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_package(root: Path) -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (root / relative).is_file():
            errors.append(f"missing package file {relative}")

    skill_path = root / "SKILL.md"
    if skill_path.is_file():
        text = skill_path.read_text(encoding="utf-8")
        if "TODO" in text:
            errors.append("SKILL.md contains unresolved TODO")
        if not re.match(r"^---\r?\nname: direct-production-3d\r?\ndescription: Use when ", text):
            errors.append("SKILL.md frontmatter is invalid or not trigger-complete")
        for relative in re.findall(r"`((?:references|catalogs|templates)/[^`]+)`", text):
            if not (root / relative).is_file():
                errors.append(f"broken local reference {relative}")

    patterns_path = root / "catalogs" / "patterns.json"
    pattern_ids: list[str] = []
    if patterns_path.is_file():
        try:
            payload = load_json(patterns_path)
            patterns = payload.get("patterns", []) if isinstance(payload, dict) else []
            if len(patterns) < 12:
                errors.append("pattern catalog requires at least 12 entries")
            required = {"id", "intent", "use_when", "reject_when", "semantic_route", "mobile_route", "fallback", "qa", "source_ids"}
            for item in patterns:
                if not isinstance(item, dict) or required - set(item):
                    errors.append("pattern entry fields are incomplete")
                    continue
                pattern_ids.append(str(item["id"]))
                if not item["source_ids"]:
                    errors.append(f"pattern {item['id']} lacks source IDs")
            if len(pattern_ids) != len(set(pattern_ids)):
                errors.append("pattern catalog contains duplicate IDs")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid pattern catalog: {exc}")

    ledger_path = root / "references" / "source-ledger.json"
    if ledger_path.is_file():
        try:
            ledger = load_json(ledger_path)
            sources = ledger.get("sources", []) if isinstance(ledger, dict) else []
            source_ids = [str(item.get("id")) for item in sources if isinstance(item, dict)]
            if len(source_ids) != len(set(source_ids)):
                errors.append("source ledger contains duplicate IDs")
            resolved = set(source_ids)
            for pattern in patterns if patterns_path.is_file() else []:
                if isinstance(pattern, dict) and not set(map(str, pattern.get("source_ids", []))).issubset(resolved):
                    errors.append(f"pattern {pattern.get('id')} contains an unresolved source ID")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid source ledger: {exc}")

    budgets_path = root / "catalogs" / "performance-budgets.json"
    if budgets_path.is_file():
        try:
            payload = load_json(budgets_path)
            profiles = payload.get("profiles", []) if isinstance(payload, dict) else []
            actual = {profile.get("id") for profile in profiles if isinstance(profile, dict)}
            if actual != PROFILE_IDS:
                errors.append("performance profile set mismatch")
            dimensions = {"frame_time_p95_ms", "drawing_buffer_megapixels", "max_dpr", "draw_calls", "triangles", "active_texture_memory_mb", "postprocess_passes"}
            for profile in profiles:
                if isinstance(profile, dict) and dimensions - set(profile.get("budgets", {})):
                    errors.append(f"performance profile {profile.get('id')} lacks dimensions")
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"invalid performance catalog: {exc}")
    return errors


def validate_plan(root: Path, plan_path: Path) -> list[str]:
    errors = validate_package(root)
    try:
        data = load_json(plan_path)
    except (OSError, json.JSONDecodeError) as exc:
        return errors + [f"invalid plan JSON: {exc}"]
    if not isinstance(data, dict):
        return errors + ["plan root must be an object"]
    if data.get("schema_version") != "1.2.0":
        errors.append("production 3D plan schema version must be 1.2.0")

    catalog = load_json(root / "catalogs" / "patterns.json")
    patterns = catalog.get("patterns", []) if isinstance(catalog, dict) else []
    known_patterns = {str(item.get("id")) for item in patterns if isinstance(item, dict)}
    ledger = load_json(root / "references" / "source-ledger.json")
    known_sources = {str(item.get("id")) for item in ledger.get("sources", []) if isinstance(item, dict)}

    admission = data.get("admission")
    if not isinstance(admission, dict):
        errors.append("admission object is required")
    else:
        if not str(admission.get("meaning_statement", "")).strip():
            errors.append("realtime 3D requires a meaning statement")
        if admission.get("lane") not in LANES:
            errors.append("invalid realtime 3D lane")
        if not admission.get("rejected_alternatives"):
            errors.append("at least one simpler alternative must be compared")

    stack = data.get("stack")
    if not isinstance(stack, dict) or stack.get("renderer") not in RENDERERS:
        errors.append("valid renderer selection is required")
    elif stack.get("renderer") == "three-webgpu-tsl":
        pilot = stack.get("webgpu_pilot")
        if not isinstance(pilot, dict) or pilot.get("measured") is not True or pilot.get("forced_webgl_parity") is not True:
            errors.append("WebGPU requires a measured pilot and forced-WebGL parity")
    if isinstance(stack, dict) and (not stack.get("versions") or not stack.get("source_ids")):
        errors.append("stack versions and source IDs are required")
    if isinstance(stack, dict):
        selected_patterns = stack.get("pattern_ids")
        selected_sources = stack.get("source_ids")
        if not isinstance(selected_patterns, list) or not selected_patterns:
            errors.append("at least one catalog pattern ID is required")
        elif not set(map(str, selected_patterns)).issubset(known_patterns):
            errors.append("unknown pattern ID in stack selection")
        if not isinstance(selected_sources, list) or not selected_sources:
            errors.append("at least one catalog source ID is required")
        elif not set(map(str, selected_sources)).issubset(known_sources):
            errors.append("unknown source ID in stack selection")

    accessibility = data.get("accessibility")
    if not isinstance(accessibility, dict):
        errors.append("accessibility contract is required")
    else:
        if accessibility.get("canvas_owns_essential_content") is not False:
            errors.append("Canvas cannot own essential content")
        if accessibility.get("keyboard_equivalents") is not True:
            errors.append("keyboard DOM equivalents are required")
        if accessibility.get("indexable_source_html") is not True or accessibility.get("no_js_route") is not True:
            errors.append("indexable source HTML and a no-JavaScript semantic route are required")
        if accessibility.get("deep_links") is not True:
            errors.append("stable deep links are required for meaningful selected states")

    fallbacks = data.get("fallbacks")
    required_fallbacks = {"poster", "reduced-motion", "no-webgl", "context-loss"}
    if not isinstance(fallbacks, list) or not required_fallbacks.issubset(fallbacks):
        errors.append("fallback matrix must include poster, reduced-motion, no-webgl and context-loss")

    lifecycle = data.get("lifecycle")
    if not isinstance(lifecycle, dict):
        errors.append("lifecycle contract is required")
    else:
        for key in ("start", "pause", "resize", "context_loss", "webgpu_device_loss", "dispose"):
            if not lifecycle.get(key):
                errors.append(f"lifecycle {key.replace('_', ' ')} duties are required")

    performance = data.get("performance")
    if not isinstance(performance, dict) or performance.get("profile") not in PROFILE_IDS:
        errors.append("valid performance profile is required")
    elif not performance.get("target_devices") or not performance.get("measurements"):
        errors.append("performance target devices and measurements are required")
    elif not isinstance(performance.get("postprocess"), dict) or not isinstance(performance["postprocess"].get("passes"), int) or not str(performance["postprocess"].get("counting_rule", "")).strip():
        errors.append("postprocess pass accounting is required")
    else:
        budgets = load_json(root / "catalogs" / "performance-budgets.json")
        profile = next((item for item in budgets.get("profiles", []) if item.get("id") == performance.get("profile")), None)
        maximum = profile.get("budgets", {}).get("postprocess_passes") if profile else None
        if isinstance(maximum, int) and performance["postprocess"]["passes"] > maximum:
            errors.append("postprocess budget exceeded for selected performance profile")

    assets = data.get("assets")
    if not isinstance(assets, dict) or not all(assets.get(key) for key in ("format", "ownership", "compression", "provenance", "licenses", "attribution")):
        errors.append("asset provenance, ownership, licenses, attribution, format and compression are required")
    if isinstance(admission, dict) and admission.get("lane") == "data-spatial":
        geodata = assets.get("geodata") if isinstance(assets, dict) else None
        if not isinstance(geodata, dict) or not all(str(geodata.get(key, "")).strip() for key in ("provenance", "license", "attribution")):
            errors.append("data-spatial plans require geodata provenance, license and attribution")

    scene = data.get("scene")
    if not isinstance(scene, dict) or not all(scene.get(key) for key in ("complexity", "camera_states", "material_roles", "lights")):
        errors.append("scene contract requires complexity, camera states, material roles and lights")
    else:
        effect_policy = scene.get("effect_policy")
        if not isinstance(effect_policy, dict):
            errors.append("scene effect admission policy is required")
        else:
            if effect_policy.get("enable_all_available") is not False:
                errors.append("enabling all available effects is prohibited")
            if effect_policy.get("baseline_reviewed_without_effects") is not True or not str(effect_policy.get("mobile_route", "")).strip():
                errors.append("effect admission requires an effect-free baseline and mobile route")
            effects = effect_policy.get("effects")
            if not isinstance(effects, list):
                errors.append("effect admission list is required")
            else:
                for effect in effects:
                    if not isinstance(effect, dict) or not all(str(effect.get(key, "")).strip() for key in ("id", "role", "off_comparison", "mobile")):
                        errors.append("each effect admission requires id, visual role, off comparison and mobile decision")
                        break
        if scene.get("complexity") == "complex" and isinstance(stack, dict) and stack.get("framework") == "react":
            versions = stack.get("versions", {})
            if stack.get("renderer") != "r3f-webgl" or not isinstance(versions, dict) or not versions.get("r3f") or not versions.get("drei"):
                errors.append("complex React 3D scenes require R3F and matching Drei as the primary stack")
    application_state = data.get("application_state")
    if not isinstance(application_state, dict) or not application_state.get("owner") or not application_state.get("dom_equivalents"):
        errors.append("application state requires one owner and DOM equivalents")
    qa = data.get("qa")
    if not isinstance(qa, dict) or not all(qa.get(key) for key in ("desktop", "mobile", "physical_devices")):
        errors.append("QA contract requires desktop, mobile and physical device evidence")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    errors = validate_plan(root, args.plan) if args.plan else validate_package(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("OK: Direct Production 3D package and plan are valid" if args.plan else "OK: Direct Production 3D package is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
