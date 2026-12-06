# Visual foundations

These are implementation considerations for the current project. Apply only the states and checks relevant to its content, constraints and techniques; new project-local techniques follow the shared operating policy.

## Typography system

- Define roles and optical intent before choosing families.
- Use fluid type only inside tested min/max bounds; protect critical wraps and translations.
- Control line length, line height, measure, glyph coverage, fallback metrics, font loading, and layout shift together.
- Keep the number of families and roles proportional to the content model.
- Test at minimum narrow mobile, common mobile, desktop, zoom, long copy, missing webfont, and required scripts.

## Responsive composition

- Prefer intrinsic sizing, grid/flex, `minmax()`, `clamp()`, logical properties, and content-driven breakpoints.
- Use tested content-driven media queries for page transformations. Choose component-query techniques from the target browser requirements and appropriate project verification.
- Reorder, regroup, crop, collapse, pin, unpin or replace when it improves the mobile task. Normal flow or stacked columns are valid when priorities and usability survive.
- Verify DOM reading order before any visual reorder.

## Media art direction

- Use explicit aspect-ratio and intrinsic dimensions.
- Use responsive source selection for bytes; use art direction when the crop or subject must change.
- Budget the hero and proof media separately from decorative media.
- Test slow/failing sources, missing dimensions, high-density displays, zoom, and small crops.
- Do not let optional media obscure or delay the primary action or proof.

## Material and surface

- Anchor palette, typography, radii, and surface steps in `:root` custom
  properties rather than scattered literal values.
- Use `overflow-x: clip` (never `overflow-x: hidden` or `100vw`) on `html, body`
  and `minmax(0, 1fr)` on media/data grids so sticky elements and mobile tracks
  hold cleanly across `390px–1920px`.
- Establish cohesive semantic surface layers and WCAG contrast before blur,
  filters, masks, blend modes, shadows, or texture; avoid disconnected "zebra"
  section background flipping when one continuous ground carries clearer rhythm.
- Treat `backdrop-filter`, complex masking, and compositing as progressive enhancement.
- Cap stacked translucent surfaces and test the fallback with effects disabled.
- Preserve readable text and instant `:focus-visible` outlines on every surface,
  and keep all initial copy visible by default without JavaScript (`opacity: 0`
  initial reveals belong only under `.js`).
- Inspect banding, halo edges, GPU cost, scrolling, and low-power devices for heavy filters.

## Interaction state foundation

Every interactive pattern defines rest, hover where supported, focus-visible, active, disabled, loading, success/error, touch, reduced motion, and no-JS behavior as applicable.

Prefer platform semantics first:

- links and buttons before generic clickable containers;
- disclosure and dialog primitives when their behavior fits;
- CSS transitions for small bounded state changes with a complete no-motion state;
- direct navigation and normal document scrolling as the baseline.

Avoid hover-only information, focus suppression, pointer-only dragging, scroll hijacking, and state communicated only by color or motion.
