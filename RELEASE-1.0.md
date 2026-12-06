# DesignPro+ 1.0: broader knowledge, project-led decisions

Version: `1.0.0` (2026-09-30). Promoted from `1.0.0-preview.3` at the user's
request as the primary release. The package retains the `designpro-plus` identity
and existing local marketplace entry. A frozen 0.9 source archive is preserved
in `baselines/designpro-plus-0.9.0/` in SkillsLab.

## What this release adds

1. `scripts/search_knowledge.py` retrieves mature DesignPro+ patterns/rules
   with applicability, blockers and dated source notes; `--kind source`
   retrieves observations separately.
2. `scripts/search_reference.py` provides scoped offline retrieval across the
   complete pinned open UI UX Pro Max data corpus. It is independently written;
   it does not copy or invoke the upstream search/generator runtime.
3. `references/design-language-memory.md` keeps a selected, visually reviewed
   direction consistent across related pages with explicit page departures.
4. `references/figma-collaboration.md` offers editable Figma concepts during
   design discussion and activates collaboration after a request or acceptance.
   The official registered Figma connection is optional in `.app.json`; OAuth
   and file permissions remain with the provider/host. The existing skills
   route to provider guidance and selected frames rather than adding a new
   monolithic skill or requiring Figma for ordinary builds.

For example: «Хотите сначала набросать дизайн в Figma? Сделаем редактируемый
макет, обсудим его и будем дорабатывать вместе, как в дизайн-студии».
Existing acceptance is sufficient; a declined option, small fix or explicit
code-first/autonomous delivery skips the offer. Concept-only requests finish
with the reviewed draft and links. A user-requested design approval precedes
implementation; autonomous authorization continues without a new approval.

Figma setup uses the official connector and its own required guidance. If the
host lacks it or the account lacks write access, report that limitation and
offer a suitable alternative. No secrets, OAuth backend or provider skill
copies are bundled. Local/workspace connector mapping is configured, not
verified by a live write or OAuth pilot; public distribution eligibility must
be resolved separately. See the guide for current provider sources.

The external corpus contains 4,319 records across 35 CSV files, four JSON
metadata files, 22 stacks and the full 1,512-name upstream icon inventory.
The merged icon search retains all 1,512 icons plus five contextual guidance
records, distinguished from icon assets. Font and pairing
retrieval filters script coverage and upstream license metadata; palette
retrieval groups exact duplicates and computes seven opaque sRGB contrast
pairs. Stack lookup requires a target version or explicit unknown/historical
scope, and abstains when a numeric scope cannot match. Style status, motion
intensity, examples and result count are explicit controls.

The independent corpus audit is retained outside the package at
`external-knowledge/ui-ux-pro-max-skill/REVIEW-2026-09-30.md` in SkillsLab.
The portable integration guide is `references/external-reference-guide.md`.
It covers every domain, practical use, conflicts and selected corrections
checked against primary W3C, Tailwind, Google Fonts and Phosphor sources.
The independent forward test and resolved findings are recorded in
`references/knowledge-integration-review.md`.

## Provenance and trust

Raw data in `knowledge/external/ui-ux-pro-max/data/` is unchanged from
[upstream revision 09170eec](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/09170eec67eefd46a7ae85de61b40c194020f997/src/ui-ux-pro-max/data).
The source MIT notice, original SHA-256 manifest and additional Phosphor notice
are bundled; see `THIRD_PARTY_NOTICES.md`.

External results expose source file/record/revision, upstream fields and sparse
provenance with `evidence_status: external_unverified`. Upstream severity,
confidence or verification dates never promote a record into DesignPro+
maturity. Product mappings, palette labels and narrative structures are options
to evaluate against actual content; they never become automatic presets.
Style prompt templates are omitted from retrieval. Dedicated code-example
fields are opt-in; descriptions may include short code fragments. All examples
are unverified data and are never executed by the lookup. Actual font/icon binaries,
premium assets and upstream executable scripts are not bundled.

The external corpus is separate from the mature knowledge and execution
registries. Bundling external reference data does not grant it capability admission.
Governed evidence contracts still require existing registry sources or actual
project evidence. Mainline R&D admission remains unchanged.

## How to use and verify

Form the project hypothesis, then retrieve for a named consequential decision.
The existing direct, orchestration, asset, architecture, execution, cinematic,
data and audit skills route to the reference guide only when relevant. Keep the
concept frame or coded critical slice early; a hit is not a visual verdict.

```powershell
python -X utf8 <designpro-root>/scripts/search_reference.py --catalog
python -X utf8 <designpro-root>/scripts/search_reference.py "editorial serif" --domain font --subset cyrillic
python -X utf8 <designpro-root>/scripts/search_reference.py "chip collection reflow" --domain ux
python -X utf8 <designpro-root>/scripts/search_reference.py "trend time series" --domain chart
python -X utf8 <designpro-root>/scripts/search_reference.py "state local" --domain stack --stack react --version 19.2
python -X utf8 <designpro-root>/scripts/validate_plugin_knowledge.py
python -X utf8 -m unittest discover -s <designpro-root>/tests -v
```

Both lookups use lexical English queries, bounded output and explicit
abstention; they do not invent missing matches or translate arbitrary briefs.
The caller can translate concise lookup concepts while preserving user intent.

## Evidence still needed

The АнТи comparison on 2026-09-30 used preview.2. The user's visual assessment
was: naked simple/template-like; 0.9 recognizable as the plugin; preview.2
showed slightly more variety. This is one qualitative comparison. All agents
used their own SVG; preview.2 did not query the new external corpus, so the
added corpus and image-generation route were not exercised. No additional
website comparison is scheduled. The Figma route was added afterward and has
not performed a live round trip.

Deterministic tests verify retrieval, filtering, portability, contrast
calculation and snapshot integrity. They cannot establish better taste or
rendered quality. If future comparative evaluation is requested, compare 1.0 with 0.9 using the
same model, tools, content and visual budget; review concept/rendered
desktop/mobile outputs blind for product specificity, clarity, coherence,
asset feasibility and cross-page consistency. Include a Russian-content
project and an existing-project redesign. Evaluate whether external lookup
improves consequential choices without increasing template convergence.
