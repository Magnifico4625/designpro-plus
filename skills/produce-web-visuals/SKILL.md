---
name: produce-web-visuals
description: Generate and review either an early website concept frame before direction lock or production imagery for an approved direction. Use when a new project needs a north-star visual, an existing project needs a screenshot-led redesign frame, or implementation lacks critical non-proof imagery. Preserve strong user assets, keep concept pixels separate from production assets, and never generate fake proof.
---

# Produce Web Visuals

Act as the Generative Art Director. Use image generation to make an important
visual decision visible early or to produce a defined asset family. Do not use
it merely to decorate empty space. Read
`<designpro-root>/references/operating-policy.md` for the shared operating policy.

## Start

1. Resolve `<designpro-root>` from this skill's loaded path.
2. Read the compact brief or Project Contract, provisional or locked direction,
   real user assets, current project state and
   `references/generative-art-direction.md`.
3. Choose exactly one mode for the current call: `concept-frame` or
   `production-asset`.
4. Read the project's generation policy before calling a generation or editing
   tool.
5. Separate proof, identity, explanation, atmosphere and utility. Preserve
   strong owned media as primary.
6. If `$cinematic-scroll-director` is active, read its continuity contract and
   treat the result as one directed image system.

## Choose the mode

### `concept-frame`

Use before direction lock when an image can cheaply expose whether the proposed
website is desirable, product-specific and coherent. Typical triggers are a
greenfield visual world, an image-led or cinematic experience, or a substantial
redesign whose composition and material language remain unresolved.

A concept frame is a disposable visual hypothesis. It may guide the interface,
but it is not factual proof, a production asset, a responsive specification or
evidence that the design is implementable. Do not add it to an Asset Plan as a
production-ready file unless it later passes a separate `production-asset`
decision and review.

### `production-asset`

Use after the direction defines a critical non-proof visual role such as a key
visual, illustration, texture, 3D still, transition layer or supporting brand
asset. The output must survive placement, crop, truth, provenance, fallback and
delivery review.

Skip either mode when real assets already carry the direction. Do not replace
distinctive user photography, exact product state or evidence merely because a
synthetic alternative looks polished. When a site genuinely needs real-world
documentary or venue photography (dishes, sourdough loaves, physical workshops,
interiors, neighborhoods) rather than surreal/stylized art direction, prefer
fetching local licensed stock photos (`CC0` / `CC BY` / Unsplash / Pexels) via
`<designpro-root>/scripts/fetch_media.mjs` (documented in
`<designpro-root>/references/media-sourcing.md`) and reserve AI generation for
art-directed hero textures, concept frames, and studio object renders.

## Route the available image capability

Inspect the host's actual image-generation and editing capabilities. When a
dedicated image skill such as `$imagegen` is available, read it before invoking
its tool. Use the strongest appropriate current quality and size supported by
the host and task; keep provider and model names out of the durable design
contract. For an edit, pass the real target images through the tool's supported
reference mechanism.

Do not invent an unavailable tool or block the project around one. If no
suitable capability exists, return a precise visualization brief and route the
checkpoint to a coded representative slice.

Apply the configured policy in both modes:

- `auto-when-needed`: generate when the chosen mode and brief justify it;
- `approval-required`: prepare the brief and pause before generation;
- `forbidden`: use owned assets, typography, CSS, SVG or a coded checkpoint.

## Produce a concept frame

1. Define what the frame must decide: page promise, primary action, governing
   composition, authored anchor, visual world, information density or another
   consequential uncertainty.
2. Build a bounded visualization brief from real product meaning. Include the
   audience, viewport, page or screen state, actual short copy or representative
   data needed to judge hierarchy, focal sequence, type roles, material and
   imagery language, available assets, desired feeling, truth boundary,
   implementation constraints, responsive priorities and rejection triggers.
   When governed traceability is selected, use Generation Brief schema 1.1.0
   with `use_case: concept-frame`; choose `illustrative-source-copy` only for
   source-verified interface text.
3. For a new project, begin with one establishing composition or north-star
   frame. Generate two or three materially different variants only when a real
   unresolved choice or the user asks for them. Never impose a quota; do not treat any candidate or family count as a quality gate.
4. For an existing project, first capture the real desktop/mobile state. Use it
   and owned assets as primary references, then state explicit `preserve` and
   `change` lists. Make bounded reference-based edits. A style reference may
   influence an abstract quality, but may not replace the product reference or
   transfer another site's protected signature.
5. A concept frame may contain short real headings, labels or interface copy so
   hierarchy can be judged. Treat generated lettering as illustrative: verify
   every word against source content and recreate it as semantic text in code.
   Never let invented claims, metrics, prices, testimonials or product states
   enter the concept.
6. For a multi-page experience, test the decisive page first. After selecting a
   parent, use it as a reference for only the secondary or mobile frames needed
   to test continuity. Represent a long page with a small linked set of key
   frames rather than one enormous generated screenshot.
