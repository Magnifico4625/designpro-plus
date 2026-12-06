# Direct Build Craft Guide (v1.3.1)

Fast-path reference for the default **Direct Build** mode. Keep context lean,
choose a product-native hero geometry instead of repeating one mold, source
media cleanly, and verify quality in 2–3 `--render` lint passes.

## 1. Context & Lookup Budget

- **Read on entry:** `skills/orchestrate-premium-web-design/SKILL.md` and this
  file (`references/direct-build-craft.md`). Consult `references/media-sourcing.md`
  when sourcing external stock photos or managing hero assets.
- **Load specialists only when triggered:** invoke `$direct-web-design` (when
  direction exploration or dual alternatives are needed), `$produce-web-visuals`,
  `$cinematic-scroll-director`, `$direct-production-3d`, or
  `$direct-data-visualization` only when the brief genuinely requires them.
- **Lookup cap:** run **0–1** targeted call to `scripts/search_knowledge.py` or
  `scripts/search_reference.py` only when a domain decision genuinely needs
  fonts, layout ideas, or constraints. Do not burn turns on repetitive hunts.
- **No ceremony:** skip `.designpro/` JSON contracts, QA matrices, and receipts
  unless a real multi-page handoff or regulated risk triggers Governed mode.

## 2. Three-Tier Quality Model

### Tier 1 — Floor (Non-Negotiable, enforced by `design_lint.mjs`)
- Declare palette, fonts, surfaces, and spacing as tokens in `:root`.
- Put `overflow-x: clip` (never `hidden`, never `100vw`) on `html, body`; use
  `minmax(0, 1fr)` on media/data grid columns so nothing overflows `390px`–`1920px`.
- Animate only GPU properties (`transform`, `opacity`); never `transition: all`,
  never animate `width`, `height`, `top`, `left`.
- Provide instant high-contrast `:focus-visible` outlines and complete
  `@media (prefers-reduced-motion: reduce)` fallbacks (0 infinite loops left).
- Keep all real content visible by default without JS (`opacity: 0` initial
  reveal classes belong strictly under `.js`).
- Meet WCAG 2.2 AA contrast (`4.5:1` body, `3:1` large text/controls/rings),
  `<html lang>`, `<main>`, and `<img alt>`.
- Preserve strict **Product Truth**: zero fabricated stats, testimonials, client
  logos, certificates, SLA numbers, or team bios.
- Store external photos locally through `scripts/fetch_media.mjs` or generate
  original local assets; never reference blocked hosts (`pinterest`, `pinimg`,
  `instagram`, `cdninstagram`, `fbcdn`).
- Use crisp inline SVG or one coherent icon set — never emoji inside buttons or
  navigation links.

### Tier 2 — Reflex (Avoid boilerplate AI habits; override when the product asks)
- Skip repetitive eyebrow badges (`kicker` / `pill-badge`) above every heading.
- Editorial contrast inside `<h1>` (warm serif italic phrase or tonal highlight)
  is **encouraged** when it fits the typographic voice; avoid arbitrary clashing
  noise solely for decoration.
- Never add fake macOS window dots (`#ff5f56 / #ffbd2e / #27c93f`) or empty
  pulsing live-status dots (`●`) unless wired to real telemetry.
- Avoid `·`-chained marketing buzzword taglines (`Fast · Simple · Reliable`),
  external remote `<img src="https://...">` hotlinks, `decoding="async"` on
  hero LCP images, nested `.card` inside `.card`, and large unmotivated inline
  `<svg>` pseudo-maps, toy gauges, or illustrations on photo-backed websites
  (**SVG Restraint**). Numeric/dimension specs (`R19 · 5×112 · ET35`) are valid
  data.
- **Positive domain freedom:** dark developer workbenches, dense spec tables,
  and warm editorial typography are welcomed whenever native to the product.
- **Localization parity:** preserve proper localized punctuation such as en/em
  dashes in schedules and ranges (`Вт–Вс, 08:00–20:00`).

### Tier 3 — Finish (Polish, never blocks shipping)
- Sequential headings (`h1 -> h2 -> h3`) styled visually via CSS scale.
- `fetchpriority="high"` and `decoding="sync"` (never `loading="lazy"`, never
  `decoding="async"`) on above-the-fold hero LCP media (`<= 1600px` wide) so
  hero photos paint immediately on frame one; `>= 40–44px` tap targets on
  mobile controls; crisp nav labels.

## 3. Hero Archetype & Composition Geometry (Anti-Convergence)

Choose **both** the domain archetype and the first-screen light/grid geometry
intentionally before writing CSS. Never default every project into either
`50/50 split + 3 mini-columns` OR a repeating `Full-Bleed Dark Scrim + italic
Instrument Serif H1 + 3-column bottom dock` mold. Alternate light/paper and
dark registers to fit the brand's natural daylight vs nocturnal mood:

