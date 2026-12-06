#!/usr/bin/env python3
"""Search the bundled, pinned shader metadata offline; never choose a style."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "knowledge" / "external" / "shaders" / "catalog.json"
PROVENANCE_PATH = ROOT / "knowledge" / "external" / "shaders" / "provenance.json"
MAX_LIMIT = 20


def search(catalog: dict, provenance: dict, query: str, category: str | None = None, limit: int = 8) -> dict:
    """Return bounded lexical matches or abstain when the query has no signal."""
    limit = max(1, min(int(limit), MAX_LIMIT))
    terms = [
        term.casefold()
        for term in re.findall(r"\w+", query, re.UNICODE)
        if any(character.isalnum() for character in term)
    ]
    if not terms:
        return _abstention(query, category, "Empty or punctuation-only query.")

    matches = []
    for component in catalog.get("components", []):
        if category is not None and component.get("category") != category:
            continue
        fields = [component.get(key, "") for key in ("name", "category", "description")]
        haystack = " ".join(str(value) for value in fields).casefold()
        score = sum(1 for term in terms if term in haystack)
        if score:
            matches.append((score, component))
    matches.sort(key=lambda item: (-item[0], item[1].get("name", "").casefold()))
    selected = matches[:limit]
    if not selected:
        return _abstention(query, category, "No lexical catalog match.")

    revision = provenance["revision"]
    results = []
    for _, component in selected:
        path = component["source_path"]
        results.append({
            "name": component["name"],
            "category": component["category"],
            "description": component["description"],
            "needs_input": component["needs_input"],
            "role": component["role"],
            "props_names": component.get("component_props_names", []),
            "source_path": path,
            "source_url": f"https://github.com/shader-effects-inc/shaders/blob/{revision}/{quote(path, safe='/')}",
            "docs_url": component["docs_url"],
            "evidence_status": "external_unverified",
        })
    return {
        "query": query,
        "category": category,
        "matched": True,
        "results": results,
        "limits": [
            "Offline keyword overlap only; no semantic, runtime, accessibility, or visual evaluation.",
            "props_names lists literal ComponentProps names only; it is not a schema and omits inherited or composed behavior.",
            "References support agent judgment and do not select a visual style.",
        ],
    }


def _abstention(query: str, category: str | None, reason: str) -> dict:
    return {
        "query": query,
        "category": category,
        "matched": False,
        "results": [],
        "abstention_reason": reason,
        "limits": [
            "A no-match result is not evidence that no suitable technique exists.",
            "References do not select a visual style.",
        ],
    }


def load_data() -> tuple[dict, dict]:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    provenance = json.loads(PROVENANCE_PATH.read_text(encoding="utf-8-sig"))
    return catalog, provenance


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Component name or descriptive terms")
    parser.add_argument("--category", help="Exact category label, including case")
    parser.add_argument("--limit", type=int, default=8, help=f"Maximum results (capped at {MAX_LIMIT})")
    args = parser.parse_args()
    catalog, provenance = load_data()
    print(json.dumps(search(catalog, provenance, args.query, args.category, args.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
