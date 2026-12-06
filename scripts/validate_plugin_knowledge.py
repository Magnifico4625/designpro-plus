#!/usr/bin/env python3
"""Validate the DesignPro+ bundle, progressive references, and fixtures."""

from __future__ import annotations

import json
import hashlib
import re
import sys
from pathlib import Path

from validate_artifacts import PACK_STATUSES, SCHEMA_FILES, validate
from validate_heuristics import validate_heuristics


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_PLUGIN_NAME = "designpro-plus"
EXPECTED_SKILLS = {
    "orchestrate-premium-web-design",
    "direct-web-design",
    "plan-web-assets",
    "produce-web-visuals",
    "route-web-execution",
    "audit-web-experience",
    "critique-web-design",
    "architect-web-experience",
    "cinematic-scroll-director",
    "direct-production-3d",
    "direct-data-visualization",
}
EXPECTED_CAPABILITIES = {
    "business-audience-creative-calibration": "strategy",
    "generative-visual-production": "procedure",
    "audience-calibrated-expressive-effects": "strategy",
    "rendered-specificity-critique": "audit",
    "studio-agent-orchestration": "governance",
    "interactive-direction-preview": "procedure",
    "multi-candidate-visual-selection-and-refinement": "procedure",
    "authored-page-architecture": "strategy",
    "cross-project-template-convergence-audit": "audit",
    "cinematic-scroll-direction-and-execution": "procedure",
    "production-3d-direction-and-execution": "procedure",
    "data-visualization-direction-and-execution": "procedure",
    "bounded-procedural-surface-integration": "procedure",
    "lean-direct-build-craft": "procedure",
    "deterministic-design-lint": "audit",
    "licensed-media-acquisition": "procedure",
}
FORBIDDEN_MARKERS = (
    "meng" + "to",
    "github.com/" + "meng" + "to/skills",
)


