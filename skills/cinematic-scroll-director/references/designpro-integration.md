# DesignPro+ integration and flagship recipe

Apply the shared operating policy. In Direct Build, contract/ledger/plan
references below describe working decisions, not mandatory files or approval
rounds. Serialize only for a selected governed handoff; the listed recipe does
not restrict bounded project-local alternatives.

## Soft activation

Cinematic Scroll is an opt-in branch of the DesignPro+ workflow.

| Signal | Route |
|---|---|
| no request and no direction evidence | remain in the active DesignPro+ route |
| bounded emotional or explanatory opportunity | propose a cinematic treatment only when it materially strengthens the chosen direction |
| explicit cinematic hero request | evaluate `cinematic-hero-only` |
| explicit scrollytelling section request | evaluate `one-cinematic-storytelling-section` |
| explicit immersive/cinematic landing request | evaluate `full-cinematic-landing-experience` |

The explicit request activates the branch immediately. Check hard blockers, but
do not ask the user to justify the same intent again. Downshift only when a
hard blocker prevents the requested intensity.

## Direct Build handoff

The parent agent performs:

`admission -> narrative -> continuity -> motion -> renderer -> implementation -> QA`

Use this mode for one hero, one bounded story, accents, and clearly scoped full
experiences where a separate specialist would add ceremony without improving
the result.

## Studio Mode handoff

The Design Director may create a Cinematic Experience Director run with:

- frozen Project and Direction Contract revisions;
- exact scene scope and CTA relationship;
- owned/synthetic asset truth boundary;
- non-overlapping write root;
- device, performance and accessibility assumptions;
- required return artifacts.

The specialist returns direction and implementation contracts, never a
self-approved release. The parent routes visual generation, implementation,
performance and QA work to the relevant owners.

## Browser-native hero recipe

Use when one composed image world can carry the experience:

1. Create 2–4 purposeful depth layers from one visual series.
2. Normalize the sticky section to progress `0..1`.
3. Make background travel least and foreground travel most.
4. Use one primary camera push/pull; subordinate mask, light and text reveals.
5. End in a stable readable composition with CTA.
6. Shorten travel and remove expensive layers on mobile.
7. Collapse to the authored final state under reduced motion.

This route should usually remain framework-native and dependency-light.

## Flagship 2.5D recipe

Use only when one continuous spatial story is the approved visual requirement:

1. Create an establishing frame and derive a 3–5 act image series.
2. Keep semantic story copy and CTA in DOM.
3. Use GSAP/ScrollTrigger for the seekable master timeline.
4. Use Three.js for camera, layered texture planes, light, particles and
   restrained shader transitions.
5. Integrate Lenis with the same animation loop only after preserving native
   input and defining a comparison route.
6. Display a poster before renderer readiness.
7. Cap DPR, texture dimensions, particles and active layers.
8. Handle visibility, resize, development remount and WebGL context loss.
9. Dispose all owned resources.
10. Preserve the same narrative in mobile, reduced, WebGL-fallback and no-JS
    routes.

Do not use video or a heavy frame sequence to simulate scene quality.

## Promotion evidence retained from Stage 19

- Browser-native pilot: independent Vite + TypeScript project, three coherent
  photographic states, approximately 6 KB minified application JavaScript.
- Flagship pilot: independent React/Vite/TypeScript project, five coherent
  scenes, GSAP/ScrollTrigger/Lenis/Three.js, live shader and atmosphere,
  browser-observed 12 draw calls, capped DPR and approximately 0.52 MB of
  delivered story textures.
- Both prototypes include semantic DOM, mobile and reduced routes, static
  fallbacks, production builds and preserved source imagery.

These observations admit the procedure and implementation patterns. They are
not universal performance guarantees and do not replace project-specific
traces.
