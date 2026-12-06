# Deterministic design lint

This admitted audit tool replaces fragile prose-only hygiene checklists with
`scripts/design_lint.mjs`, a fast static and Playwright/Chromium-rendered linter
organized into blocking `Floor`, advisory `Reflex`, and polish `Finish` tiers,
plus `--before` / `--kept` snapshot verification for redesigns.

Static checks require zero external npm dependencies (`:root` CSS tokens,
`overflow-x: clip`, explicit GPU transitions without `transition: all`,
`:focus-visible` protection, `prefers-reduced-motion`, visible-without-JS
content, semantic `<html lang>` / `<main>` / `<img>` `alt`, no UI emojis,
zero Pinterest/social CDN media origins via `floor-blocked-media-origin`,
advisory `reflex-external-hotlink-image`, `reflex-hero-async-decode`, and
`reflex-large-inline-svg-with-photos` SVG restraint when raster photos exist).
When Playwright is discoverable, `--render` checks `1440x900`, `1280x800`, and
`390x844` overflow, console/request/image failures, `axe-core` critical/serious
WCAG rules, keyboard focus, element-center text occlusion, hidden mobile copy,
and active infinite animations under reduced motion; otherwise it reports
`"skipped"` cleanly without fabricating a pass.

Localized typography (`08:00–20:00` en/em dashes), editorial italics inside
headings, compact numeric dimension tuples (`R19 · 5×112 · ET35`), meaningful
`data-chart` / `no-raster` inline SVG diagrams, dark UIs, and technical tables
are explicitly permitted.

Admission evidence dated 2026-12-03 and updated 2026-12-06 covers six
Playwright/axe/media-origin/SVG-restraint tests (`test_design_lint.py` 6/6)
and cross-domain benchmark verification.

Limitations: headless desktop/emulated-mobile Chromium checks do not prove
Safari/iOS hardware behavior, screen-reader AT traversal, or field Web Vitals.
