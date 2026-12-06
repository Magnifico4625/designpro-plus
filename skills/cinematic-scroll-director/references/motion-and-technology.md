# Motion language and technology selection

## Motion hierarchy

Each scene has:

1. one primary motion;
2. zero or more restrained secondary layer motions;
3. optional micro motion;
4. optional typography motion;
5. optional atmosphere.

Do not combine strong parallax, rotation, zoom, particles, blur, morphing and
word stagger in one scene. Remove any motion that does not support the primary.

Use `catalogs/motion-presets.json` as the stable vocabulary. A new preset
requires purpose, desktop/mobile/reduced behavior, cost and contraindications;
do not invent it inside a project scene plan.

## Camera simulation

- `camera-push-in`: scale the composed world around the subject anchor; avoid
  independent zooms that destroy spatial unity.
- `camera-pull-back`: reveal context or proof, not simply shrink content.
- `slow-pan`: preserve a focal path and portrait alternative.
- `depth-parallax`: background moves least, foreground most; amplitude remains
  subordinate to the camera intent.
- `foreground-crossing`: use occlusion to imply camera travel; preserve text
  contrast and focus.
- `focus-shift`: prefer authored sharp/soft plates when live blur is expensive.

## Renderer ladder

### A — browser-native

Use semantic DOM, sticky, transforms, opacity, masks, `clip-path`, SVG,
Intersection Observer, Scroll-driven Animations, WAAPI or a small RAF progress
mapper. This is the default for image-first scenes.

### B — Motion

Use when React integration and coordinated motion values reduce code. Keep
per-frame values outside React renders. Import the smallest suitable entry.

### C — GSAP/ScrollTrigger

Use when multiple phases must be seeked, pinned, refreshed and reversed as one
timeline. Scope contexts, use matchMedia routes and kill/rebuild on teardown.

### D — Canvas

Use after measurement shows DOM/layer pressure or when frame sequences and
compositing need one draw surface. Preserve semantic DOM, bound DPR, preload a
window, coalesce draws and cancel stale work.

### E — WebGL/Three.js

Use only for actual 3D camera/perspective, direct manipulation, displacement or
shader transitions not reasonably reproducible below. Provide poster/static
route, quality tiers, context-loss handling and deterministic disposal.

## Escalation record

For every selected level record:

- visual requirement;
- why the lower level fails;
- bundle/runtime cost;
- mobile behavior;
- accessibility and semantic route;
- lifecycle owner;
- rejected heavier alternative;
- prototype measurement required.

Popularity, an Awwwards reference or “premium” is not an escalation reason.

## Scroll ownership

Native document scroll is the source of truth. Normalize section progress to
`0..1`; the same position produces the same state forward and backward.

Do not use accumulated wheel delta, autoplay time or animation completion as
navigation state. Smooth scrolling requires a separate UX decision and must not
break history restoration, keyboard, touch, scrollbar drag or reduced motion.
