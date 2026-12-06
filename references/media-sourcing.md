# Media Sourcing & Provenance Guide

Choose the right media channel for the product domain instead of settling for empty gradients, unverified web scrapes, or fragile remote URLs.

## 1. Three-Channel Media Decision Matrix

| Channel | Best For | Tool / Route | Truth & License Rules |
|---|---|---|---|
| **A. Licensed Stock Photography** | Physical crafts, bakeries, interiors, workshops, restaurants, hardware in context, real people/environments | `node <designpro-root>/scripts/fetch_media.mjs` | Use `CC0`, `Public Domain`, `CC BY`, `CC BY-SA`, Unsplash, or Pexels; save locally with `media-manifest.json` + `ATTRIBUTION.md`. Credit `CC BY*` authors in the footer or attribution file. |
| **B. AI Visual Generation** | Hero art direction, moody tactile lighting, bespoke textures, studio concepts, editorial artwork | `$produce-web-visuals` (`image-generator` subagent) when generation policy allows | Keep local inside the project; never depict generated people, locations, reviews, logos, or live UI as real-world proof. |
| **C. Procedural SVG / Canvas / D3 / 3D** | **No-raster mode** or genuine data-driven charts (`data-chart` histograms, trace waterfalls, financial plots) | Native HTML/CSS/SVG/Canvas, `$direct-data-visualization`, or `$direct-production-3d` | Keep SVG strictly out of photo-backed sites unless rendering crisp UI icons (`<=28px`) or a true data visualization. Never hand-draw pseudo-maps or toy gauges on top of photo pages. |

## 2. Strictly Blocked Origins & Hotlink Rule

- **Forbidden hosts:** `pinterest.com`, `pinimg.com`, `instagram.com`, `cdninstagram.com`, `fbcdn.net`, `facebook.com`, and watermarked agencies (`shutterstock`, `gettyimages`, `istockphoto`, `alamy`). Links to Pinterest/social CDNs fail `design_lint.mjs` (`floor-blocked-media-origin`).
- **Store locally:** download licensed stock into `<site>/assets/` via `fetch_media.mjs` rather than hotlinking external `https://...` image URLs (`reflex-external-hotlink-image`).

## 3. Fetching Legal Stock Media with `fetch_media.mjs`

```powershell
# 1. Search lossless/keyless Wikimedia Commons (CC0 / CC BY / CC BY-SA) or configured Unsplash/Pexels
node <designpro-root>/scripts/fetch_media.mjs search "artisan sourdough bakery" --orientation landscape --min-width 1200 --limit 5 --json

# 2. Fetch and verify candidate[0], writing local file + media-manifest.json + ATTRIBUTION.md
node <designpro-root>/scripts/fetch_media.mjs fetch "artisan sourdough bakery" --index 0 --orientation landscape --out ./site/assets/hero.jpg --manifest ./site/assets/media-manifest.json --json
```

Provider precedence with `--source auto`:
1. `unsplash` (`UNSPLASH_ACCESS_KEY`)
2. `pexels` (`PEXELS_API_KEY`)
3. `wikimedia` (keyless Wikimedia Commons Action API, rejecting `NC`, `ND`, `Fair use`, and `All rights reserved`)

## 4. Mandatory Visual Inspection After Download

1. Inspect the saved image via `read_file` before placing it: verify clean lighting, sharp subject focus, absence of baked-in captions/logos/watermarks, and orientation match (`landscape` hero vs `portrait`/`square` cards).
2. Always render with explicit `aspect-ratio`, `object-fit: cover`, and descriptive `<img alt="...">`.
3. Put `fetchpriority="high"` and `decoding="sync"` (never `loading="lazy"`, never `decoding="async"`) on above-the-fold hero LCP `<img>` elements, keep hero raster files sensibly sized (`<= 1600px` wide) so they paint on the very first frame without a blank dark flash, and verify crisp contrast behind overlaid text with a directional gradient scrim when full-bleed.

## 5. SVG Restraint (Anti-Toy-SVG Rule)

On any website that uses photography or generated raster imagery (`Channel A` or `Channel B`), restrain inline `<svg>` strictly:
- **Allowed SVG:** crisp UI icons (`<=28px`), a clean geometric brand logo mark (`<=44px`), or a genuine numeric **data chart** (`data-chart="true"`, e.g. SaaS latency histogram with axes and labeled values).
- **Forbidden SVG:** hand-drawn neighborhood route maps (boxes connected by dashed lines/dots), decorative food/appliance/vehicle illustrations, circular progress rings or toy pressure/capacity dials when clean HTML/CSS bars, tables, or photography work better, and abstract vector blotches (`reflex-large-inline-svg-with-photos` flags inline `<svg>` `>= 140px` mixed onto photo-backed pages without `data-chart`).
- **Exception:** strictly offline/no-raster technical builds (`Channel C`) may render dimensionally lit hero subjects and system diagrams cleanly when photography is absent or forbidden.
