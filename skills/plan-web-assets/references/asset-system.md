# Asset system

## Asset classes

Classify each item as:

- `proof`: case outputs, product screens, certifications, metrics, testimonials, documents, or real-world evidence;
- `identity`: owned marks, custom lettering, illustration system, brand texture, or sonic/visual signature;
- `explanatory`: diagram, chart, comparison, process media, map, or 3D model;
- `atmospheric`: photography, video, texture, generative field, or background media;
- `interface`: icon, cursor, control state, avatar, thumbnail, or poster;
- `typography`: font binaries, subsets, licenses, fallbacks, and metrics.

Proof assets receive the strictest provenance and truth checks.

## Ledger fields

Record ID, role, essentiality, owner, source, rights status, provenance, format, dimensions, integrity, required derivatives, accessibility alternative, loading priority, byte budget, fallback, readiness, and acceptance test.

Rights states:

- `approved`: project use is verified;
- `restricted`: named use is permitted under recorded limits;
- `unknown`: no permission conclusion is available;
- `blocked`: known restriction prevents the proposed use.

## Production rules

- Crop intentionally for each composition; do not rely on one universal center crop.
- Supply intrinsic dimensions and stable aspect ratios to avoid layout shifts.
- Use `<picture>` or equivalent art direction when the subject or composition must change, not merely to swap file size.
- Prefer vector for suitable marks and diagrams; rasterize only when effects, compatibility, or security justify it.
- Keep a poster or semantic alternative for video, canvas, 3D, maps, and physics.
- Subset fonts only after language coverage and license checks. Test fallback metrics and critical wraps.
- For GLB/glTF, validate names, animations, hierarchy, normals/tangents, UVs, materials, color space, bounds, compression decoder paths, and representative decode time.
- For textures, choose color space by semantic role, verify alpha, mipmaps, wrap mode, GPU dimensions, and mobile memory.
- Do not defer essential proof behind autoplay, hover-only disclosure, or an optional renderer.

## Generated assets

Generated atmospheric or illustrative media can be used when its purpose and provenance are honest. It cannot impersonate a real customer, employee, testimonial, award, product result, place, or performance measurement. Label demonstrative mockups where confusion is plausible.

When generation is allowed, use `$produce-web-visuals`. In Direct Build, retain
only the brief, selected output, truth boundary and necessary rights or
fallback note. Governed work may require a structured Generation Brief and
Receipt when a named rights, provenance, delegation or release risk needs it.
Record the generation or delegated-agent profile, prompt hash, parent review,
output hash, derivatives and disclosure when those records matter. Strong user
assets remain primary unless the direction gives a project-specific reason for
replacement.

## Readiness gate

`ready` means the source, right to use, technical integrity, derivatives, accessibility alternative, loading plan, budget, and fallback are all defined. A file existing on disk is not sufficient.
