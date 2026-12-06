#!/usr/bin/env python3
"""Retrieve DesignPro+ evidence without choosing a visual direction for the user.

The index is built from the plugin's own dated knowledge registry.  Ranking is
lexical and intentionally conservative: a hit is a reading candidate, never a
claim that its ``applies_when`` conditions have been satisfied.
"""

from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path


DEFAULT_REGISTRY = Path(__file__).resolve().parents[1] / "knowledge" / "registry.json"
STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "in",
    "into", "is", "it", "of", "on", "or", "our", "the", "their", "this",
    "to", "use", "using", "we", "when", "with", "without",
}
SHORT_SIGNALS = {"3d", "ai", "ui", "ux", "d3"}


def tokens(value: str) -> set[str]:
    """Normalize only low-risk English inflections; never infer project facts."""
    result = set()
    for word in re.findall(r"[a-z0-9]+", value.casefold()):
        if word in STOP_WORDS or (len(word) < 3 and word not in SHORT_SIGNALS):
            continue
        if word.endswith("ies") and len(word) > 5:
            word = word[:-3] + "y"
        elif word.endswith("s") and not word.endswith("ss") and len(word) > 4:
            word = word[:-1]
        result.add(word)
    return result


def searchable_fields(record: dict, kind: str, registry: dict) -> dict[str, str]:
    if kind == "source":
        taxonomy_terms = []
        dimensions = registry["taxonomy"]["dimensions"]
        for axis, ids in record.get("taxonomy", {}).items():
            for value in ids:
                taxonomy_terms.append(value.replace("-", " "))
                taxonomy_terms.append(dimensions.get(axis, {}).get(value, {}).get("description", ""))
        return {
            "name": record["name"],
            "strongest_patterns": " ".join(record.get("strongest_patterns", [])).replace("-", " "),
            "taxonomy": " ".join(taxonomy_terms),
        }
    fields = {
        "applies_when": " ".join(record.get("applies_when", [])),
        "rule": record.get("rule", ""),
        "id": record.get("id", "").replace("-", " "),
    }
    if kind == "pattern":
        fields["variants"] = " ".join(record.get("variants", []))
    else:
        fields["validation"] = record.get("validation", "")
    return fields


FIELD_WEIGHTS = {
    "applies_when": 3.0,
    "rule": 1.6,
    "id": 0.8,
    "variants": 0.35,
    "validation": 0.35,
    "name": 1.0,
    "strongest_patterns": 2.5,
    "taxonomy": 1.2,
}


def retrieve(query: str, registry: dict, kind: str = "all", limit: int = 3) -> dict:
    """Return bounded, traceable candidates or abstain on weak lexical evidence."""
    query_terms = tokens(query)
    documents = []
    for label, key in (("pattern", "patterns"), ("rule", "decision_rules"), ("source", "sources")):
        if kind == "all" and label == "source":
            continue  # Observations are a separate search, not mature rules.
        if kind not in ("all", label):
            continue
        for record in registry[key]:
            fields = {name: tokens(value) for name, value in searchable_fields(record, label, registry).items()}
            documents.append((label, record, fields))

    document_frequency = Counter()
    for _, _, fields in documents:
        document_frequency.update(set().union(*fields.values()))
    document_count = len(documents)
    candidates = []
    sources = {item["id"]: item for item in registry["sources"]}

    for label, record, fields in documents:
        overlaps = {name: terms & query_terms for name, terms in fields.items()}
        matched = set().union(*overlaps.values())
        coverage = len(matched) / len(query_terms) if query_terms else 0.0
        if len(matched) < 2 or coverage < 0.25:
            continue
        score = 0.0
        for name, terms in overlaps.items():
            score += FIELD_WEIGHTS[name] * sum(
                math.log(1 + (document_count + 1) / (document_frequency[term] + 1))
                for term in terms
            )
        cited_sources = []
        source_ids = [record["id"]] if label == "source" else record.get("source_sites", [])
        for source_id in source_ids[:3]:
            source = sources.get(source_id)
            if source:
                cited_sources.append({
                    "id": source_id,
                    "name": source["name"],
                    "captured_at": source["captured_at"],
                    "evidence_note": source["evidence_note"],
                })
        candidate = {
            "kind": label,
            "id": record["id"],
            "rule": record.get("rule"),
            "matched_terms": sorted(matched),
            "query_coverage": round(coverage, 2),
            "retrieval_score": round(score, 2),
            "applicability": "observation_only" if label == "source" else "unverified",
            "applies_when": record.get("applies_when", []),
            "blocks_when": record.get("blocks_when", []),
            "requires": record.get("requires", []),
            "validation": record.get("validation") if label == "rule" else None,
            "status": record.get("status"),
            "confidence": record.get("confidence"),
            "source_count": len(source_ids),
            "source_examples": cited_sources,
        }
        if label == "source":
            candidate["name"] = record["name"]
            candidate["strongest_patterns"] = record.get("strongest_patterns", [])
            candidate["taxonomy"] = record.get("taxonomy", {})
        candidates.append(candidate)

    candidates.sort(key=lambda item: (-item["retrieval_score"], -item["query_coverage"], item["id"]))
    notice = (
        "A source is a dated observation, not a reusable design rule. Inspect its note and protected identity before adapting any idea."
        if kind == "source" else
        "Retrieval relevance is not project applicability. Check applies_when, blocks_when, real assets and dated source notes before using a candidate."
    )
    return {
        "query": query,
        "kind": kind,
        "abstained": not bool(candidates),
        "reason": "no sufficiently specific lexical match" if not candidates else None,
        "notice": notice,
        "candidates": candidates[:limit],
    }


def format_markdown(result: dict) -> str:
    lines = [f"# DesignPro+ evidence lookup: {result['query']}", ""]
    if result["abstained"]:
        lines.extend(["No reliable match in the bundled registry. Continue from the project hypothesis; do not invent a library recommendation.", ""])
    for item in result["candidates"]:
        lines.extend([
            f"## {item['kind']}: {item['id']}",
            item["rule"] or f"{item['name']} — dated observation, not a reusable rule.",
            f"- Matched query terms: {', '.join(item['matched_terms'])}",
        ])
        if item["kind"] == "source":
            lines.append(f"- Observation only; inspect the note before drawing a general rule. Strongest recorded patterns: {', '.join(item['strongest_patterns'])}")
        else:
            lines.extend([
                f"- Maturity: {item['status']} / {item['confidence']}; applicability: **unverified**",
                f"- Applies when: {'; '.join(item['applies_when'])}",
                f"- Blocked when: {'; '.join(item['blocks_when'])}",
            ])
        if item["requires"]:
            lines.append(f"- Requires: {'; '.join(item['requires'])}")
        if item["validation"]:
            lines.append(f"- Project validation: {item['validation']}")
        notes = ", ".join(f"{source['name']} ({source['captured_at']}; {source['evidence_note']})" for source in item["source_examples"])
        lines.extend([f"- Source examples: {notes or 'none'} (of {item['source_count']})", ""])
    lines.append(result["notice"])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="2-8 English concepts from a project hypothesis, not only an industry label")
    parser.add_argument("--kind", choices=("all", "pattern", "rule", "source"), default="all")
    parser.add_argument("--limit", type=int, choices=range(1, 6), default=3, metavar="1-5")
    parser.add_argument("--json", action="store_true", help="print machine-readable output")
    args = parser.parse_args()
    registry = json.loads(DEFAULT_REGISTRY.read_text(encoding="utf-8"))
    result = retrieve(args.query, registry, args.kind, args.limit)
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else format_markdown(result))


if __name__ == "__main__":
    main()
