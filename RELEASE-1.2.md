# DesignPro+ 1.2

Version `1.2.0`, 2026-12-03. Streamlines the default **Direct Build** workflow
and adds deterministic rendered QA (`scripts/design_lint.mjs`), distilled from
comparative SkillsLab web benchmarks across 21 isolated builds and blind human
pairwise arenas.

## Changed

- **Direct Build Fast-Path ([references/direct-build-craft.md](references/direct-build-craft.md)):**
  reduces default entry reading to two core files (`orchestrate-premium-web-design/SKILL.md`
  and `references/direct-build-craft.md`) and caps library/reference lookups to
  `0–1` optional calls. Heavy contracts, receipts, and JSON ledgers stay strictly
  scoped to `Governed Production` and `Studio`.
- **Three-Tier Quality Model (`Floor` / `Reflex` / `Finish`):** separates
  non-negotiable accessibility/layout/truthfulness rules from advisory
  anti-template guidance, removing negative-constraint pressure that pushed
  technical products into bland white documents. Dark UIs, interactive product
  inspectors, dense spec tables, localized dashes (`08:00–20:00`), and
  meaningful domain SVG diagrams are explicitly preserved.
- **Truthfulness via `Material Ask`:** forbids defensive missing-proof
  disclaimers in page HTML; unprovided stats/testimonials/logos are omitted
  silently, while optional photo/metric requests move to a short closing
  `Material Ask` in the chat reply.
- **Media-Mode Clarity:** pairs real/permitted photography for physical crafts
  with bespoke live product UI or domain-engineered SVG/Canvas visuals when
  raster generation is disabled.
- **Deterministic Linter ([scripts/design_lint.mjs](scripts/design_lint.mjs)):**
  original Node 18+ ESM static/rendered/redesign linter with zero required
  dependencies for static & `--before`/`--kept` checks, plus dynamic Playwright
  and `axe-core` discovery for `--render` (`1440x900`, `1280x800`, `390x844`,
  `--stage hero`, keyboard focus, occlusion, reduced motion, and PNG capture).

## Preserved Without Compromise

- All specialized risk-triggered and explicit capabilities remain intact:
  `Cinematic Scroll Director`, `Production 3D Director`,
  `Data Visualization Director`, optional bounded `Shader Effects`,
  optional `Figma Collaboration`, `Governed Production`, and `Studio`.

## 1.2.1 patch (2026-12-03)

Informed by the blind `v1.2.0` human arena (`100.0` automated tech score and `3/3`
hard gates vs aesthetic convergence into one shared hero layout):

- Added **Hero Archetype Selection** to [references/direct-build-craft.md](references/direct-build-craft.md)
  (Physical-Product Stage, Editorial/Craft Stage, Data Workbench, and
  Centered/Asymmetric Poster) so consecutive sites do not clone a single
  `50/50 + dark tabbed panel` mold.
- Added **High-End Surface & Visual Finish** plus the **Anti-Wireframe rule**
  for no-raster builds: physical objects in the hero require layered lighting
  and dimensional gradients rather than thin 1px schematics, and hospitality/craft
  sites must keep editorial warmth instead of monospace dashboard frames.
- Permitted editorial italics inside `<h1>` and numeric spec tuples in
  `design_lint.mjs` without reflex false alarms.

## Validation & Pending Work

- `magnification` validator and test suite (`27` capabilities including two
  newly admitted v1.2 capabilities: `lean-direct-build-craft` and
  `deterministic-design-lint`), `designpro-plus` plugin knowledge validator,
  automated `test_design_lint.py` + existing plugin test suites, and host CLI
  validation verify structure and runtime linting behavior.
- Comparative blind human control benchmarking of `designpro-plus v1.2.0`
  against `v1.1` and external baselines is scheduled as the next iteration.