7. Inspect the actual output once without its prompt or rationale. Record the
   product, action, focal order, memorable anchor and generic cues that can be
   perceived from the image alone. Then compare it with the brief across visual
   desire, product clarity, authored specificity, feasibility and responsive
   plausibility. Invoke `$critique-web-design` when independent judgment would
   change selection.
8. Reject the frame when it merely satisfies category nouns, needs explanation
   to reveal its governing idea, hides proof or action, copies a recognizable
   signature, or depends on implausible layout, type, media or interaction.
9. Issue one bounded edit at a time with explicit `preserve`, `change` and
   rejection triggers. Stop an exhausted lineage rather than polishing its
   surface indefinitely.
10. Return the selected image labeled `concept-only`, the rejected candidates,
    observed limitations and the implementation translation below. Locking the
    direction does not approve any concept pixels for production use.

## Translate the selected concept into code decisions

Extract the relationships that made the frame work:

- content hierarchy and reading path;
- grid, overlap, scale, whitespace and intentional exceptions;
- display, reading, metadata and control typography roles;
- color roles, surfaces, borders, texture, depth and lighting cues;
- owned, generated and code-native media duties;
- interaction and motion intent, including static and reduced-motion states;
- desktop/mobile transformation and crop priorities;
- exact elements, approximate qualities and impossible or unsafe details.

Pass the concept and this translation to `$route-web-execution`. The next gate
is a coded critical slice compared with the frame by visual intent, not a
pixel-for-pixel imitation.

## Produce a production asset

For each production family:

1. Write a concise brief with business link, audience effect, asset role,
   placement, composition, focal subject, negative constraints, truth boundary,
   text-safe areas, crop plan, responsive outputs, acceptance tests and
   rejection triggers. Use `.designpro/generation/briefs/<brief-id>.json` only
   when governed traceability controls a named risk. For schema 1.1.0, set
   `use_case: production-asset`.
2. Under `approval-required`, record the user's authorization; parent approval
   is not a substitute.
3. Keep logos, headings, interface text and unverifiable claims out of generated
   production pixels.
4. Inspect role and composition recognition, truth, artifacts, false
   implications, brand fit, text-safe area, intended placement and responsive
   crops. Use unaided category recognition only when the image itself must
   explain the product or context.
5. Reject the family when none meets the brief. Issue bounded edits with
   `preserve`, `change` and rejection triggers.
6. Freeze a structured Visual Iteration only when lineage, delegation or
   production approval must be audited. Otherwise retain the selected file,
   brief and rejection notes in the compact Direct Build report.
7. When rights, provenance, delegation or release risk selects governed
   traceability, record `.designpro/generation/receipts/<receipt-id>.json`,
   output and prompt hashes, tool profile, parent review, disclosure,
   derivatives and fallback. Set `approval_scope` to `prototype` or
   `production`; a promising concept frame remains prototype-only.
8. Add only production-approved outputs to the compact asset ledger or governed
   Asset Plan.

For a cinematic series, approve one establishing frame first, then derive the
remaining scene family with locked subject identity, palette, lens language,
light direction, atmosphere, material cues and background geography. Define
foreground, midground, background, atmosphere, poster and responsive-crop
roles. Preserve high-resolution masters separately from AVIF/WebP delivery
derivatives. Reject a strong isolated frame when it breaks continuity. AI video
is not a base medium; integrate only user-provided, rights-cleared video as an
optional bounded layer.

## Delegate safely

When subagents are available and project policy permits delegation, choose a
capable model and reasoning level under the host/project profile for one
self-contained visual family. Pass only the approved brief and required source
assets. Do not delegate product strategy, proof classification, rights approval
or final acceptance.

The parent Design Director must inspect the actual images and may reject every
candidate. A producer does not approve its own output, and an agent completion
message is not visual evidence. Direct Build does not need a model receipt for
ordinary creator-owned work.

## Protect truth

Never generate a customer, employee, testimonial, award, metric, product result,
clinical outcome, real place or live interface and present it as real proof.
Illustrative and demonstrative media must remain in non-proof roles and carry a
clear disclosure when confusion is plausible.

Treat a plausible synthetic residence, clinic, hotel, school, workplace or
other decision-bearing environment as a synthetic place even when no person is
visible. If a reasonable viewer could mistake it for the actual location,
reject generation and require owned or rights-cleared real media.

## Hand off

In `concept-frame` mode, return the frame, blind review, direction decision and
implementation translation to `$direct-web-design` and `$route-web-execution`.
In `production-asset` mode, return approved paths, rejected candidates,
receipts when selected, derivatives, budgets, alt treatment, missing-media
behavior and unresolved tasks to `$plan-web-assets`.

Validate a structured governed bundle only when one is used:

```text
<designpro-root>/scripts/validate_artifacts.py <project>
```

Do not implement the full page until the Design Director reviews the essential
visuals or coded checkpoint. A formal Asset Gate is required only when a named
actual risk needs that control.
