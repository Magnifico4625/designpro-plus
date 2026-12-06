# Assets, shaders and templates

## Asset pipeline

Use GLB for the default runtime package. Keep canonical source, ownership,
license, node/material names, animation names, bounds, UV intent, texture roles,
uncompressed/compressed bytes, decode time and estimated resident memory.

- Use gltfpack/Meshopt after checking named-node, material and precision needs.
- Use Draco for geometry-heavy static assets only after end-to-end measurement.
- Prefer KTX2/Basis when textures dominate transfer, VRAM and bandwidth.
- Self-host immutable decoder/transcoder artifacts matched to the app version.
- Validate canonical and optimized variants for pixels, bounds, animation,
  interaction, first-useful-frame and low-end decode.
- Compare PBR in Khronos glTF Sample Viewer under neutral HDR lighting.

Transfer bytes are not GPU bytes. Estimate RGBA8 with mipmaps as roughly
`width × height × 4 × 4/3`, multiply cube maps by six, and include depth,
render targets, MSAA and geometry attributes.

## Shaders

Use GLSL `ShaderMaterial` behind a local interface for the stable WebGL path.
Avoid long-term dependence on `onBeforeCompile`; it does not migrate directly
to `WebGPURenderer`. Treat GLSL→TSL as a material/post rewrite. Warm every
material state that can appear on first interaction with `compileAsync` or a
bounded equivalent, then expose a poster while warmup is pending.

## Templates

- `templates/scene-runtime.ts`: framework-neutral owned renderer lifecycle.
- `templates/dispose-scene.ts`: identity-deduplicated scene disposal baseline.
- `templates/r3f-scene-canvas.tsx`: R3F demand/adaptive-quality boundary.
- `templates/edge-fresnel.glsl`: bounded shader accent.

Templates are starting seams, not universal engines. Adapt imports, ownership,
state, quality and tests to the project.
