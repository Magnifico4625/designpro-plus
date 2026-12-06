# QA matrix

## Define cells

A cell is:

`route + viewport/pixel ratio + state + input mode + motion mode + theme + locale + network profile`

Derive cells from contracts, not from whatever is convenient to capture. Minimum common viewports are a narrow mobile, common mobile, and desktop; add tablet, wide, high-DPR, landscape, or embedded containers when the direction requires them.

Required state families include:

- default and critical content-complete states;
- keyboard focus and open/expanded states;
- loading, empty, error, long copy, missing media, and slow media when relevant;
- reduced motion and no-JS/static fallback;
- hidden/offscreen/resume/remount/dispose for continuous runtimes.

## Capture environment

Record commit or revision, build command, server command, URL, browser/version, OS, viewport, pixel ratio, device/input emulation, network mode, motion preference, locale/theme, data fixture, capture time, console status, and evidence path.

## Lane acceptance

### Semantic and accessibility

Check landmarks, heading hierarchy, names/roles/values, link/button semantics, keyboard order, focus visibility, dialog/disclosure behavior, alt text, captions, contrast, zoom/reflow, touch targets, reduced motion, and non-color cues. Automated checks are a floor, not a complete audit.

### Responsive

Check reading order, line length, critical wraps, overflow, cropping, sticky collisions, safe areas, component thresholds, orientation, long content, and visual reorder against DOM order.

### Visual direction

Compare hierarchy, composition families, typography roles, color/surface hierarchy, proof placement, media treatment, interaction grammar, and purposeful exceptions with the Direction Contract.

Compare generated assets with their approved brief and receipt. Check
specificity, implied claims, artifacts, crop survival, text-safe areas,
disclosure, missing-media behavior and consistency with strong user-owned
material. Technical image loading success is not a creative pass.

### Runtime

Count loop owners, listeners, observers, controls, canvases, workers, and resources where possible. Exercise initialization failure, hidden/offscreen pause, resize, reduced motion, route change, repeated remount, loss/fallback, and terminal disposal.

### Performance

Use the Project Contract's budget. Inspect loading order, layout shifts, image/font behavior, main-thread work, animation smoothness, backing pixels, memory/resource growth, and input response under representative conditions.

## Evidence quality

- Use named files with route, viewport, state, mode, and date or run ID.
- Preserve compact evidence needed to reproduce a finding.
- Do not accept corrupted stitched screenshots, arbitrary baselines, hidden console errors, or a capture from a different revision.
- Mark an unavailable browser or device as blocked evidence; do not simulate a pass in prose.
