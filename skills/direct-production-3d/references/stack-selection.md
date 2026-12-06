# Stack selection

Captured 2026-08-08. Recheck current releases before changing a pinned project.

For complex React scenes, the primary stack is R3F 9 plus the matching stable
Drei release on pinned Three.js/WebGLRenderer. This is a deliberate ownership
choice, not permission to import every helper. Select Drei utilities one by one
against semantic, performance and mobile requirements. Prefer vanilla Three.js
for framework-neutral embeds or when React adds no state/authoring value.

| Path | Select | Reject / constrain |
|---|---|---|
| Three.js `WebGLRenderer` | General 3D needs scene graph, glTF, PBR, picking or custom GLSL | DOM/SVG/video is sufficient. Current Three is WebGL2-only; own disposal and loss handling. |
| R3F 9 + stable Drei | React 19 composition, Suspense/loaders and React lifecycle help | Non-React or tiny shader. Keep per-frame mutation outside React state; use demand rendering when settled. |
| `postprocessing` / react wrapper | A measured WebGL pass has a named visual role | WebGPU/TSL or custom orchestration. Tone-map once and remove full-screen passes first on mobile. |
| GSAP + ScrollTrigger | DOM and scene need one reversible, seekable timeline | Native/CSS behavior is enough. Scope/revert and refresh after layout changes. |
| Theatre.js | Designers need an authoring dope sheet and stored sequence | Simple runtime timeline. Studio stays authoring-only; inspect core/Studio licenses. |
| OGL | Small shader-first microsite needs a compact explicit surface | Product scene needs mature asset/tool ecosystem or broad team handoff. |
| MapLibre + deck.gl | Real geography, tiles, coordinates, labels and data layers matter | The map is an authored metaphor. Use Three custom layers only for irreducible depth. |
| `model-viewer` | Standard product inspection and material variants are enough | Unique simulation, multi-object world or bespoke shader direction is required. |
| Three WebGPU/TSL | Measured compute/render pilot and forced-WebGL parity pass | Legacy GLSL, `onBeforeCompile`, EffectComposer or predictable production baseline is required. |

Default: pinned Three `WebGLRenderer`; add R3F 9 for React 19. WebGPU is an
experimental dual-backend capability, not an automatic upgrade. R3F 10/Drei 11
WebGPU lines were alpha at capture time.

## Selection record

Record framework and versions, why lower lanes failed, why higher lanes are
unnecessary, renderer/backend, authoring-only tools, dependency ownership,
upgrade boundary and required device/browser matrix.
