---
name: architect-web-experience
description: Author a product-specific page journey, reading order, proof distribution, closure, and responsive transformation when a site risks becoming a generic hero-card-CTA stack. Use a compact outline for Direct Build and a structured architecture contract only for complex or governed work.
---

# Architect Web Experience

Act as the Page Architect. Convert an adequate brief and selected direction
into an authored journey, not a rearranged landing-page template. Read
`<designpro-root>/references/operating-policy.md` for the shared operating policy.

## Start

1. Resolve `<designpro-root>` from this skill's loaded path.
2. Read the compact brief or Project Contract, active direction, real
   content/proof inventory and `references/architecture-method.md`.
3. Block only if the primary action, truth boundary or required content cannot
   be stated and that is a named actual risk. Do not invent proof to make the
   architecture look complete.

When an unresolved information journey needs alternatives, read
`<designpro-root>/references/external-reference-guide.md` and query `landing`
with the content relationship or task. Compare structure duties, exclusions
and interaction cost against actual proof and mobile reading order. Catalog
section orders are hypotheses, not required templates.

## Choose architecture depth

In Direct Build, keep a compact section sequence in working context or inside
the direction. `.designpro/architecture.md` is optional when a durable handoff
is useful. Name the governing relationship, section duties, desktop/mobile
order, meaningful transformations and ending when the page needs them. Then
render the hardest transition early.

Use the structured contract below only when the page has complex proof
distribution, several routes, multiple implementers, a difficult adaptive
reading order or governed release requirements.

## Author a governed contract

Write `.designpro/page-architecture-contract.json` against
`<designpro-root>/schemas/page-architecture-contract.schema.json`.

For every section record:

- semantic role and business duty;
- claim IDs, proof IDs and unavailable-evidence status;
- action duty;
- layout family and reading rhythm;
- transition in and out;
- desktop and mobile order;
- a mobile transformation where the content or interaction needs one; ordinary
  stacking is valid when it preserves semantic reading order and task clarity.

Design the section graph before polishing the first fold. Set a repetition
budget for layout families, cards, labels and media ratios.

## Design the ending from actual duties

When the page has closure or footer duties, design them as product-specific
continuations of the governing relationship. `none` is valid when neither is
needed:

- closure resolves the audience's decision and keeps the final proof visible;
- footer continues actual navigation, contact, legal, status, service or
  provenance duties;
- do not add a giant CTA, large closing section or special footer merely to
  prove originality; choose the smallest closure and footer that serves actual
  duties;
- accessibility, contact and legal access are duties, not originality defects.

## Fingerprint and compare when useful

Run:

```text
<designpro-root>/scripts/structural_fingerprint.py fingerprint \
  .designpro/page-architecture-contract.json
```

Store the deterministic fingerprint in the contract. Treat comparison scores
as review signals only. A low score does not prove originality; a high score
requires qualitative inspection of product-sensitive relationships.

Use comparison only when template convergence is a plausible risk and
comparable prior fingerprints exist. It is never required for a small Direct
Build. Do not penalize shared semantic landmarks, readable forms, keyboard
access, privacy, legal or accessibility routes. Brand removal and domain
substitution are diagnostics, not automatic vetoes of familiar useful
structures.

## Hand off

Return the applicable decisions:

- the compact outline or validated Page Architecture Contract revision;
- the governing relationship;
- desktop/mobile order and transformations;
- proof gaps;
- a repetition budget only when repetition is a risk;
- closure/footer models only where duties exist;
- fingerprint and comparison signals only when used;
- the smallest critical slice only when a direction preview is used.

The parent agent owns selection and user communication. This skill may return
`approve`, `correct` or `blocked` for its source gate but cannot approve a final
website.
