# Component and scene contracts

Apply the shared operating policy. In Direct Build, contract/ledger/plan
references below describe working decisions, not mandatory files or approval
rounds. Serialize only for a selected governed handoff; the listed recipe does
not restrict bounded project-local alternatives.

## Architecture rule

Use small target-stack components. Do not build a framework before the
demonstrations reveal reusable seams.

| Duty | Possible adapter name |
|---|---|
| semantic section and progress boundary | `CinematicSection` |
| one narrative state | `CinematicScene` |
| visual plate with depth/transform contract | `SceneLayer` |
| bounded sticky/pin lifecycle | `PinnedScene` |
| responsive image and focal metadata | `CinematicImage` |
| semantic text choreography | `CinematicText` |
| optional atmosphere with pause policy | `AtmosphereLayer` |
| mobile/reduced substitution | `SceneFallback` |
| preload window and cancellation | `CinematicPreloader` |

Names adapt to the target repository. Split a component only when it has a
distinct lifecycle, semantic responsibility or reusable tested behavior.

## Runtime controller contract

Any JS-driven adapter exposes equivalent duties:

```text
mount(host, scenePlan)
update(clampedProgress)
resize(layoutSnapshot)
suspend(reason)
resume()
inspect()
dispose()
```

One owner controls RAF/timeline work. `dispose()` cancels RAF, listeners,
observers, media work, timelines and owned Canvas/GPU resources. Route remount
must not multiply owners.

## Scene plan

When the selected handoff uses the bundled recipe schema, write against
`schemas/cinematic-scene.schema.json`. Its serialized concepts include:

- stable project/scene/layer IDs;
- intensity and performance profile;
- semantic thesis, proof and primary action;
- narrative and emotional purpose;
- deterministic scroll range and pinned state;
- layer role, source, responsive source, alt, depth and transform ranges;
- opacity, blur, mask and preload/cost fields;
- text blocks and transitions;
- one primary motion preset for this recipe; local choreography may differ;
- explicit desktop, mobile and reduced-motion behavior;
- renderer ownership and cleanup.

The schema is renderer-neutral. A framework adapter consumes it; React, GSAP or
Three.js types do not leak into the story contract.

## Data-to-component mapping

- Scene DOM order follows semantic story order.
- Layers marked decorative are ignored by assistive technology.
- Essential visual information receives semantic copy/proof outside Canvas.
- `mobile.mode` may replace the renderer but must preserve message/action flags.
- `reduced_motion` cannot wait for timeline completion.
- `preload_priority` is a hint bounded by the selected profile, not permission
  to preload the whole story.

## Implementation boundary

Stage 19 proved browser-native and React/Three.js adapters, but this skill does
not bundle a universal scene engine. Create small target-stack components from
the contracts above. Promote a shared adapter only after several projects prove
the same lifecycle seam; do not force every repository into the prototype
component names.