def load_json(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def frontmatter(text: str) -> tuple[str | None, str | None]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        return None, None
    name = re.search(r"^name:\s*(.+?)\s*$", match.group(1), re.MULTILINE)
    description = re.search(
        r"^description:\s*(.+?)\s*$", match.group(1), re.MULTILINE
    )
    return (
        name.group(1).strip() if name else None,
        description.group(1).strip() if description else None,
    )


def validate_optional_apps(root: Path, manifest: dict) -> list[str]:
    """Check the optional registered connection without linking it."""
    if manifest.get("apps") != "./.app.json":
        return ["plugin apps path must be ./.app.json"]
    try:
        config = load_json(root / ".app.json")
    except (OSError, json.JSONDecodeError) as exc:
        return [f"invalid optional app mapping: {exc}"]
    entries = config.get("apps") if isinstance(config, dict) else None
    if not isinstance(entries, dict) or set(entries) != {"figma"}:
        return ["plugin app mapping must contain only the optional Figma connection"]
    figma = entries["figma"]
    if not isinstance(figma, dict):
        return ["Figma connection mapping must be an object"]
    errors: list[str] = []
    connector_id = figma.get("id")
    if not isinstance(connector_id, str) or not re.fullmatch(
        r"(?:connector_|asdk_app_|templated_apps_)[A-Za-z0-9][A-Za-z0-9_-]*",
        connector_id,
    ):
        errors.append("Figma mapping requires a registered connector ID")
    if figma.get("optional") is not True or figma.get("required") is not False:
        errors.append("Figma connection must be optional and not required")
    if set(figma) - {"id", "optional", "required"}:
        errors.append("Figma mapping contains unsupported fields")
    return errors


def validate_structure() -> list[str]:
    errors: list[str] = []
    from validate_reference_corpus import validate_corpus
    from validate_shader_catalog import validate as validate_shader_catalog
    errors.extend(validate_corpus(ROOT))
    errors.extend(validate_shader_catalog(ROOT))
    errors.extend(validate_heuristics(ROOT))
    manifest_path = ROOT / ".codex-plugin" / "plugin.json"
    if not manifest_path.is_file():
        return ["missing .codex-plugin/plugin.json"]
    try:
        manifest = load_json(manifest_path)
    except (OSError, json.JSONDecodeError) as exc:
        return [f"invalid plugin manifest: {exc}"]
    if not isinstance(manifest, dict):
        return ["plugin manifest root must be an object"]
    if manifest.get("name") != EXPECTED_PLUGIN_NAME:
        errors.append(f"plugin manifest name must be {EXPECTED_PLUGIN_NAME}")
    if manifest.get("skills") != "./skills/":
        errors.append("plugin manifest skills path must be ./skills/")
    errors.extend(validate_optional_apps(ROOT, manifest))

    skill_root = ROOT / "skills"
    actual_skills = {
        path.name for path in skill_root.iterdir() if path.is_dir()
    }
    if actual_skills != EXPECTED_SKILLS:
        errors.append(
            f"skill set mismatch: expected {sorted(EXPECTED_SKILLS)}, "
            f"got {sorted(actual_skills)}"
        )

    for skill_id in sorted(EXPECTED_SKILLS):
        folder = skill_root / skill_id
        skill_path = folder / "SKILL.md"
        metadata_path = folder / "agents" / "openai.yaml"
        if not skill_path.is_file():
            errors.append(f"{skill_id}: missing SKILL.md")
            continue
        text = skill_path.read_text(encoding="utf-8")
        name, description = frontmatter(text)
        if name != skill_id:
            errors.append(f"{skill_id}: frontmatter name mismatch")
        if not description or len(description) < 80:
            errors.append(f"{skill_id}: description is not trigger-complete")
        if "TODO" in text:
            errors.append(f"{skill_id}: unresolved TODO")
        for relative in re.findall(r"`(references/[^`]+)`", text):
            if not (folder / relative).is_file():
                errors.append(f"{skill_id}: missing linked reference {relative}")
        if not metadata_path.is_file():
            errors.append(f"{skill_id}: missing agents/openai.yaml")
        else:
            metadata = metadata_path.read_text(encoding="utf-8")
            if f"${skill_id}" not in metadata:
                errors.append(
                    f"{skill_id}: default prompt must mention ${skill_id}"
                )

    schema_names = {path.name for path in (ROOT / "schemas").glob("*.json")}
    expected_schemas = set(SCHEMA_FILES.values())
    if schema_names != expected_schemas:
        errors.append(
            f"schema set mismatch: expected {sorted(expected_schemas)}, "
            f"got {sorted(schema_names)}"
        )
    for schema_path in (ROOT / "schemas").glob("*.json"):
        try:
            schema = load_json(schema_path)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{schema_path.name}: invalid JSON: {exc}")
            continue
        if not isinstance(schema, dict) or schema.get("type") != "object":
            errors.append(f"{schema_path.name}: schema root must describe an object")

    registry_path = ROOT / "execution" / "registry.json"
    try:
        registry = load_json(registry_path)
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid execution registry: {exc}")
        registry = {}
    if isinstance(registry, dict):
        packs = registry.get("packs", [])
        ids = [pack.get("id") for pack in packs if isinstance(pack, dict)]
        if len(ids) != len(set(ids)):
            errors.append("execution registry contains duplicate IDs")
        for pack in packs:
            if not isinstance(pack, dict):
                errors.append("execution registry pack must be an object")
                continue
            status = pack.get("status")
            if status not in PACK_STATUSES:
                errors.append(f"{pack.get('id')}: invalid maturity {status}")
            if status not in {"guidance", "eligible-for-plugin"}:
                errors.append(
                    f"{pack.get('id')}: non-admitted capability is bundled in plugin"
                )
            if pack.get("automatic_selection") and status not in {
                "guidance",
                "eligible-for-plugin",
            }:
                errors.append(
                    f"{pack.get('id')}: automatic selection exceeds maturity"
                )

    knowledge_path = ROOT / "knowledge" / "registry.json"
    try:
        knowledge = load_json(knowledge_path)
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid knowledge registry: {exc}")
        knowledge = {}
    if isinstance(knowledge, dict):
        sources = knowledge.get("sources", [])
        source_id_list = [
            str(item.get("id")) for item in sources if isinstance(item, dict)
        ]
        source_ids = set(source_id_list)
        if knowledge.get("source_count") != len(sources):
            errors.append("knowledge source_count does not match sources")
        if len(source_id_list) != len(source_ids):
            errors.append("knowledge sources contain duplicate IDs")
        for source in sources:
            if not isinstance(source, dict):
                errors.append("knowledge source must be an object")
                continue
            relative = source.get("evidence_note")
            if not isinstance(relative, str):
                errors.append(f"{source.get('id')}: missing evidence_note")
                continue
            note_path = ROOT / "knowledge" / relative
            if not note_path.is_file():
                errors.append(f"{source.get('id')}: missing evidence note {relative}")
            elif sha256(note_path) != source.get("evidence_note_sha256"):
                errors.append(f"{source.get('id')}: evidence note hash mismatch")
        referenced_sources: set[str] = set()
        for collection_name in ("patterns", "decision_rules"):
            collection = knowledge.get(collection_name, [])
            item_ids = [
                str(item.get("id"))
                for item in collection
                if isinstance(item, dict)
            ]
            if len(item_ids) != len(set(item_ids)):
                errors.append(f"knowledge {collection_name} contains duplicate IDs")
            for item in collection:
                if not isinstance(item, dict):
                    errors.append(f"knowledge {collection_name} item must be an object")
                    continue
                if item.get("status") not in {"supported", "validated"}:
                    errors.append(
                        f"{collection_name} {item.get('id')}: non-mature status "
                        f"{item.get('status')}"
                    )
                expected_confidence = {
                    "supported": ("medium", 2),
                    "validated": ("high", 3),
                }.get(item.get("status"))
                item_sources = set(item.get("source_sites", []))
                referenced_sources.update(item_sources)
                if expected_confidence is not None:
                    confidence, minimum_sources = expected_confidence
                    if (
                        item.get("confidence") != confidence
                        or len(item_sources) < minimum_sources
                    ):
                        errors.append(
                            f"{collection_name} {item.get('id')}: maturity "
                            "evidence mismatch"
                        )
                unknown_sources = sorted(
                    item_sources - source_ids
                )
                if unknown_sources:
                    errors.append(
                        f"{collection_name} {item.get('id')}: unresolved sources "
                        f"{unknown_sources}"
                    )
        unused_sources = sorted(source_ids - referenced_sources)
        if unused_sources:
            errors.append(
                f"knowledge snapshot contains unused sources {unused_sources}"
            )

    admissions_path = ROOT / "knowledge" / "capability-admissions.json"
    try:
        admissions = load_json(admissions_path)
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"invalid capability admissions: {exc}")
        admissions = {}
    if isinstance(admissions, dict):
        policy = admissions.get("policy")
        if not isinstance(policy, dict):
            errors.append("capability admissions policy must be an object")
        else:
            if policy.get("required_status") != "eligible-for-plugin":
                errors.append(
                    "capability admissions must require eligible-for-plugin"
                )
            if policy.get("runtime_implementation_admitted") is not True:
                errors.append(
                    "v0.4 capability admissions must admit bounded approved runtimes"
                )
            if policy.get("admitted_runtime_ids") != [
                "studio-preview-server",
                "cinematic-scroll-experience",
                "production-3d-experience",
                "data-visualization-experience",
            ]:
                errors.append(
                    "only approved bounded runtime IDs may be admitted"
                )
        capabilities = admissions.get("capabilities")
        if not isinstance(capabilities, list):
            errors.append("capability admissions must contain a capability list")
            capabilities = []
        capability_ids = [
            str(item.get("id"))
            for item in capabilities
            if isinstance(item, dict)
        ]
        if len(capability_ids) != len(set(capability_ids)):
            errors.append("capability admissions contain duplicate IDs")
        if set(capability_ids) != set(EXPECTED_CAPABILITIES):
            errors.append(
                "capability admission set mismatch: expected "
                f"{sorted(EXPECTED_CAPABILITIES)}, got {sorted(capability_ids)}"
            )
        admitted_notes: set[Path] = set()
        expected_keys = {
            "id",
            "kind",
            "status",
            "knowledge_note",
            "knowledge_note_sha256",
            "integration_paths",
            "limitations",
        }
        knowledge_root = (ROOT / "knowledge").resolve()
        plugin_root = ROOT.resolve()
        for item in capabilities:
            if not isinstance(item, dict):
                errors.append("capability admission must be an object")
                continue
            capability_id = str(item.get("id"))
            if set(item) != expected_keys:
                errors.append(
                    f"{capability_id}: capability admission fields mismatch"
                )
            if item.get("kind") != EXPECTED_CAPABILITIES.get(capability_id):
                errors.append(f"{capability_id}: capability kind mismatch")
            if item.get("status") != "eligible-for-plugin":
                errors.append(
                    f"{capability_id}: non-admitted capability is bundled"
                )
            note_relative = item.get("knowledge_note")
            if not isinstance(note_relative, str):
                errors.append(f"{capability_id}: missing knowledge_note")
            else:
                note_path = (knowledge_root / note_relative).resolve()
                if not note_path.is_relative_to(knowledge_root):
                    errors.append(
                        f"{capability_id}: knowledge_note escapes knowledge root"
                    )
                elif not note_path.is_file():
                    errors.append(
                        f"{capability_id}: missing knowledge note {note_relative}"
                    )
                else:
                    admitted_notes.add(note_path)
                    if sha256(note_path) != item.get("knowledge_note_sha256"):
                        errors.append(
                            f"{capability_id}: capability note hash mismatch"
                        )
            integration_paths = item.get("integration_paths")
            if not isinstance(integration_paths, list) or not integration_paths:
                errors.append(f"{capability_id}: missing integration paths")
            else:
                for relative in integration_paths:
                    if not isinstance(relative, str):
                        errors.append(
                            f"{capability_id}: invalid integration path"
                        )
                        continue
                    integration_path = (plugin_root / relative).resolve()
                    if not integration_path.is_relative_to(plugin_root):
                        errors.append(
                            f"{capability_id}: integration path escapes plugin"
                        )
                    elif not integration_path.exists():
                        errors.append(
                            f"{capability_id}: missing integration path {relative}"
                        )
            limitations = item.get("limitations")
            if (
                not isinstance(limitations, list)
                or not limitations
                or not all(
                    isinstance(value, str) and value.strip()
                    for value in limitations
                )
            ):
                errors.append(f"{capability_id}: limitations are required")
        actual_notes = {
            path.resolve()
            for path in (ROOT / "knowledge" / "capabilities").glob("*.md")
        }
        if actual_notes != admitted_notes:
            errors.append(
                "capability note set does not match admitted capabilities"
            )

    scan_suffixes = {".md", ".json", ".yaml", ".py"}
    ignored_dirs = {".git", "node_modules", "__pycache__"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in scan_suffixes:
            continue
        if any(part in ignored_dirs for part in path.relative_to(ROOT).parts):
            continue
        text = path.read_text(encoding="utf-8")
        lowered = text.casefold()
        if path.name != "validate_plugin_knowledge.py":
            for marker in FORBIDDEN_MARKERS:
                if marker in lowered:
                    errors.append(
                        f"{path.relative_to(ROOT)}: source-origin marker {marker}"
                    )
        dirty = [
            line_number
            for line_number, line in enumerate(text.splitlines(), 1)
            if line.endswith((" ", "\t"))
        ]
        if dirty:
            errors.append(
                f"{path.relative_to(ROOT)}: trailing whitespace on {dirty}"
            )

    errors.extend(
        f"valid fixture: {error}"
        for error in validate(ROOT / "tests" / "fixtures" / "valid")
    )
    return errors


def main() -> int:
    errors = validate_structure()
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(
        f"OK: DesignPro+ plugin structure, {len(EXPECTED_SKILLS)} skills, "
        f"{len(SCHEMA_FILES)} schemas, "
        f"{len(EXPECTED_CAPABILITIES)} admitted capabilities, mature knowledge "
        "snapshot, execution registry, and valid workflow fixture"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
