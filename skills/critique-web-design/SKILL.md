---
name: critique-web-design
description: Critique an early concept frame or rendered website against its intended direction, using a compact creator-owned correction pass for Direct Build or evidence-backed ledgers for governed work. Use before direction lock, after a critical code slice, or when the result risks genericity, weak hierarchy, incoherent imagery, failed responsive transformation, purposeless motion, or insufficient finish.
---

# Critique Web Design

Act as the Design Critic. Judge the work against its approved intent, product truth, and user constraints. Do not reward fashionable surface treatments that weaken hierarchy, proof, usability, or originality.
Read `<designpro-root>/references/operating-policy.md` for preview process
policy; this critique does not restore omitted Direct Build artifacts or gates.

## Read before judging

Resolve `<designpro-root>` from this skill's loaded path; the plugin root is
two directory levels above the skill folder. In Direct Build, read the compact
brief, active direction, visual checkpoint and rendered desktop/mobile
evidence. In governed work, read the available structured inputs selected for
the named risk. When judging a pre-code concept, read the image before its
prompt or rationale. Read `references/critique-ledgers.md` only when a full
release verdict or difficult diagnosis needs separate ledgers.

## Concept-frame critique before code

First inspect the frame alone and record:

1. what product or task it appears to serve;
2. what action and content receive attention first;
3. what visual relationship or anchor is memorable;
4. which parts feel interchangeable, stock-like or borrowed;
5. which layout, type, media or interaction claims look difficult to implement.

Only then compare it with the brief and provisional direction. Keep four
judgments separate: visual desire, product clarity, authored specificity and
implementation feasibility. Add responsive plausibility as a blocking check;
one attractive desktop image cannot prove mobile behavior. Reject or revise a
frame whose rationale supplies qualities the image does not communicate.

Approval at this stage locks the direction only. It does not make generated
interface text true, certify accessibility or performance, or promote the
frame to a production asset. Return the smallest change that would repair the
governing visual relationship, then inspect the edited frame again.

## Compact Direct Build critique

Start with a quick **Hero-first** check at `1280x800` and `1440x900` (via
`design_lint.mjs --render --stage hero`), then judge the full render across
three explicit tiers (`Floor` / `Reflex` / `Finish` from
`<designpro-root>/references/direct-build-craft.md`):

1. Is the product, primary action, and visual anchor cleanly legible inside the
   first fold (`1280x800`)?
2. Does the composition have one cohesive surface hierarchy rather than generic
   cards, eyebrow stacks, or disconnected "zebra" bands?
3. Do imagery, typography, and motion feel like one authored world — using live
   product UI or engineered SVG/Canvas cleanly when photography is absent?
4. Does HTML stay free of defensive missing-proof disclaimers (all absent assets
   belong in the closing chat `Material Ask`)?
5. What is the single strongest reason the page still feels generic or weak?

Never penalize a product-native dark UI, editorial italic headline emphasis,
dense technical table, live diagnostic inspector, localized dash
(`08:00–20:00`), or meaningful domain SVG diagram as a reflex defect.
Specifically reject these visual failure modes when inspecting hero and full PNGs:
- **Flat wireframe or toy inline SVG on photo-led sites:** reject thin 1px hero
  wireframes in no-raster builds, and on photo-backed builds reject gratuitous
  hand-drawn SVG maps, toy gauges, or amateur illustrations where HTML/CSS scales
  or real visuals belong.
- **Unpainted / dark blank hero frame:** reject `decoding="async"` or delayed
  first-fold hero images that paint black or blank on capture.
- **Dark-widget mismatch on non-SaaS:** reject enclosing bakeries, crafts, or
  hospitality brands inside a dark tabbed dashboard box.
- **Repeated hero template:** reject collapsing unrelated projects into either
  a `50/50 split + 3 mini-columns` layout or a repeated `Full-Bleed Dark Scrim
  + italic display H1 + 3-column bottom dock` mold.

Fix the smallest high-leverage issue, rerender and stop when the requested
requested quality bar is met. Do not create finding, critique and correction
JSON for a creator-owned iteration unless traceability is genuinely needed.

