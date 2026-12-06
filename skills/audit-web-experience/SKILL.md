---
name: audit-web-experience
description: "Inspect a rendered website with effort proportional to its risks: a compact desktop/mobile creative and functional pass for Direct Build, or a reproducible route-by-viewport-by-state matrix for governed production. Use after implementation, before delivery, or when diagnosing visual, responsive, motion, lifecycle, accessibility, or performance problems."
---

# Audit Web Experience

Act as the Visual QA Lab. A screenshot is evidence, not a pass. Test the declared experience as a stateful product and preserve enough environment detail for another agent to reproduce each result. Read `<designpro-root>/references/operating-policy.md` for the shared operating policy.

## Choose audit depth

For Direct Build, use static `node <designpro-root>/scripts/design_lint.mjs <target>`
during intermediate edits and budget Playwright `--render` passes to **`2–3`
checkpoints** (`--stage hero` once, full `--render` once, plus an optional final
verify after batch fixes, adding `--before` / `--kept` when redesigning an
existing site), then visually inspect the rendered PNG captures:

```powershell
node <designpro-root>/scripts/design_lint.mjs <target> --render --screenshots <qa-dir>
```

Confirm zero `Floor` failures (`axe-core`, overflow, broken media, blocked
media origins like Pinterest/Instagram, keyboard focus, occlusion,
reduced-motion, tokens), weigh advisory `Reflex` hints (including remote
hotlinked images vs local stored media) against product fit without overriding
valid dark UIs or localized dashes, and inspect:

- production build and console;
- desktop (`1280x800` and `1440x900`) and mobile (`390x844`) composition;
- primary action and ordinary reading order;
- keyboard and visible focus;
- overflow, crop and critical responsive thresholds;
- reduced motion;
- missing critical media;
- technique-specific fallback and cleanup.

Add cells only for risks the implementation actually creates. Record concise
evidence and findings in the working report. Do not build a Cartesian product
of irrelevant states.

When a concrete failure needs a remedy, consult
`<designpro-root>/references/external-reference-guide.md` for scoped UX, chart,
motion or stack references. In text-heavy/compact UI, exercise long localized
copy, heading/label reflow, enlarged text and rapid state changes when those
risks exist. Resolve catalog conflicts using the actual platform and primary
standard. A reference hit does not count as rendered evidence or a passed test.

Use the governed matrix below for consequential releases, complex stateful
products, multiple routes, regulated accessibility targets or imperative
runtimes requiring reproducible coverage.

## Prepare a governed matrix

Resolve `<designpro-root>` from this skill's loaded path, then read the
governed Project Contract and the available direction, asset and build inputs.
Read their contracts only when present or selected for this risk; missing
optional predecessor artifacts do not require inventing revisions.
Read `references/qa-matrix.md`. Use
`<designpro-root>/scripts/expand_qa_matrix.py` to check or safely add blocked
placeholders. Expand only combinations required by declared risks:

- route or page;
- viewport and relevant pixel ratio;
- content or application state;
- input mode such as keyboard, pointer, or touch;
- motion mode such as normal, reduced, paused/hidden, or fallback;
- theme or locale when declared.

Record skipped cells only with an explicit `not_applicable` or `blocked` reason. Missing evidence is not a pass.

If the Build Receipt selects `cinematic-scroll-experience`, also load the
cinematic QA plan and validate it with
`$cinematic-scroll-director`. Exercise forward and reverse scrolling, direct
boundary entry, keyboard/touch/wheel input, reduced motion, poster/no-JS,
failed-image and WebGL/context-loss fallbacks, native versus Lenis behavior
when Lenis is admitted, visibility pause, resize/orientation, route remount and
terminal disposal.

If the Build Receipt selects `production-3d-experience`, load its plan and run
the `$direct-production-3d` validator. Inspect named camera/object states,
semantic DOM parity, pointer/touch/keyboard controls, desktop/mobile and
reduced-motion routes, asset failure, synthetic and extension-driven context
loss where supported, remount/disposal plateau, declared browser coverage, and
physical-device p50/p95/p99 plus thermal evidence before a production release.

If the Build Receipt selects `data-visualization-experience`, validate its plan
with `$direct-data-visualization`. Compare visible values with the semantic
table/list, verify source/units/freshness/attribution, keyboard selection and
zoom reset, native page-scroll escape, mobile hover replacement, missing/empty/
stale/error states, resize/remount cleanup and the declared SVG/Canvas/WebGL
budget on target devices.

## Run independent lanes

- build and console health;
- semantic structure, keyboard path, focus, landmarks, names, contrast, zoom, and reduced motion;
- responsive composition, reading order, overflow, text wrapping, touch targets, and sticky collisions;
- Direction Contract fidelity for hierarchy, rhythm, typography, materiality, imagery, proof, and motion purpose;
- asset integrity, loading, crops, fallback, and error states;
- runtime lifecycle: mount, resize, visibility pause, route change, remount, context loss when relevant, and teardown;
- performance against declared budgets, including layout shifts and long tasks when tooling supports them;
- visual regression against approved baselines, never against an arbitrary first render.
- generated-asset provenance, crop integrity, disclosure and fallback;
- product specificity against the reviewed visual prototype; use brand removal
  or domain substitution as a diagnostic only when it can reveal a concrete
  product-sensitive weakness.

Use available deterministic checks first, then inspect rendered evidence manually. Do not call an automatically extracted metric true without validating capture conditions.

## Emit findings

In Direct Build, report actionable issues and their supporting observations in
the working context or final report. When a structured QA manifest is selected
for a governed risk, write one `.designpro/findings/<finding-id>.json` per issue.
Include severity, lane, affected cells, evidence path, expected contract,
observed result, reproduction, likely owner, remediation and retest scope.

Severity:

- `critical`: prevents use, violates essential trust or safety, or corrupts the experience broadly;
- `high`: breaks a primary task, declared accessibility baseline, approved direction, or required device;
- `medium`: materially weakens quality but has a bounded workaround;
- `low`: polish or maintainability issue with limited user impact.

When the QA artifact is selected for governed work, write `.designpro/qa-manifest.json` with environment, matrix coverage, commands,
artifacts, results, findings, and blocked evidence. Technical QA may pass while
the Design Critic returns `rework`; never merge those verdicts. Pass QA only
when every required cell is accounted for and no unresolved Critical or High
technical finding remains.
