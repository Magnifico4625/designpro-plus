# Licensed media acquisition and provenance

This admitted procedure provides a fast, rights-checked local stock media
pipeline (`scripts/fetch_media.mjs` + `references/media-sourcing.md`) alongside
AI visual generation (`$produce-web-visuals`) and procedural SVG/Canvas artwork.

Query keyless Wikimedia Commons (or Unsplash and Pexels when `UNSPLASH_ACCESS_KEY`
or `PEXELS_API_KEY` is configured), filter out non-commercial/fair-use/mismatch
candidates, download verified JPEG/PNG/WebP assets locally into the project,
record SHA-256 hashes in `media-manifest.json` + `ATTRIBUTION.md`, and inspect
every downloaded file via `read_file` before placing it in HTML.

Both `fetch_media.mjs` and `scripts/design_lint.mjs` explicitly block
unapproved social/pinboard origins (`pinterest.com`, `pinimg.com`,
`instagram.com`, `cdninstagram.com`, `fbcdn.net`) and discourage fragile remote
image hotlinking. Above-the-fold hero LCP `<img>` tags require
`fetchpriority="high"` and `decoding="sync"` (keeping files `<= 1600px` wide)
so screenshots paint cleanly on frame one, while photo-backed pages restrain
inline `<svg>` strictly to UI icons, logo marks, or genuine `data-chart` plots.

Admission evidence dated 2026-12-05 and updated 2026-12-06 covers offline
HTTP/manifest/magic-byte deterministic tests (`test_fetch_media.py` 6/6), live
Wikimedia Commons `sourdough bread` fetch verification (`1600x1033 CC BY-SA 4.0`),
and blocked-host/SVG-restraint lint verification (`test_design_lint.py` 6/6).

Limitations: live Unsplash and Pexels searches require user-configured API keys
in environment variables, and visual editorial fit remains verified manually via
`read_file` on the fetched assets and rendered page PNGs.