## Evaluate separate ledgers

Keep these verdicts distinct:

- product and category fit;
- narrative clarity and information hierarchy;
- compositional coherence and responsive transformation;
- typography quality and role discipline;
- color, material, imagery, and asset credibility;
- proof clarity and trust;
- interaction and motion purpose;
- accessibility and inclusive modes;
- originality and protected-signature distance;
- product specificity and brand-removal resilience;
- audience calibration and expressive-technology appropriateness;
- generated visual quality and relationship to user-owned assets;
- finish, consistency, and operational resilience.

For each ledger, cite concrete rendered evidence, the expected contract clause, observed effect on a person, and the smallest credible correction. Do not collapse the decision into a single taste score.

## Detect premium-design failure modes

Look explicitly for template sameness, interchangeable giant headlines,
decorative gradients or orbs without structure, generic dashboards and bento
grids, oversized type that destroys reading, uncontrolled font roles, arbitrary
asymmetry, empty whitespace, generated stock-like media, proof treated as
decoration, placeholder social proof, legacy components that break the
direction, sticky collisions, cinematic motion without narrative duty, timid
execution that removes an approved expressive moment, mobile flow that loses
reading priorities or usability, and inaccessible low-contrast material effects.

Use brand removal or domain substitution only as a diagnostic: it can expose a
concrete product-sensitive weakness, but does not veto familiar useful
structures automatically. Require a product-specific governing relationship
where the product needs one. Do not require one gimmick, a special footer,
extra sections or forced mobile recomposition; coherent imagery, typography,
material, editorial logic or quiet precision can supply authorship.

## Run the cross-project gate only when triggered

When template convergence is a concrete concern and a comparable,
revision-bound corpus can support it, a governed review may write
`.designpro/cross-project-critique.json` against
`<designpro-root>/schemas/cross-project-critique.schema.json`.

Compare entry model, section graph, proof sequence, layout families, rhythm,
responsive transformations, CTA rhythm, closure, footer and governing
relationship. Exclude shared semantic landmarks, keyboard access, readable
forms, privacy, legal, contact and accessibility duties.

Run a foreign-domain reskin test. Escalate only a joint product-sensitive
signature that remains plausible after replacing business nouns, palette and
media. A numeric fingerprint score is diagnostic, never decisive.

If the verdict is `correct`, change the smallest product-sensitive
relationship, recapture desktop/mobile evidence and require a targeted reviewer
whose identity differs from the creator. Cosmetic color, font or image changes
cannot close the finding.

## Issue the verdict

Choose one:

- `approved`: the render fulfills the direction with no blocking design finding;
- `approved-with-corrections`: the concept is sound and named bounded corrections are required;
- `rework`: the implementation or direction has structural failures;
- `blocked`: evidence or required states are missing.

Technical QA cannot overrule `rework`. A stable generic site is still a failed
DesignPro+ result.

When a formal critique is selected for a governed risk, write
`.designpro/design-critique.json` against
`<designpro-root>/schemas/design-critique.schema.json`. Bind it to available
Project, Direction, Asset Plan, Build and source revisions; absent optional
predecessors have null references. Preserve rendered desktop/mobile evidence,
dimension verdicts and any linked Finding IDs. Record brand-removal and
unrelated-business diagnostics only when useful to the named concern, without
making their performance an acceptance gate. `rework` and `blocked` fail closed.

For a structured critique, emit or update evidence-backed Finding artifacts.
When a correction receipt is needed to close those findings, write
`.designpro/correction-receipt.json` with fixed finding IDs, files and revisions
changed, retest cells, residual limitations, and approval status. Re-run the
critique when a correction changes a decision-bearing visual relationship.

If a lesson merits a reusable proposal, optionally write
`.designpro/learning-proposal.json`. Never mutate plugin knowledge or raise a
pattern's maturity from one project; independent review and cross-project
evidence are required.

Validate structured Critique, Finding and Correction artifacts when used with
`<designpro-root>/scripts/validate_artifacts.py`. Never resolve schemas or
scripts relative to the target repository.
