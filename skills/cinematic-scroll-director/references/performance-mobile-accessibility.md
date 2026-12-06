# Performance, mobile, accessibility and UX

## Select a profile

Use `catalogs/performance-budgets.json`:

- `conservative`: weak/unknown devices, strict task or conversion sensitivity;
- `balanced`: default bounded cinematic section;
- `showcase`: explicit visual priority with known targets and optimization time.

All profiles retain the same Core Web Vitals goals. Showcase increases
provisional scene complexity, not permission to miss usability goals.

For every limit record:

- metric/value/unit;
- `external-threshold` or `internal-policy`;
- provenance;
- maturity (`published-external` or `provisional-stage19`);
- measurement method and target environment.

Internal caps are hypotheses until stage 19. Change them only with trace,
transfer/decode and memory evidence.

## Performance rules

- Load LCP media and current state first; prefetch a bounded future window.
- Art-direct source dimensions and cap DPR/resolution.
- Animate compositor-friendly transforms/opacity when visually sufficient.
- Treat large blur/filter areas as expensive.
- Apply `will-change` briefly, not permanently.
- Coalesce scroll work in one RAF or library ticker.
- Keep progress values outside per-frame React state.
- Pause offscreen/hidden work and dispose on route unmount.
- Measure cold/warm load, fast/reverse scroll and repeated navigation.

## Mobile recomposition

Mobile may:

- remove or shorten pinning;
- reduce beats and artificial distance;
- reduce depth and concurrent layers;
- replace live blur/shaders with authored plates;
- replace Canvas/WebGL with a final composite or ordered states;
- use portrait art direction and different crops;
- surface the CTA earlier.

It must preserve thesis, mechanism/proof when essential and primary action.
Test at 320/390 px, relevant landscape/tablet sizes and dynamic viewport
changes. Do not deliver desktop assets merely hidden by CSS.

## Reduced motion

At `prefers-reduced-motion: reduce`:

- remove scrubbed camera travel, parallax, large zoom, blur sweeps and particles;
- remove unnecessary pinning;
- show ordered states or final authored composition;
- make all copy immediately readable;
- keep CTA and proof available;
- allow the preference to change while the page is open when the runtime can
  observe it safely.

Reduced motion is not `animation-duration: 0` applied to a scene whose content
starts hidden.

## Accessibility

- Preserve semantic DOM and logical focus order.
- Never place critical meaning only in image, Canvas, WebGL or video.
- Write alt text for informational images; decorative layers use empty alt.
- Maintain readable contrast through every transition.
- Do not require hover, precise pointer or scroll speed.
- Keep focused elements unobscured by sticky layers.
- Support keyboard navigation and native scroll.
- Provide pause/stop/hide for qualifying continuous autonomous motion.
- Provide a no-JS ordinary-flow route when the project architecture supports it.

## UX prohibitions by default

- scroll hijacking or wheel-delta navigation;
- inertia that delays user control;
- hidden cursor;
- long unskippable preload/intro;
- animated every line/word;
- excessive pins or CTA after mandatory journey;
- reverse-scroll breakage;
- viewport-height-specific logic;
- smooth scrolling added only for fashion.

Any exception must identify the user benefit, fallback and evidence plan.
