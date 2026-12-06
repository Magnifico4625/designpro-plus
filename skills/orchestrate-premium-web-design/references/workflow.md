# Process-weight routing

## Principle

DesignPro+ produces a strong rendered website, not a dossier about one. Add
process only when it changes a decision, protects a real risk or coordinates
separate owners. Read `<designpro-root>/references/operating-policy.md` for
the shared operating policy. An adequate user brief and session authorization are
operative inputs; do not recreate them as a Project Contract or ask again
unless a named actual risk requires an answer.

## Mode selection

| Signal | Direct Build | Governed Production | Studio |
|---|---:|---:|---:|
| clear user direction or test | default | no | no |
| explicit cinematic request | default, with cinematic skill | when production risk requires | only if alternatives requested |
| real proof, regulated claims or rights risk | possible for a bounded section | preferred | no automatic effect |
| many routes, states or implementers | possible when still simple | preferred | no automatic effect |
| user requests several independent concepts | optional rough alternative | possible | preferred |
| user requests blind creators and formal selection | no | no | required |

When uncertain between Direct and Governed, start Direct and escalate only when
a concrete risk appears. Never start Studio by inference.

## Direct Build evidence

Figma is an optional checkpoint medium after a request or acceptance; read
`<designpro-root>/references/figma-collaboration.md`. It does not change the
operating mode. A concept-only task ends at the reviewed editable draft and
actual links. The runnable implementation and browser checks below apply
when website implementation is part of the task.

Required:

- compact brief and one authored direction guided by
  `<designpro-root>/references/direct-build-craft.md` (fast-path: 2–3 core
  files and 0–1 optional lookup);
- one early visual checkpoint (`concept-frame`, screenshot-led redesign frame,
  requested editable Figma draft or `design_lint.mjs --render --stage hero`);
- coherent assets or bespoke SVG/Canvas/live UI when raster is off;
- runnable implementation;
- deterministic `design_lint.mjs --render` (`--before`/`--kept` on redesigns)
  plus desktop/mobile rendered inspection;
- concise limitations and optional closing `Material Ask` in chat (never
  defensive disclaimers in page copy).

Optional durable files:

- `.designpro/direct-brief.md`;
- `.designpro/direct-build-report.md`.

Do not create empty structured artifacts to prove that a gate was considered.

## Governed gate rule

A gate belongs only when it controls a named risk:

| Gate | Keep when |
|---|---|
| Project Contract | product truth, proof, scope or authority is disputed or consequential |
| Multiple directions | a material unresolved choice exists |
| Asset Plan | rights, provenance, proof, costly generation or complex derivatives matter |
| Direction Decision | several owners need an auditable selection |
| Page Architecture Contract | route/section graph and adaptive reading order are complex |
| Build Receipt | implementation crosses owners or release boundaries |
| QA Manifest | multiple required states need reproducible evidence |
| Design Critique | release accountability or independent judgment is required |
| Correction Receipt | fixes must be traced across people or revisions |

Skipping an irrelevant gate is correct behavior.

For Direct Build, one direction is sufficient. For governed work, multiple
directions require a material unresolved choice, not a quota. A reusable
execution recipe is helpful evidence, not an admission gate: a bounded
project-local implementation may proceed with its ordinary truth, rights,
semantic, keyboard and runtime duties. Recipe promotion is a separate review.

## Creative loop

Use this order:

`meaning -> provisional direction -> optional image concept -> direction lock
-> critical code slice -> rendered comparison -> complete build ->
risk-proportionate QA`

Do not postpone visual judgment until after the full page is implemented.

For image-led and cinematic work:

`narrative -> establishing frame -> continuity approval -> derived series ->
motion -> renderer`

Technology follows the approved visual ambition.

## Evidence rules

- A screenshot proves appearance in one captured state, not semantics,
  performance or cleanup.
- A validator proves artifact consistency, not creative quality.
- A build proves compilation, not the rendered experience.
- Unknown facts remain unknown, but low-risk unknowns do not require a contract
  ceremony before prototyping.
- Generated media remains non-proof.
- A concept frame proves one visual hypothesis, not production feasibility,
  responsive behavior or exact interface content.

## Escalation and de-escalation

Escalate Direct to Governed when proof, rights, accessibility, performance,
state complexity, ownership or release consequences exceed the lightweight
route.

De-escalate when documents and specialists no longer affect decisions. Keep
their useful conclusions and stop producing ceremony.
