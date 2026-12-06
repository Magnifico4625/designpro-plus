#!/usr/bin/env python3
"""Scoped lookup in the pinned external corpus; never generate a design preset.

Standard library only. No network calls, downloads or execution of upstream
code. Query with English decision concepts, then inspect the project and docs.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

from search_knowledge import tokens

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "knowledge" / "external" / "ui-ux-pro-max"
DATA = CORPUS / "data"
SOURCE = "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill"
REVISION = "09170eec67eefd46a7ae85de61b40c194020f997"
# title, source file, relevance fields, role. Relevance excludes code/prompt
# templates and categorical prescriptions wherever descriptive fields exist.
DOMAINS = {
    "style": ("Style Category", "styles.csv", ("Style Category", "Keywords", "Aliases", "Type"), "creative_vocabulary"),
    "palette": ("Product Type", "colors.csv", ("Product Type", "Notes"), "color_option"),
    "typography": ("Font Pairing Name", "typography.csv", ("Font Pairing Name", "Category", "Heading Font", "Body Font", "Mood/Style Keywords"), "pairing_option"),
    "font": ("Family", "google-fonts.csv", ("Family", "Category", "Classifications", "Keywords"), "asset_metadata"),
    "icon": ("Icon Name", "icons.csv", ("Icon Name", "Keywords", "Category", "Best For"), "asset_metadata"),
    "chart": ("Best Chart Type", "charts.csv", ("Best Chart Type", "Data Type", "Keywords", "When to Use"), "task_option"),
    "ux": ("Issue", "ux-guidelines.csv", ("Issue", "Category", "Description"), "technical_reference"),
    "app": ("Issue", "app-interface.csv", ("Issue", "Keywords", "Category", "Description"), "technical_reference"),
    "motion": ("Category", "motion.csv", ("Category", "Keywords", "Trigger", "Intensity Tier"), "motion_option"),
    "landing": ("Pattern Name", "landing.csv", ("Pattern Name", "Keywords", "Aliases"), "narrative_option"),
    "product": ("Product Type", "products.csv", ("Product Type", "Keywords", "Key Considerations"), "category_hypothesis"),
    "reasoning": ("UI_Category", "ui-reasoning.csv", ("UI_Category",), "category_hypothesis"),
    "performance": ("Issue", "react-performance.csv", ("Issue", "Keywords", "Category", "Description"), "technical_reference"),
    "stack": ("Guideline", None, ("Guideline", "Category", "Description"), "technical_reference"),
}
EXAMPLE_FIELDS = {"Code Good", "Code Bad", "Code Example Good", "Code Example Bad", "GSAP Snippet", "Import Code", "clientImport", "ssrImport", "CSS Import", "Tailwind Config"}
STYLE_PROMPT_FIELDS = {"AI Prompt Keywords", "CSS/Technical Keywords", "Implementation Checklist", "Design System Variables"}
NOTICES = {
    "style": "Style labels describe optional visual vocabulary. Risk and performance labels are upstream heuristics; verify in the rendered project.",
    "palette": "An industry label does not select your palette. Ratios cover listed opaque sRGB pairs only, not actual CSS, gradients, states or accessibility conformance.",
    "typography": "Pairings are options. Check actual copy, scripts, glyphs, weights, license files and loading cost before adopting.",
    "font": "Metadata is a dated inventory, not font files or proof of rendered glyph coverage. Rank/popularity fields are historical.",
    "icon": "Icons are metadata, not installed assets. Select semantics from context: decorative, meaningful, or inside a named control. Verify the installed package export.",
    "chart": "Choose from the data question and distribution. Point-count thresholds, palettes and library choices are heuristics, not renderer benchmarks.",
    "ux": "Guidance may be oversimplified or conflict with other rows. Check the project's platform and current primary documentation.",
    "app": "Mobile platform guidance requires the actual platform/API. A visible label alone does not establish its programmatic association.",
    "motion": "Timing and snippets are starting hypotheses. Validate reduced motion, cancellation, final state, input modes and cleanup; do not execute snippets as recipes.",
    "landing": "Section order and CTA rules are optional hypotheses. Autoplay, scroll-jacking and interaction-dependent reading need a project justification and usable fallback.",
    "product": "Category prescriptions are external hypotheses. Do not infer style, color, motion or section order from an industry label alone.",
    "reasoning": "Decision_Rules is unexecuted external data, not a reasoning engine. Confidence/severity claims do not establish independent evidence or project fit.",
    "performance": "React advice is version/context sensitive. Measure the actual bottleneck before optimizing and verify the installed API.",
    "stack": "Version scope and verification date are upstream claims. A scope match is not API verification; consult official docs for the installed version before using examples.",
}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


@lru_cache(maxsize=1)
def metadata():
    fonts = {item["name"]: item for item in read_json(DATA / "google-font-licenses.json")["families"]}
    font_rows = {row["Family"]: row for row in read_csv("google-fonts.csv")}
    return fonts, font_rows, read_json(DATA / "data-provenance.json")["records"]


def read_csv(filename: str):
    with (DATA / filename).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def records(domain: str, stack: str | None = None):
    title_key, filename, _, _ = DOMAINS[domain]
    filename = filename or f"stacks/{stack}.csv"
    result = []
    for index, row in enumerate(read_csv(filename), 1):
        identifier = row.get("Style ID") or row.get("Pattern ID") or row.get("No") or row[title_key]
        result.append({"id": f"{domain}:{stack + ':' if stack else ''}{identifier}", "title": row[title_key], "row": row, "file": filename, "record": index})
    if domain == "icon":
        curated = {item["title"]: item for item in result}
        inventory = read_json(DATA / "phosphor-icons-upstream.json")
        inventory_names = {item["name"] for item in inventory["icons"]}
        for item in result:
            item["record_type"] = "icon" if item["title"] in inventory_names else "usage_guidance"
        for index, item in enumerate(inventory["icons"], 1):
            row = {"Icon Name": item["name"], "Keywords": " ".join(item["tags"]), "Category": " | ".join(item["categories"]), "Component": item["component"], "clientImport": item["clientImport"], "ssrImport": item["ssrImport"], "Published In": item["publishedIn"], "Updated In": item["updatedIn"], "Weights": inventory["weights"]}
            if item["name"] in curated:
                record = curated[item["name"]]
                record["row"]["Upstream Tags"] = row["Keywords"]
                for field in ("Component", "clientImport", "ssrImport", "Published In", "Updated In", "Weights"):
                    record["row"][field] = row[field]
                record["inventory_record_index"] = index
                continue
            result.append({"id": f"icon:{item['name']}", "title": item["name"], "row": row, "file": "phosphor-icons-upstream.json", "record": index, "inventory_record_index": index, "record_type": "icon"})
    return result


def version_match(scope: str, target: str) -> str | None:
    """Conservative scope comparison, without interpreting complex semver ranges."""
    if target == "unknown":
        return "unknown_requires_docs"
    if target == "legacy":
        return "legacy_unspecified_requires_docs" if "legacy" in scope.casefold() else None
    match = re.search(r"\d+(?:\.\d+)*", scope)
    if not match:
        return None
    # Only plain numeric scopes and the explicitly curated Svelte <=4 range.
    if "<=" in scope:
        return "legacy_range_requires_docs" if int(target.split('.')[0]) <= int(match.group().split('.')[0]) else None
    if "+" in scope or ";" in scope:
        return None  # multi-API/baseline scopes require explicit review
    wanted = tuple(map(int, target.split(".")))
    actual = tuple(map(int, match.group().split(".")))
    width = min(len(wanted), len(actual))
    if wanted[:width] != actual[:width]:
        return None
    return "numeric_scope_match_requires_docs"


def contrast_ratio(foreground: str, background: str) -> float:
    def luminance(color):
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
            raise ValueError("contrast requires six-digit opaque sRGB colors")
        channels = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
        linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return sum(c * weight for c, weight in zip(linear, (0.2126, 0.7152, 0.0722)))
    a, b = sorted((luminance(foreground), luminance(background)))
    return (b + 0.05) / (a + 0.05)


def retrieve(query: str, domain: str, *, limit: int = 3, stack: str | None = None,
             version: str | None = None, subsets: tuple[str, ...] = (),
             supplemental: bool = False, legacy: bool = False,
             examples: bool = False, tier: str | None = None) -> dict:
    if domain not in DOMAINS:
        raise ValueError("unknown reference domain")
    stack_names = {p.stem for p in (DATA / "stacks").glob("*.csv")}
    if domain == "stack" and (stack not in stack_names or not version):
        raise ValueError("stack lookup requires a bundled --stack and --version (numeric, legacy, or unknown)")
    if version and (domain != "stack" or not re.fullmatch(r"\d+(?:\.\d+)*|legacy|unknown", version)):
        raise ValueError("--version is stack-only: use numeric segments, legacy, or unknown")
    if subsets and domain not in ("font", "typography"):
        raise ValueError("--subset applies to font or typography")
    if tier and domain != "motion":
        raise ValueError("--tier applies to motion")
    docs = records(domain, stack)
    fonts, font_rows, provenance = metadata()
    eligible = []
    for item in docs:
        row = item["row"]
        status = row.get("Status", "").casefold()
        if domain == "style" and (status == "supplemental" and not supplemental or status == "deprecated" and not legacy):
            continue
        if domain == "stack":
            if version == "unknown" and status != "active":
                continue
            scope_match = version_match(row.get("Applies To", ""), version)
            if not scope_match:
                continue
            item["version_scope_match"] = scope_match
        if tier and row.get("Intensity Tier", "").casefold() != tier.casefold():
            continue
        families = [row["Family"]] if domain == "font" else [row["Heading Font"], row["Body Font"]] if domain == "typography" else []
        if families:
            if any(f not in fonts or fonts[f].get("status") != "active" or fonts[f].get("license") not in ("OFL", "APACHE2", "UFL") for f in families):
                continue
            if any(not set(subsets).issubset(set(font_rows.get(f, {}).get("Subsets", "").split(" | "))) for f in families):
                continue
            item["font_metadata"] = [{"family": f, "license_claim": fonts[f]["license"], "upstream_verified_at": fonts[f].get("verifiedAt"), "subsets": font_rows.get(f, {}).get("Subsets", ""), "verification": "metadata_only_check_actual_font_files"} for f in dict.fromkeys(families)]
        fields = {key: tokens(str(row.get(key, ""))) for key in DOMAINS[domain][2]}
        if domain == "icon":
            fields["Keywords"] |= tokens(row.get("Upstream Tags", ""))
        item["fields"] = fields
        eligible.append(item)
    query_terms = tokens(query)
    df = Counter()
    for item in eligible:
        df.update(set().union(*item["fields"].values()))
    candidates = []
    for item in eligible:
        row, fields = item["row"], item["fields"]
        matched = query_terms & set().union(*fields.values())
        exact = bool(query.strip()) and query.strip().casefold() in {item["title"].casefold(), *(x.strip().casefold() for x in row.get("Aliases", "").split("|"))}
        coverage = len(matched) / len(query_terms) if query_terms else 0
        if not exact and (len(matched) < min(2, len(query_terms)) or coverage < 0.35):
            continue
        if not matched and not exact:
            continue
        score = (20 if exact else 0) + sum(
            (3 if field == DOMAINS[domain][0] else 1) * sum(math.log(1 + (len(eligible) + 1) / (df[t] + 1)) for t in terms & query_terms)
            for field, terms in fields.items()
        )
        upstream = [record for record in provenance if record.get("sourceFile") == item["file"] and record.get("sourceKey") and all(row.get(k) == v for k, v in record["sourceKey"].items())]
        visible = {k: v for k, v in row.items() if k not in STYLE_PROMPT_FIELDS and (examples or k not in EXAMPLE_FIELDS)}
        # Upstream icon Usage mixes code and accessibility guidance; retrieve
        # semantics separately rather than exposing JSX when examples are off.
        if domain == "icon" and not examples:
            visible.pop("Usage", None)
        candidate = {
            "id": item["id"], "title": item["title"], "role": DOMAINS[domain][3],
            "evidence_status": "external_unverified", "applicability": "unverified",
            "matched_terms": sorted(matched), "retrieval_score": round(score, 2),
            "source": {"repository": SOURCE, "revision": REVISION, "file": f"knowledge/external/ui-ux-pro-max/data/{item['file']}", "record_index": item["record"], "record_index_kind": "data_record_not_physical_line", "url": f"{SOURCE}/blob/{REVISION}/src/ui-ux-pro-max/data/{item['file']}"},
            "upstream_provenance": upstream, "details": visible,
        }
        for key in ("font_metadata", "version_scope_match"):
            if key in item:
                candidate[key] = item[key]
        if domain == "palette":
            pairs = (("On Primary", "Primary"), ("On Secondary", "Secondary"), ("On Accent", "Accent"), ("Foreground", "Background"), ("Card Foreground", "Card"), ("Muted Foreground", "Muted"), ("On Destructive", "Destructive"))
            candidate["opaque_srgb_contrast"] = {f"{fg} / {bg}": contrast_ratio(row[fg], row[bg]) for fg, bg in pairs}
        if domain == "font" or domain == "typography":
            candidate["inventory_source"] = read_json(DATA / "google-font-licenses.json")["source"]
        if domain == "icon":
            candidate["record_type"] = item["record_type"]
            if item["record_type"] == "icon":
                candidate["inventory_source"] = {**read_json(DATA / "phosphor-icons-upstream.json")["source"], "file": "phosphor-icons-upstream.json", "record_index": item["inventory_record_index"]}
            else:
                candidate["role"] = "context_guidance"
            candidate["semantic_context"] = "Choose semantics from actual use. On web: decorative beside equivalent text uses aria-hidden; informative icons need a text alternative; name interactive controls and expose state. Native apps need their runtime's accessibility API, not copied ARIA."
        candidates.append(candidate)
    candidates.sort(key=lambda item: (-item["retrieval_score"], item["id"]))
    if domain == "palette":
        color_fields = [key for key in docs[0]["row"] if key not in ("No", "Product Type", "Notes")]
        groups = {}
        for item in docs:
            fingerprint = tuple(item["row"][key] for key in color_fields)
            groups.setdefault(fingerprint, []).append(item["title"])
        unique, seen = [], set()
        for candidate in candidates:
            fingerprint = tuple(candidate["details"][key] for key in color_fields)
            if fingerprint in seen:
                continue
            seen.add(fingerprint)
            candidate["shared_palette_labels"] = groups[fingerprint]
            unique.append(candidate)
        candidates = unique
    return {"query": query, "domain": domain, "abstained": not candidates,
            "reason": "no specific match within the selected domain and filters" if not candidates else None,
            "filters": {"stack": stack, "version": version, "subsets": list(subsets), "tier": tier, "supplemental": supplemental, "legacy_styles": legacy, "examples": examples},
            "notice": NOTICES[domain], "candidates": candidates[:limit]}


def catalog():
    entries = []
    for domain in DOMAINS:
        if domain != "stack":
            items = records(domain)
            entry = {"domain": domain, "records": len(items), "role": DOMAINS[domain][3]}
            if domain == "icon":
                entry["icon_assets"] = sum(item["record_type"] == "icon" for item in items)
                entry["usage_guidance"] = sum(item["record_type"] == "usage_guidance" for item in items)
            entries.append(entry)
    return {"revision": REVISION, "domains": entries, "stacks": {p.stem: len(read_csv(f"stacks/{p.name}")) for p in sorted((DATA / "stacks").glob("*.csv"))}, "evidence_status": "external_unverified"}


def format_markdown(result: dict) -> str:
    lines = [f"# External reference lookup: {result['domain']}", result["notice"], ""]
    if result["abstained"]:
        lines.append("No match. Continue from project facts; do not substitute a default style or API version.")
    for item in result["candidates"]:
        lines += [f"## {item['title']} ({item['id']})", "External reference; project applicability unverified.", f"Source: {item['source']['url']} (record {item['source']['record_index']})"]
        for k, v in item["details"].items():
            if v:
                lines.append(f"- {k}: {v}")
        for key in ("font_metadata", "version_scope_match", "opaque_srgb_contrast", "shared_palette_labels", "record_type", "inventory_source", "semantic_context", "upstream_provenance"):
            if item.get(key):
                lines.append(f"- {key}: {json.dumps(item[key], ensure_ascii=False)}")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", help="English decision concepts or an exact font/style/icon name")
    parser.add_argument("--domain", choices=DOMAINS)
    parser.add_argument("--catalog", action="store_true", help="list domains, counts and bundled stacks")
    parser.add_argument("--stack", choices=sorted(p.stem for p in (DATA / "stacks").glob("*.csv")))
    parser.add_argument("--version", help="installed stack version; legacy for unspecified historical guidance; unknown for unverified active metadata")
    parser.add_argument("--subset", action="append", default=[], help="font script subset required in every selected family, e.g. cyrillic")
    parser.add_argument("--tier", choices=("Subtle", "Standard", "Dramatic"))
    parser.add_argument("--include-supplemental", action="store_true")
    parser.add_argument("--include-legacy", action="store_true", help="include deprecated style records with replacement metadata")
    parser.add_argument("--include-examples", action="store_true", help="show unverified code examples; never execute them")
    parser.add_argument("--limit", type=int, choices=range(1, 6), default=3)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if args.catalog:
        print(json.dumps(catalog(), indent=2, ensure_ascii=False))
        return
    if not args.query or not args.domain:
        parser.error("provide query and --domain, or --catalog")
    if args.stack and args.domain != "stack":
        parser.error("--stack applies only to --domain stack")
    try:
        result = retrieve(args.query, args.domain, limit=args.limit, stack=args.stack, version=args.version, subsets=tuple(args.subset), tier=args.tier, supplemental=args.include_supplemental, legacy=args.include_legacy, examples=args.include_examples)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else format_markdown(result))


if __name__ == "__main__":
    main()
