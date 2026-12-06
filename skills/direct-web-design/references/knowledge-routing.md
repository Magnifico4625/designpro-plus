# Knowledge routing

## Use the library after a project hypothesis

Derive `<designpro-root>` from the loaded skill path: the plugin root is two directory levels above this skill folder. Do not assume the target project's working directory contains plugin scripts or knowledge.

First inspect real content, assets, brand and constraints and form a concise
project hypothesis. Then use `<designpro-root>/scripts/search_knowledge.py` for
one narrow lookup when a new site or substantial redesign could benefit from
the library. The script uses the bundled `knowledge/registry.json`, which
contains only supported or validated patterns and decision rules plus dated
compact source notes. Query with concise English concepts from the actual
hypothesis, not an industry label alone. For example:

```powershell
python -X utf8 <designpro-root>/scripts/search_knowledge.py "trust-sensitive service with verified proof"
```

The result is a reading list. Inspect:

1. taxonomy axes needed for the current product;
2. patterns whose `applies_when` matches and whose `blocks_when` does not;
3. linked decision rules and required validation;
4. only the source notes needed to understand those selected records.

Use `--kind source` only when dated observational examples would help; those
results are not mature reusable rules. Weak or absent matches abstain. Do not
rerun broad queries until a fashionable style appears. Read the registry
directly when its exact structure is needed or the script cannot run.

Do not load every source note or treat the registry as a style gallery. A
narrow early lookup is allowed when the creator is stuck; it does not require a
full library review, written alternatives or a knowledge artifact.

## Broader external reference lookup

Version 1.0 also provides `<designpro-root>/scripts/search_reference.py`
for specific fonts, pairings, icons, color-role options, structure, charts,
motion and UX/stack questions. Read
`<designpro-root>/references/external-reference-guide.md` when those choices
need a broader shortlist. Keep the two evidence classes visible: this corpus
is externally authored and unverified by SkillsLab; it is not part of the
mature registry. Its category mappings and code examples cannot establish
project fit, evidence IDs or capability admission. Lookup may refine an early
direction; it does not replace the visual checkpoint.

## Resolve project-specific sources

In Direct Build, use supplied content and actual source files directly. When
governed source traceability is selected, record additional user-supplied,
owned or newly researched evidence at:

`.designpro/evidence-sources/<source-id>.json`

Each record must pass `evidence-source.schema.json`, reference existing evidence files by SHA-256, state protected signatures and rights limits, and keep blocked or provisional status visible.

When governed artifacts record source contributions, their IDs must resolve to
either:

- a bundled source in `<designpro-root>/knowledge/registry.json`; or
- a valid project Evidence Source.

An arbitrary source ID or URL string is not evidence.

## Use maturity correctly

- Bundled patterns and rules are limited to `supported` and `validated`.
- A supported rule may guide a direction but still needs its declared project validation.
- A source note proves an observation in a dated captured context, not universal fit.
- New project evidence cannot upgrade bundled maturity.
- Candidate DesignPro+ knowledge remains outside the mature registry. The
  preview's separately bundled external corpus is explicitly experimental;
  its inclusion does not promote entries into DesignPro+ maturity.
