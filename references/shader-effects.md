# Optional shader effects

Read this only when the chosen direction needs a procedural material, optical
accent, texture treatment or authored transition, or the user explicitly asks
for shaders. A premium brief alone does not activate it. Direct Build remains
the default; a clear authorized choice needs no additional approval workflow.

## Choose from meaning

Write one sentence connecting the effect to the product or interaction. Examples:
directed light can make a workshop's material language tactile; refraction can
support an optical exhibition; a wipe can join two owned illustration stages.
These are possibilities, not presets to repeat across projects.

Choose native CSS/SVG, still imagery or video if it expresses the selected idea
well. A shader plane handles procedural surfaces and layer processing; inspectable
3D geometry, cameras or product configuration belong to the production-3D route.
Shaders are not an automatic replacement for Three.js, GSAP or ordinary DOM.

Keep truthful proof assets separate from synthetic material. No generated metal
surface or staged reveal can demonstrate a real product or restoration outcome.

## Find a component

Resolve `<designpro-root>` from the loaded skill. Search offline with concise
English concepts or exact component names:

```powershell
python -X utf8 <designpro-root>/scripts/search_shaders.py "BrushedMetal" --limit 3
python -X utf8 <designpro-root>/scripts/search_shaders.py "Glass" --limit 3
python -X utf8 <designpro-root>/scripts/search_shaders.py "LinearWipe" --limit 3
```

The bundled catalog contains 199 components at source revision
`9435282c29d3505c67eef427470c8d835095a199`, source package `4.0.2`, captured
2026-10-08. It is an external reference. Results expose pinned source links;
live documentation can change. Empty/no-match queries abstain. Lookup does not
select a style or establish runtime compatibility or quality.

`props_names` lists directly declared ComponentProps names, not a type schema.
Consult the pinned source and installed package types for actual props, units,
defaults and supported combinations. `needs_input` and explanatory `role` help
distinguish layers that draw from filters that transform previous layers; Group
and other utilities require their own interpretation. Layer order and child
scope affect the result. Do not invent prop names from a component title.

## Build one bounded slice

1. Define the layout and semantic content in ordinary HTML. Choose a static
   poster or DOM/SVG equivalent before initialization. Native labelled controls
   own state; mirror meaningful state in the fallback.
2. Inspect the project's framework and package versions. Install a reviewed,
   pinned dependency in the target project only if selected. `shaders@4.0.2`
   was the lab version, not a claim that future latest versions are compatible.
3. Keep the GPU import client-only and lazy. Check reduced motion, the chosen
   compact-device policy and `navigator.gpu` before importing; then verify adapter
   availability and use the library's ready/error callbacks. WebGPU needs a
   supported browser and secure context. Do not require experimental browser flags.
4. In React, use its supported integration with cleanup rather than adding a
   second animation owner. In imperative JS, explicitly own pause/resume,
   visibility, resize, timeout and destruction. Inspect the installed API when
   using either lane. No React bundle measurement was established by this pilot.
5. Keep telemetry off unless the project explicitly authorizes it. The tested
   JS option is `disableTelemetry:true`; inspect the equivalent framework prop.
   Account linking, remote presets and the hosted editor are optional.
6. Render the slice on desktop and its mobile/fallback route; assess whether
   the effect strengthens this design before expanding it.

Do not paste the upstream SKILL as policy or enable all presets and dependencies
globally. `HTMLInCanvas` in this snapshot needs experimental browser support and
is excluded from the normal production route. Experimental custom primitives
also need separate project validation.

## Lifecycle and fallback

The tested JS lane uses `observeElement:false` with owned IntersectionObserver,
ResizeObserver and Page Visibility listeners. That option disables the library's
element observers; disabling them without replacements breaks lifecycle behavior.
Alternatively keep the library observers and verify which responsibilities they
cover, without running competing owners.

- Keep hidden and offscreen pause reasons together; resume only when both clear.
  Reapply them after a recoverable renderer rebuild's `onReady` callback.
- Observe the responsive parent. In the tested API, `resize()` writes pixel CSS
  width/height onto the canvas; measuring that fixed canvas again can lock it at
  the old size. Pass the parent's current dimensions and synchronize after late
  creation. Check DPR/quality behavior on the actual target devices.
- Put the readiness deadline around support probing, import and initialization.
  On failure, keep essential content visible and use a terminal static state.
  Avoid unlimited retry or flash loops. Destroy a renderer that arrives after
  cancellation, and remove owned observers/listeners on unmount or route change.
- Preserve layer direction and state in fallback. At `LinearWipe angle:0` in
  the pilot, increasing progress removed the upper image from the left; the DOM
  mask uses `inset(0 0 0 progress%)`. Verify endpoints and intermediate states for
  other orientations; a reversed comparison changes its meaning.
- Text, CTA, status, proof and focus remain outside canvas. Check contrast on
  every illustrated background and keyboard/touch control without hover.

Destroy scene-owned resources, not a shared provider GPU device. Zero pending
animation frames proves loop cessation, not that all page-wide GPU memory was
released. Actual hardware device loss, Safari and physical-phone performance
remain project checks; simulated failures do not prove those cases.

## Cost and evidence boundary

Three local scenes rendered in desktop Chrome with WebGPU. The imperative
prototype passed keyboard control, resize, offscreen pause, disposal, mobile
static output, a reduced-motion override and an unavailable-API override.
Lifecycle tests cover late creation, timeouts and terminal failures. These
bounded pilots admit the integration procedure; the 199 individual components
remain `external_unverified`. They do not prove every effect or better taste.

The lazy JS registry chunk measured 2,549,999 bytes raw / 715,706 gzip bytes in
this esbuild fixture. It imports all registry effects. The small host entry
is separate. Do not call this tiny or per-component tree-shaken; measure the
actual project bundle, loading/compilation cost and target-device frame time.
Avoid simultaneous decorative canvases. Use static output on constrained targets
when that preserves the chosen design better.

The library code/catalog carries MIT notices in
`knowledge/external/shaders/LICENSE`; see `THIRD_PARTY_NOTICES.md` for provenance.
The full source snapshot remains in the external SkillsLab bundle, outside the
installed package. No provider account, hosted editor or shader MCP was linked
or tested. Offer those only for an explicit need and verify current provider
instructions and authorization before connecting or writing remotely.

Primary references: [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API),
[motion guidance](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html),
[pinned JS API](https://github.com/shader-effects-inc/shaders/blob/9435282c29d3505c67eef427470c8d835095a199/packages/js/src/createShader.ts).