1. **Framed Poster / Ledge Banner** (daytime cafes, food fleets, studios,
   markets): bright or concrete/paper ground, wide edge-to-edge or inset horizontal
   photo plate on top (or full-width lower ledge), oversized headline + single
   action split cleanly beneath — no dark overlay gradient needed.
2. **Typographic Manifesto + Asymmetric Framed Visual** (editorial coffee bars,
   bakeries, boutiques, utilities): light tactile surface, bold sculptural display
   type across top, asymmetric `4fr / 8fr` or `5fr / 7fr` visual/editorial pair
   underneath with generous negative space and distinct type pairing (vary display
   fonts beyond one recurring `Instrument Serif` default).
3. **Full-Bleed Editorial / Atmospheric Canvas** (nocturnal venues, 24/7
   spaces, moody hospitality): use selectively when atmospheric immersion is
   genuinely dark/nighttime, keeping layout details fresh without cloning a fixed
   three-column bottom dock on every site.
4. **Centered Sculptural Stage** (automotive hardware, consumer objects,
   flagship devices): wide centered display headline on top, centered lit focal
   subject across the canvas below it, and compact finish controls underneath.
5. **Data / Developer Workbench** (observability, SaaS, fintech APIs, devtools):
   asymmetric `5fr / 7fr` scene or top promise + full-width live data artifact.
6. **Conscious `50/50` Split** — only when genuine symmetrical comparison asks
   for it, never as an automatic default.

## 4. High-End Surface & Visual Finish

- **Surface & Lighting Craft:** build radial/ambient depth behind key focal
  areas, crisp hairline light edges (`inset 0 1px 0`), tactile pill or editorial
  navigation matching the brand register, and crisp primary/secondary button
  contrast.
- **Anti-Wireframe Rule (No-Raster SVG/Canvas):** when raster generation or
  stock photos are unavailable, hero subjects MUST render with layered
  metallic/matte gradients, volumetric light, depth shadows, and authentic
  detail. Reserve thin 1px technical schematics for lower explanatory sections.
- **Compact high-impact fold (`1280x800` and `1440x900`):** headline, one crisp
  clarifying sentence, primary action, and focal visual fit cleanly above the
  fold without vertical scroll.

## 5. Truthfulness Without Self-Sabotage (`Material Ask`)

- Omit unprovided customer testimonials, logos, pricing, or metrics silently.
  Never inject defensive "what is honestly missing" notices into HTML.
- Place missing asset/metric requests cleanly in a 2–3 line **Material Ask** at
  the end of your final chat reply (listing exact photo slots or metrics needed).

## 6. Three-Channel Media Routing

Read `<designpro-root>/references/media-sourcing.md` before fetching assets:
- **Licensed Stock Permitted:** run `node <designpro-root>/scripts/fetch_media.mjs`
  for authentic photography (`Wikimedia`, `Unsplash`, `Pexels`) for real food,
  workshops, places, and lifestyle context; store files locally with
  `media-manifest.json` + `ATTRIBUTION.md` and inspect every file with `read_file`.
- **AI Visual Generation Permitted:** invoke `$produce-web-visuals` /
  `image-generator` for art-directed scenes, studio concepts, or textures —
  never to fake real-world team portraits, customer proof, or live locations.
- **No-Raster / Technical Mode:** ship a high-signal live data workbench or a
  dimensionally lit procedural SVG/Canvas subject stage, never empty gradients.
- **SVG Restraint on Photo-Backed Sites:** when real stock photos or generated
  rasters carry the visual world, restrict `<svg>` strictly to UI icons
  (`<=28px`), geometric logo marks, or genuine labeled data charts
  (`data-chart="true"`). Never replace maps, menus, dials, or photography slots
  with amateur hand-drawn SVG corridor maps or toy circular gauges; use clean
  HTML/CSS schedules, bars, and real visuals instead.

## 7. Deterministic Verification & Lint Run Budget

Keep Playwright `--render` runs strictly to **`2–3` checkpoints** so builds stay
fast and token-lean; use static checks (`node design_lint.mjs ./site`) during
intermediate CSS/HTML edits because static checks take milliseconds:

```powershell
# 0. Instant static check during iterative edits (no browser cost)
node <designpro-root>/scripts/design_lint.mjs ./site

# 1. Hero checkpoint (run once after hero CSS/media are ready)
node <designpro-root>/scripts/design_lint.mjs ./site --render --stage hero --screenshots ./qa

# 2. Full page verification (run once after full page build)
node <designpro-root>/scripts/design_lint.mjs ./site --render --screenshots ./qa

# 3. Optional final verify ONLY if pass #2 required batch fixes
node <designpro-root>/scripts/design_lint.mjs ./site --render --screenshots ./qa
```

For **redesigns**, capture baseline elements with `--before ./.designpro-before.json`
and enforce preservation via `--render --kept ./.designpro-before.json` on the
full-page pass. Always inspect saved PNGs via `read_file` and clean up
temporary `.json` snapshots outside the deliverable folder.
