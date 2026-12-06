---
name: direct-production-3d
description: Use when a user explicitly requests Three.js, WebGL, React Three Fiber, an interactive 3D product, spatial map, configurator, or authored 3D world, or when an approved DesignPro+ direction already requires a spatial runtime. Do not trigger for generic particles, shaders, post-processing, or scroll motion before the 3D meaning gate passes.
---

# Direct Production 3D

Build authored spatial product experiences, not generic floating objects with
bloom. Realtime rendering must carry depth, direct manipulation, simulation or
spatial proof that a simpler medium cannot preserve.

## Resolve the package

Set `<production-3d-root>` to the folder containing this `SKILL.md`. Resolve all
references, catalogs, templates, fixtures and scripts from that directory.
Never depend on the external SkillsLab R&D workspace at runtime.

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

## Route progressive references

| Decision | Read |
|---|---|
| Three.js, R3F, Drei, GSAP, Theatre.js, OGL, WebGPU or map stack | `references/stack-selection.md` |
| Camera, light, material, shader, particle, book, map or product pattern | `references/scene-craft-and-patterns.md` and `catalogs/patterns.json` |
| glTF, compression, KTX2, shader warmup or code foundation | `references/assets-shaders-and-templates.md` |
| DPR, frame pacing, mobile, accessibility, context loss or fallback | `references/performance-mobile-accessibility.md` and `catalogs/performance-budgets.json` |
| Rendered acceptance and anti-cheap-3D review | `references/visual-qa.md` |
| DesignPro+ orchestration and required artifacts | `references/designpro-integration.md` |
| Evidence provenance or version refresh | `references/sources.md` |

## 1. Decide how realtime 3D serves the project

Name the spatial, visual or interaction benefit in the active direction. Compare
a simpler expression when it could change the decision; do not repeat an
already settled comparison. An explicit user request activates this skill
but does not waive semantic, rights, device or fallback blockers.

Choose one lane:

- `bounded-material`: one shader plane, material or depth accent;
- `data-spatial`: inspectable map, diagram or procedural state;
- `central-product`: one directly manipulated product or mechanism;
- `authored-world`: navigable or chaptered spatial environment.

Lane cost is not quality. Reject several simultaneous realtime scenes on one
route unless measured architecture proves they can coexist.

## 2. Choose the renderer and pattern

Read `references/stack-selection.md`. Default to R3F 9 plus a matching stable
Drei release for complex React scenes, on a pinned Three.js `WebGLRenderer`.
Use vanilla Three.js for framework-neutral or tightly controlled runtimes. Use GSAP only
for genuinely multi-phase seekable choreography. Use OGL for a small
shader-first surface, MapLibre/deck.gl for real geography and `model-viewer`
for a standard product viewer. Keep Three WebGPU/TSL behind a measured
dual-backend pilot; never select it from `navigator.gpu` alone.

If a brief insists on WebGPU-only, effects beyond the selected tier, or another
incompatible requirement, return `no-go` unless the owner accepts a documented
WebGL baseline and measured waiver. WebGPU device loss requires a new device
and fresh resources; never resume stale GPU objects.

Use a relevant entry in `catalogs/patterns.json` when it fits; otherwise use a
project-local pattern. Apply relevant semantic, mobile and verification duties.
Never transfer source identity, assets or signature composition.

## 3. Direct the scene before effects

Freeze:

- silhouette, scale and named object states;
- camera lens, overview/selection/detail poses and interruption policy;
- key, fill/rim, contact and background separation;
- physical material roles, color space, environment and tone mapping;
- one primary interaction and one atmospheric hierarchy;
- desktop, mobile, reduced-motion and poster compositions.

Fix camera, material and light before adding bloom, noise, depth of field,
particles or chromatic effects. Read `references/visual-qa.md` for the cheap
AI-generated 3D rejection symptoms.

Create an effect-admission ledger before enabling PBR environment maps, HDRI,
postprocessing, particles, reflections or heavy shadows. For every effect name
its product/visual role, an off-comparison, pass or memory cost, desktop tier,
mobile decision and fallback. Start from an effect-free baseline. Never enable
all available effects: availability is not art direction.

