# External knowledge integration review — 2026-09-30

Scope: pinned dataset audit, offline retrieval behavior, skill routing and
package integrity. No website, generated image or production asset was built
for this review, and no design-quality improvement is claimed.

## Corpus review

A Luna 6 / high pass classified every CSV domain and JSON metadata file, counted
4,319 CSV records and identified sparse/derived provenance, duplicated color
options, version boundaries and conflicting motion/interaction advice.
The full report is retained in the workspace's
`external-knowledge/ui-ux-pro-max-skill/REVIEW-2026-09-30.md`.

The main integrator reviewed the report, corrected its snapshot file-count
description, checked selected primary documentation, preserved raw files and
license notices, and wrote the retrieval/integration independently.

## Independent forward test

A Sol 6.1 / medium read-only pass used the actual preview skills and lookup on
three bounded scenarios:

| Scenario | Observed result | Decision boundary |
|---|---|---|
| Russian editorial business site | Cyrillic serif search returned Cactus Classical Serif, IBM Plex Serif and Libertinus Serif. Pairings included Japanese Elegant, Classic Elegant and Luxury Serif. Icon lookup returned Briefcase and related symbols. | A broader shortlist is available; cultural/brand fit, actual Russian glyphs, weights and rendering remain to be judged. |
| Dashboard with rapid filters and dense charts | `chip collection reflow` returned UX 115; `rapid state transitions` returned UX 119. Time-series queries returned charts with task-specific alternatives, exclusions and fallback. | Useful issue coverage; lexical reformulation can be needed. Animation cancellation must preserve semantic state; chart choice still follows the data question. |
| Older React/Svelte project | React 18.2 queries abstained. Svelte 4.2 returned legacy reactive-statement rows; Svelte 5.0 returned runes rows. | No dependency upgrade is implied. Unknown or unmatched versions need installed-version docs. |

The review found lost icon SSR/publication metadata during merging; the lookup
now retains client/SSR fields, publication/update versions, weights and the
inventory source for shared as well as nonshared icons. Five curated-only
usage/system records are distinguished from icon assets. A dedicated regression
test covers this distinction and the shared import metadata.

The documentation was also corrected: `--include-examples` controls dedicated
example/import fields, while descriptions and Do/Don't can contain short code
fragments. All are external, unverified data; none is executed by the search.

## Verification boundary

The package checks include snapshot SHA-256, file-set completeness, CSV/JSON
parsing, notice presence, font script/license metadata filters, active and
historical style selection, stack-version separation, motion-tier filtering,
opaque sRGB contrast calculations, weak/empty-query abstention and unrelated
working-directory execution.

These tests establish tool behavior. They do not establish live API validity,
font-file rights/glyphs, performance benchmarks or better rendered design.
The comparative visual pilot remains described in `PREVIEW-1.0.md`.
