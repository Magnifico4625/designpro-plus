#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REQUIRED = ("SKILL.md","agents/openai.yaml","catalogs/patterns.json","references/source-ledger.json","schemas/data-visualization-plan.schema.json","fixtures/valid-plan.json","templates/react-d3-geo-map.tsx")
RENDERERS = {"svg","canvas","webgl","maplibre-deckgl","cesium"}

def load(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))

def validate_package(root: Path) -> list[str]:
    errors = [f"missing package file {p}" for p in REQUIRED if not (root / p).is_file()]
    skill = root / "SKILL.md"
    if skill.is_file() and not re.match(r"^---\r?\nname: direct-data-visualization\r?\ndescription: Use when ", skill.read_text(encoding="utf-8")):
        errors.append("SKILL.md frontmatter is invalid")
    try:
        patterns = load(root / "catalogs/patterns.json").get("patterns", [])
        sources = load(root / "references/source-ledger.json").get("sources", [])
        source_ids = {x.get("id") for x in sources}
        ids = [x.get("id") for x in patterns]
        if len(ids) < 6 or len(ids) != len(set(ids)):
            errors.append("pattern catalog requires six unique patterns")
        for item in patterns:
            if not set(item.get("source_ids", [])).issubset(source_ids):
                errors.append(f"pattern {item.get('id')} has unresolved sources")
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        errors.append(f"invalid catalog: {exc}")
    return errors

def validate_plan(root: Path, path: Path) -> list[str]:
    errors = validate_package(root)
    try:
        data = load(path)
    except (OSError, json.JSONDecodeError) as exc:
        return errors + [f"invalid plan JSON: {exc}"]
    if not isinstance(data, dict) or data.get("schema_version") != "1.0.0":
        return errors + ["data visualization schema version must be 1.0.0"]
    patterns = {x["id"] for x in load(root / "catalogs/patterns.json")["patterns"]}
    sources = {x["id"] for x in load(root / "references/source-ledger.json")["sources"]}
    intent, stack, dataset = data.get("intent"), data.get("stack"), data.get("data")
    if not isinstance(intent, dict) or not str(intent.get("question", "")).strip() or intent.get("pattern_id") not in patterns or not intent.get("rejected_alternatives"):
        errors.append("intent requires a question, known pattern and simpler alternative")
    if not isinstance(stack, dict) or stack.get("renderer") not in RENDERERS or not stack.get("d3_modules") or not set(stack.get("source_ids", [])).issubset(sources) or not str(stack.get("ownership", "")).strip():
        errors.append("stack requires renderer, D3 modules, resolved sources and one owner")
    if not isinstance(dataset, dict) or not all(str(dataset.get(k, "")).strip() for k in ("provenance","license","attribution","freshness","missing_values")):
        errors.append("data provenance, license, attribution, freshness and missing-value policy are required")
    interaction = data.get("interaction")
    if not isinstance(interaction, dict) or interaction.get("native_scroll_preserved") is not True or interaction.get("reset") is not True or interaction.get("deep_links") is not True:
        errors.append("interaction requires native scroll, reset and deep links")
    accessibility = data.get("accessibility")
    if not isinstance(accessibility, dict) or not all(accessibility.get(k) is True for k in ("source_html","table_or_list","keyboard","status_text","non_color_encoding","no_js_route")):
        errors.append("semantic source HTML, table/list, keyboard, status, non-color and no-JS routes are required")
    for key, fields in {"performance":("target_devices","measurements","budget"),"mobile":("renderer","simplification","hover_replacement"),"lifecycle":("resize","pause","cleanup"),"qa":("desktop","mobile","data_states")}.items():
        value = data.get(key)
        if not isinstance(value, dict) or not all(value.get(field) for field in fields):
            errors.append(f"{key} contract is incomplete")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    errors = validate_plan(root, args.plan) if args.plan else validate_package(root)
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors))
        return 1
    print("OK: Direct Data Visualization package and plan are valid")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
