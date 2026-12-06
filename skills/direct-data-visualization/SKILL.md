---
name: direct-data-visualization
description: Use when a user explicitly requests D3, a bespoke interactive map, choropleth, projected GeoJSON, force or network diagram, hierarchy, contour, dense custom chart, or an approved direction requires a data-driven visual interface. Do not trigger for decorative 3D, generic charts, or tile maps before the data and renderer gates pass.
---

# Direct Data Visualization

Turn data into an inspectable interface, not decorative SVG. D3 is a modular
toolkit for geometry, projection, scales, layouts and interaction; it is not a
generic 3D engine or automatically the right renderer.

## Process and recipe scope

Apply `<designpro-root>/references/operating-policy.md`, with the plugin root two
levels above this skill folder. Direct Build uses the compact brief and working
decisions; specialist activation adds no mandatory JSON, repeated permission,
formal approval or independent reviewer. Governed artifacts are selected only
for named project risks. Use the existing user request and authorization.

The following catalogs, templates, budget profiles and plan validator describe
tested reusable recipes. They are not a technology or pattern allowlist. Reuse
a fitting recipe, or author a bounded project-local solution with relevant
semantic, rights, lifecycle, fallback and performance verification. Record local
work in the core project-local implementation fields if a governed handoff is
needed; do not force it into a recipe schema or invent an admitted pack ID.
Technical references are available when needed. Consult design patterns after
an initial project hypothesis grounded in real content, assets and constraints.

## Resolve and route

Set `<data-viz-root>` to this skill folder. Read:

- `references/stack-and-renderer-selection.md` for D3 versus chart libraries,
  SVG, Canvas, WebGL, MapLibre/deck.gl and Cesium;
- `references/cartography-and-interaction.md` for projections, GeoJSON, zoom,
  brush, drag and map truth;
- `references/react-integration.md` for React ownership and cleanup;
- `references/performance-accessibility.md` for budgets, mobile and fallback;
- `catalogs/patterns.json` for reusable patterns;
- `templates/react-d3-geo-map.tsx` for a React-owned SVG/D3 seam;
- `references/source-ledger.json` when refreshing versions or evidence.

## 1. Admit the visualization

For a broader chart shortlist, consult
`<designpro-root>/references/external-reference-guide.md` and query the `chart`
domain with the data question. Compare use/exclusion conditions and fallback;
point-count thresholds and library names are unverified heuristics. Preserve
this skill's data, renderer, semantics and lifecycle decisions.

State the user question, decision or comparison the visual must support. Reject
a custom runtime when an accessible table, a small conventional chart or a
static map communicates it more clearly. Never add motion, depth, particles or
3D merely to make data feel premium.

Use a fitting catalog pattern or author a project-local one. Compare simpler
alternatives only while that choice is unresolved. Preserve
data provenance, license, attribution, coverage and freshness. Do not invent
geography or interpolate missing values without explicit disclosure.

## 2. Choose D3 modules and renderer independently

Import only the modules required: for example `d3-scale`, `d3-shape`,
`d3-geo`, `d3-hierarchy`, `d3-force`, `d3-delaunay`, `d3-contour`,
`d3-selection`, `d3-zoom`, `d3-drag` or `d3-brush`.

- SVG: semantic, focusable low-to-moderate mark counts and crisp labels.
- Canvas: dense marks when DOM count dominates; keep semantic HTML alongside.
- WebGL: genuinely large or spatial data after measurement.
- MapLibre/deck.gl: slippy maps, vector/raster tiles and large geo layers.
- Cesium: globe, terrain and time-dynamic 3D geospatial work.

D3 may compute scales, layouts, projections and geometry for any renderer. It
must not become a second DOM or animation owner.

## 3. Integrate with React deliberately

Prefer D3 pure functions while React owns elements. Use a ref and effect only
for imperative behavior such as zoom, drag, brush or a force simulation.
Namespaced listeners, timers and simulations require deterministic cleanup.
Do not let D3 mutate nodes that React simultaneously reconciles.

Zoom must preserve page scrolling unless the visual is an explicitly focused
workspace. Bound scale and translation, support pointer and touch, offer
keyboard controls and a reset action, and expose meaningful selected states in
the URL or stable IDs.

## 4. Protect meaning and accessibility

Keep title, summary, legend, filters, values and primary actions in semantic
HTML. Provide a table or ordered list for essential values and a textual
description of the current view. Color is never the only encoding. Define
unknown, zero, negative, filtered and missing-data states.

For geographic work, select a projection for the analytical task, not visual
novelty. Test antimeridian crossings, polygon winding, clipping and small-area
visibility. Tile attribution must remain visible.

## 5. Budget and degrade

Declare target devices, mark/node count, data size, interaction latency and
render/update measurements before polish. Measure SVG DOM count and layout,
Canvas draw time or WebGL frame-time distributions on target devices. Use
aggregation, sampling, level of detail, label culling and on-demand rendering
before removing essential data.

Mobile may reproject, simplify geometry, reduce labels, replace hover, stack
controls or switch to a summarized table. Reduced motion removes animated
interpolation without hiding the final state. Loading, empty, error, stale-data
and no-JavaScript routes are part of the design.

## 6. Validate and inspect

When this reusable recipe needs a governed plan, write
`.designpro/data-visualization-plan.json` from its fixture and run the following
consistency check. Direct Build and project-local implementations need no such
JSON artifact or recipe-specific validation:

```text
python <data-viz-root>/scripts/validate_data_visualization.py --plan .designpro/data-visualization-plan.json
```

Then inspect desktop and mobile with pointer, touch and keyboard; test zoom
escape, focus order, resize, reduced motion, loading/empty/error, missing data,
route remount and cleanup. Compare the visual against its table/list truth and
verify attribution. A valid plan does not prove visual or statistical quality.

## Handoff

In the working context or selected governed receipt, report the question, reused
pattern or local approach and renderer, D3 modules, data rights and
freshness, React/runtime owner, budgets and measurements, semantic route,
mobile/reduced-motion/failure variants, and unresolved evidence gaps.