## 4. Build one semantic state system

Keep essential copy, controls, facts, price and CTA in DOM. Store product,
selection, current page and camera intent as serializable application state.
One user action updates mesh, camera, annotation, DOM status and valid controls.
The scene never owns price, compatibility, availability or navigation truth.
Render essential content in source HTML, preserve a no-JavaScript path and use
stable IDs or URLs for meaningful selected states.

Give every mesh action a keyboard-operable DOM equivalent. Do not require hover,
drag, orbit or precise picking. Keep fast per-frame values outside React state.

## 5. Own assets and runtime

Read `references/assets-shaders-and-templates.md`. Prefer GLB, preserve names
used by interaction, compare Meshopt and Draco on target devices, and prioritize
KTX2/Basis when textures dominate. Self-host versioned decoders. Validate PBR
in Khronos glTF Sample Viewer and warm all first-interaction shader/material
states before reveal.

For real geography, record dataset/tile provenance, license, attribution,
coverage and freshness. Fabricated procedural land is acceptable only when the
experience is explicitly fictional.

Use exactly one frame owner. Define initialization, pause, resume, resize,
quality, visibility, context loss/restoration and idempotent disposal. On WebGL
loss expose the semantic route; rebuild fresh GPU resources from a CPU manifest
or remain in stable fallback. Removing a mesh from the scene is not disposal.

Use a relevant file under `templates/` when useful, or author the project seam
directly. Preserve lifecycle ownership without copying an unrelated demo stack.

## 6. Set budgets and fallbacks before polish

Read `references/performance-mobile-accessibility.md`. Select `low-power`,
`mainstream-mobile` or `flagship-desktop` from
`catalogs/performance-budgets.json` and name the physical device matrix.
Measure frame-time distribution, drawing pixels, draw calls, triangles, shader
programs and estimated resident texture/target memory.

Degrade in this order: full-screen passes → particles/shadows/reflections → DPR
and LOD → update frequency → on-demand/poster. Use hysteresis; never oscillate
quality or reset user state. Hidden, offscreen and settled unnecessary work
must reach zero.

Count a post-processing pass as one traversal of a render target. A fused
shader counts as one pass but its named effects remain individually justified;
scene fog and hardware MSAA are recorded separately. Reject any effect whose
off-comparison does not improve the intended reading.

Author poster, loading, asset failure, no-WebGL, reduced-motion and repeated
context-loss states. A fallback preserves meaning and action, not every flourish.

## 7. Validate plan and rendered result

When the selected governed handoff uses this recipe, write
`.designpro/production-3d-plan.json` against its fixture/schema and run the
following consistency check. Direct Build and project-local implementations do
not require this artifact or this recipe-specific validator:

```text
python <production-3d-root>/scripts/validate_production_3d.py \
  --plan .designpro/production-3d-plan.json
```

Then run project build/type/unit/browser checks and inspect deterministic
desktop/mobile states. Test pointer, touch, keyboard, reduced motion, slow and
failed assets, hidden/offscreen, resize/orientation, context loss and repeated
mount/unmount. Record p50/p95/p99 and worst hitch; average FPS and Lighthouse
alone are insufficient. Verify physical iOS/Android targets when they are required by the release
contract; headless screenshots cannot prove thermal or GPU coverage.

## Handoff by process weight

Keep relevant decisions in the working context for Direct Build. Serialize only
the selected governed handoff. Report applicable items:

- meaning statement, lane and rejected simpler alternatives;
- selected stack versions, reused recipe/source IDs or project-local approach;
- scene/camera/material/light and application-state contracts;
- asset manifest and shader/post pipeline;
- lifecycle ownership and selected budget profile;
- mobile, reduced-motion, failure and semantic routes;
- deterministic visual and interaction evidence;
- measured limitations and physical-device gaps.

## Non-negotiable boundaries

- Do not copy brand assets, scene composition or signature interactions.
- Do not fabricate product internals, geography, data or material proof.
- Do not hide essential content or conversion inside Canvas.
- Do not call WebGPU the baseline without a dual-backend measured pilot.
- Do not ship all available post-processing effects.
- Do not call a build or one desktop screenshot production evidence.
