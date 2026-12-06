# Scene craft and patterns

## Effect admission, not effect accumulation

First approve silhouette, camera, light, material separation and interaction
with postprocessing disabled. Then admit PBR/HDRI, bloom, AO, DOF, particles,
reflections, noise or chromatic treatment individually. Record purpose,
off-comparison, render-target passes, texture/environment memory, target tier,
mobile route and failure fallback.

An HDRI is lighting data, not a free premium filter: choose resolution and
dynamic range for visible reflections, account for decoded/PMREM memory and
replace it with a smaller environment or authored lights on constrained mobile.
PBR improves material legibility only when calibrated light, roughness, metalness
and color management are coherent. Reject the common AI-3D pile-up: bloom +
float + particles + glass + chromatic aberration + DOF without a product job.

## Composition order

1. Define object truth, scale, silhouette and named states.
2. Set lens, overview/selection/detail poses and negative space around DOM.
3. Establish key, fill/rim, contact and background separation.
4. Assign physical material roles and neutral PBR validation.
5. Add one primary interaction and coordinated application state.
6. Add only atmosphere and post effects with a named role and measured budget.

## Reliable pattern families

- **Semantic camera states:** one controller owns named poses, interruption,
  easing and reset.
- **Coordinated part selection:** select part → focus camera → identify part →
  expose only valid controls.
- **Config-schema-driven scene:** price/SKU/compatibility live outside the scene.
- **Material variants before duplication:** share unchanged geometry.
- **Baked base, dynamic accents:** stable readability plus bounded live light.
- **Terrain detail, semantic layers:** fine relief in textures; POI/routes/labels
  remain keyed data layers.
- **Tactile page state machine:** preview, drag, commit/cancel, turning, settled;
  DOM owns captions and direct navigation.
- **Normalized narrative clock:** native scroll maps to one reversible progress.
- **Capability tiers:** degrade effects and pixels while preserving meaning.
- **Context-loss rebuild:** fresh resources or stable poster, never invalid state.

Use `catalogs/patterns.json` for `use_when`, rejection, mobile, fallback and QA
requirements.

## Post-processing rule

Resolve base camera, material and light without post. Add bloom only to a
selected/emissive carrier, outline only when geometry separation is otherwise
ambiguous, depth of field only for a deliberate focal plane, and noise only as
a final bounded material decision. Avoid chromatic aberration and distortion
unless the concept specifically names optical instability. Count every
full-screen pass and its render targets.
