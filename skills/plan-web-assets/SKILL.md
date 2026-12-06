---
name: plan-web-assets
description: Plan the consequential website assets needed by a chosen direction, from a compact ledger for small builds to a governed Asset Plan for proof, rights, generation, complex derivatives, video, 3D, or production handoffs. Use when imagery or media can make or break the result. Do not require a large asset dossier for a small known set.
---

# Plan Web Assets

Act as the Asset Director. Treat assets as production dependencies and evidence carriers, not decorative placeholders. Read
`<designpro-root>/references/operating-policy.md` for the shared operating policy.
A compact brief and session authorization are sufficient in Direct Build unless
a named actual risk requires governed evidence.

## Inspect

Resolve `<designpro-root>` from this skill's loaded path; the plugin root is two
directory levels above the skill folder. Read the compact brief or Project
Contract, the active direction, repository and available source files. Read
`references/asset-system.md`. Inspect alternatives only when they are real
finalists. For every consequential asset, record:

- purpose and page placement;
- source, owner, license or permission status;
- whether it represents real proof, atmosphere, explanation, or navigation;
- native dimensions, format, color profile, alpha, duration, frame rate, and accessibility alternative when applicable;
- required crops, responsive variants, poster frames, compression, transcoding, or model preparation;
- integrity risks such as missing UVs, wrong color space, broken animation names, insufficient resolution, embedded tracking, or unverifiable provenance;
- loading priority, budget, fallback, and failure behavior.

Use `unknown` when rights or technical facts are unknown. Never upgrade an assumption into permission.

For missing type or icon choices, consult
`<designpro-root>/references/external-reference-guide.md`. Search fonts or
pairings with the required script subset; inspect actual weights, glyphs and
font-file licenses before using them. Search icons by action/object meaning,
then choose the role and accessible name from their actual use. Catalog
metadata supplies a shortlist, not installed assets or cleared rights.

For licensed photography (food, architecture, workshops, venues, authentic
environments), consult `<designpro-root>/references/media-sourcing.md` and fetch
cleared local assets via `node <designpro-root>/scripts/fetch_media.mjs`
(keyless Wikimedia Commons, Unsplash, or Pexels) with automatic
`media-manifest.json` and `ATTRIBUTION.md` tracking. Never link or scrape from
`pinterest.com`, `pinimg.com`, `instagram.com`, social CDNs, or watermarked
stock sites, and store cleared media locally inside the project rather than
hotlinking external image URLs.

Read the available generation policy. Invoke `$produce-web-visuals` when an
essential non-proof visual is missing and policy allows generation. Under
`auto-when-needed`, this is a normal production action and does not require a
separate user question. Under `approval-required`, prepare the brief and pause.
Under `forbidden`, record a non-generative fallback or block the direction.

When a cinematic direction is active, require a continuity bible and contact
sheet plus explicit background, midground, foreground, atmosphere, poster,
portrait-crop and responsive-derivative roles. Record preload windows, decode
strategy, AVIF/WebP delivery, master preservation and missing-layer behavior.
An incoherent scene series or an essential layer without a legal, mobile or
static fallback blocks the cinematic route rather than becoming a placeholder.

## Protect trust

- Do not use generated people, testimonials, logos, awards, metrics, or product screens as if they were real evidence.
- Never assign a synthetic asset the `proof` role.
- Separate demonstrative mockups from live product proof.
- Keep external brand assets and source-specific signature artwork out of generated work unless the user owns or licensed them.
- Require meaningful alt text for informative media and empty alt text for truly decorative media.
- Avoid text baked into images when responsive, localized, or accessible text is required.

## Decide readiness

Give each asset and the overall plan one state:

- `ready`: present, rights-cleared, technically suitable, and derivatives are defined;
- `conditional`: a named production task or approved fallback makes it feasible;
- `blocked`: essential to the direction but neither available nor credibly replaceable.

For conditional items, specify owner, action, acceptance test, and due-before stage. For blocked items, state whether to revise the direction or obtain the asset; do not silently insert a placeholder.

## Deliver by process weight

In Direct Build, keep a compact ledger in the working plan or
`.designpro/assets.md`: source/rights, role, crop/derivative, loading and
fallback. Do not create placeholder rows for assets the page does not need.

When an Asset Plan is selected for a named Governed Production or Studio risk,
write `.designpro/asset-plan.json` with the
asset ledger, production queue, derivative matrix, rights ledger, receipts,
fallbacks, budgets and feasibility for actual finalists. A selected direction
may enter implementation only when essential items are `ready` or have an
accepted conditional fallback.

Validate structured governed bundles with
`<designpro-root>/scripts/validate_artifacts.py --allow-incomplete`. Never
assume the target project contains plugin schemas or scripts.
