# Performance, mobile and accessibility

## Measure distributions

Record p50/p95/p99 total frame time, missed-deadline ratio and worst consecutive
hitch. Separate CPU traces from GPU time using
`EXT_disjoint_timer_query_webgl2` when available, discarding disjoint results.
Use `renderer.info` for calls, triangles, programs, geometries and textures, but
maintain an asset manifest for memory bytes.

Avoid blocking `getError`, `getParameter`, readback and DOM-source texture
uploads inside the frame loop. Use one frame owner, delta time, instancing,
culling, LOD and demand rendering. Hidden, offscreen and settled unnecessary
work reaches zero.

## Adaptive quality

Do not copy full `devicePixelRatio`; drawing cost grows with DPR squared. Bound
logical size, DPR and drawing pixels together. Downgrade only after 1–2 seconds
of sustained misses; upgrade after 5–10 seconds of stable headroom; change one
tier per interval.

Order: scale/remove post → particles/shadows/reflections → DPR/LOD → update
frequency → demand/poster. A stable mobile 30 fps is better than oscillation
between 60 and severe hitches.

## Power and thermal

Use `powerPreference: "default"` unless evidence justifies another hint. Avoid
`preserveDrawingBuffer`. Test cold and after a 10–15 minute physical-device
soak. Headless/browser emulation does not reproduce mobile GPU, battery or
thermal behavior.

## Semantic route

Canvas never owns essential text, controls, facts, navigation or CTA. Provide
real DOM buttons with visible focus and equivalent outcomes. Do not require
drag, hover or precise mesh picking. Announce meaningful state through text or
`aria-live`, not color alone.

Reduced motion removes camera flight, parallax, inertia, ambient particles and
flicker while preserving direct state changes. Fallback triggers include
unsupported WebGL2, init failure, asset/decoder timeout, major caveat policy,
user reduced effects, fatal shader state and repeated context loss.

On context loss stop submission and expose fallback. On restoration rebuild all
GPU state; old textures and buffers are invalid. One bounded recovery attempt is
enough for a marketing experience.
