---
name: orchestrate-premium-web-design
description: Direct and build distinctive premium websites through a visual-first route, optional image or requested editable Figma concepts, risk-triggered governed production, and explicit Studio exploration. Use for new websites, substantial redesigns, collaborative visual planning and rendered design correction. Match process weight to project risk.
---

# Orchestrate Premium Web Design

Create the strongest credible rendered result with the least process that
protects it. Treat contracts, specialists and validators as risk controls, not
as the creative product. Reach a visual checkpoint early.

## Start

1. Inspect the target repository, instructions, framework, content, assets and
   current state.
2. Read `references/workflow.md`.
3. Form a concise project hypothesis from the provided brief, real content,
   assets, brand and hard constraints. Treat adequate session authorization as
   authority to continue; do not require a second confirmation or an artifact
   merely to restate it.
4. Ask only about a named unresolved risk that would materially change product
   truth, rights, direction or delivery. State bounded assumptions for the
   rest.
5. Choose one operating mode before producing artifacts.

## Choose process weight

When discussing a new direction or substantial redesign, offer once to sketch
an editable Figma concept and refine it together, in the user's language.
After a request or acceptance, read
`<designpro-root>/references/figma-collaboration.md` and use the official optional
connection. Do not ask again if the user already chose it. Skip the offer for
a small fix, a declined option, explicit code-first/autonomous delivery or
external-service prohibition. An unanswered offer does not authorize Figma
writes and must not block independently useful work. Figma preserves the
current process mode.

### Direct Build — default

Use for a clear brief, test, prototype, campaign page, small-business landing,
portfolio, focused redesign or explicit visual direction. It is also the
default when the user asks to see a working result rather than alternatives.

**Direct Build Fast-Path (v1.3.1):** read only this file and
`<designpro-root>/references/direct-build-craft.md` (keeping core reads to 2–3
files total; add `<designpro-root>/references/media-sourcing.md` when sourcing
photos), perform at most `0–1` optional reference/knowledge lookup when
genuinely needed, pick a distinct light or dark Hero Composition Geometry
instead of repeating either `50/50` or a `Full-Bleed Dark Scrim + 3-col dock`
mold, source stock photos locally via `scripts/fetch_media.mjs` with
`decoding="sync"` on hero LCP images (never Pinterest/social hotlinks), restrain
inline SVG on photo-backed sites to icons and genuine `data-chart` visuals
rather than hand-drawn pseudo-maps or toy gauges, keep Playwright checks to
`2–3` `--render` passes (`hero` -> full -> optional batch-fix verify), and
place missing photo/metric needs in a closing chat `Material Ask` rather than
inside page copy.

Direct Build uses one direction and one continuous creator-owned loop:

`brief -> provisional direction -> optional concept frame -> direction lock ->
coherent assets -> hero slice + lint -> complete build -> design_lint + render
review`

Do not require multiple directions, specialist delegation, schemas, receipts,
hashes, cross-project comparison or a full QA matrix unless a named actual
risk specifically needs one. One direction is sufficient.

### Governed Production — risk-triggered

Use when the result carries real proof, regulated or sensitive claims,
significant rights or provenance risk, many routes/states, costly asset
production, multiple implementers, a production migration, strict
accessibility/performance obligations or a consequential release.

Name the actual risk before adding a contract or gate, and use only the
smallest control that changes that risk. Skip a gate when it cannot change the
decision.

### Studio — explicit only

Use only when the user explicitly requests several independent concepts,
blind alternatives, a formal selection process or specialist studio
orchestration. A new site, an open brief, a premium ambition or a large budget
does not activate Studio by itself.

Studio may use blind directions, the loopback preview and an independent
critic. The bundled preview accepts exactly four candidate routes when used;
that tool limitation does not require four concepts or a preview. The parent
remains the Design Director and only user-facing selection and release
authority.

## Direct Build workflow

### 1. Compact brief

Keep the working brief in the plan or write `.designpro/direct-brief.md` when a
durable handoff is useful. Record:

- product and primary action;
- audience and trust boundary;
- content/assets available;
- visual ambition and emotional target;
- responsive, accessibility and performance hard limits;
- explicit assumptions.

Do not create a full Project Contract merely to restate a clear user request.

### 2. Form one provisional direction

Invoke `$direct-web-design` in Direct Build mode. Produce one concrete
provisional direction with an authored anchor, composition, type, imagery,
motion and mobile behavior. Create a second rough alternative only when one
unresolved choice would materially change the result. Lock the direction after
its visual checkpoint survives review.

When an unresolved design or implementation decision benefits from the broad
external corpus, read `<designpro-root>/references/external-reference-guide.md`
and retrieve a few entries in the relevant domain. Use fonts/icons for concrete
asset needs, structures/styles for options, and UX/stack references for named
risks. The external lookup is optional and scoped; it neither selects a
category preset nor adds a required checklist or specialist stage.

An explicit request for cinematic scrolling activates
`$cinematic-scroll-director` immediately after hard blockers are checked. Do
not make the user re-prove that desire through direction scoring. Build the
narrative and visual world before selecting the renderer.

An explicit request for Three.js, WebGL, R3F, an interactive 3D product,
spatial map, configurator or authored 3D world activates
`$direct-production-3d` after product-truth, rights and essential-semantic
blockers are checked. Explicit intent starts the specialist; it does not waive
its cheaper-alternative or no-go gate. Generic particles, shaders,
postprocessing or scroll motion do not activate it by themselves.

An explicit request for D3, a bespoke thematic map, hierarchy, force/network
diagram or dense custom data interface activates `$direct-data-visualization`
after data provenance, rights and essential-semantic blockers are checked. It
may choose SVG, Canvas or a dedicated geospatial engine and may return no-go;
it does not automatically escalate to 3D.

### 3. Choose and review the visual checkpoint

Reach the fastest honest view of the intended experience before writing the
whole page:

- When the user chose Figma, build and visually review native editable frames
  through `<designpro-root>/references/figma-collaboration.md`. If only a
  concept was requested, deliver the reviewed draft and links; implementation
  follows only when requested or already authorized.
- For a new project whose composition, imagery or material world is important
  and unresolved, invoke `$produce-web-visuals` in `concept-frame` mode when an
  image-generation capability is available and policy permits it.
- For an existing project, capture its real desktop/mobile state, state
  `preserve` and `change`, and use those captures as the primary references for
  a bounded redesign frame.
- For a mature design system, local change, data-heavy UI, interaction-first
  concept, unavailable generator or forbidden generation, render the hero or
  hardest representative scene in code.

Do not generate merely because the tool exists. In Direct Build, prefer one
north-star frame plus controlled variants over unrelated candidates. Create
two or three directions only for real uncertainty or an explicit request. For
a long page, use a small linked set of key frames rather than one enormous
generated page. For cinematic work, approve the visual world before deriving
the series.

Inspect a concept frame once without its prompt or rationale. Identify the
perceived product, primary action, visual anchor and generic cues, then compare
it with the brief. Reject or revise it when desire, product clarity, authored
specificity, feasibility or mobile implications fail. A concept frame can lock
the direction; it remains concept-only and cannot become proof, a production
asset or a pixel-perfect specification by implication.

When several related pages or a handoff make drift likely, record the direction
that survived this checkpoint in `.designpro/design-language.md` as described
in `<designpro-root>/references/design-language-memory.md`. Record page-specific
departures only when needed. A focused single page needs no file by default.

### 4. Plan only consequential assets and structure

Keep a short asset ledger in the parent when the set is small and known.
Invoke `$plan-web-assets` only for consequential rights, proof, generation,
responsive derivatives or missing-media behavior.

Invoke `$architect-web-experience` only when the page risks becoming a generic
section stack, has a complex proof journey, multiple routes or a demanding
desktop/mobile reading-order transformation. Otherwise record the section
sequence, governing relationship and ending directly in the direction.

### 5. Translate the direction and build a critical slice

For straightforward static or single-page Direct Builds, execute directly from
`<designpro-root>/references/direct-build-craft.md` without redundant specialist
hops. Invoke `$route-web-execution` when renderer routing, multi-layer
motion, or framework trade-offs need deeper guidance. Select the minimum
technology that fully preserves the intended ambition. Do not lower the
ambition merely to choose a lighter stack.

When the checkpoint is an image, extract its implementable hierarchy,
composition, type roles, material system, media behavior, motion intent and
responsive priorities. Build the hero or hardest representative slice first,
lint and capture it (`design_lint.mjs --render --stage hero`) at desktop and
mobile, and compare visual intent with the selected frame. Correct the largest
gap before expanding the rest of the experience.

Then build the complete experience.

Keep semantic structure, CTA, responsive behavior, reduced motion and failure
fallbacks intact. Keep HTML free of defensive missing-proof disclaimers; report
helpful absent photos or metrics in a short closing `Material Ask`. For
cinematic work, follow its scene, continuity, renderer, lifecycle and
adaptive-route contracts.
For production 3D, follow the selected pattern, semantic state, renderer,
asset provenance, budget, lifecycle and fallback contracts. When cinematic
scroll owns the page, it supplies the single normalized clock and the 3D
director owns only the spatial runtime mapping.

### 6. Inspect, correct and stop

Run deterministic static and rendered verification first (using fast static
`node <designpro-root>/scripts/design_lint.mjs <target>` during edits and
capping `--render` runs to `2–3` checkpoints total: hero + full + optional batch
verify):
`node <designpro-root>/scripts/design_lint.mjs <target> --render --screenshots <qa-dir>`
(plus `--before` / `--kept` snapshots for redesigns). Fix every `Floor` failure
(including blocked media origins), weigh advisory `Reflex` findings honestly
without sacrificing product-native dark UI or localized typography, and inspect
desktop/mobile screenshots manually.
Always check console/build health, primary action, keyboard, focus, overflow,
reduced motion and missing critical media. Add runtime, performance or fallback
cells only when the implementation creates those risks.

Fix visible Critical/High failures and the strongest genericity problem in the
same creator-owned loop. Invoke `$critique-web-design` only when the problem
persists, independent judgment is useful or release risk requires it. Do not
manufacture a Correction Receipt for a simple iteration; record commands,
evidence, limitations and corrections in
`.designpro/direct-build-report.md` when a durable report is useful, and append a
concise 2–3 line `Material Ask` if real user assets would elevate the result.

## Governed Production workflow

Apply the full chain only as required:

1. Project Contract for product truth, proof, scope and constraints.
2. Two or three directions only when genuine uncertainty justifies comparison.
3. Reviewed visual checkpoint for every actual finalist.
4. Asset Plan when rights, provenance, proof or production dependencies matter.
5. Direction Decision when selection must be auditable.
6. Page Architecture Contract for complex whole-page structure.
7. Build Receipt for multi-party or consequential implementation.
8. QA Manifest for the declared risk matrix.
9. Design Critique and Correction Receipt for release accountability.

Validate structured artifacts with
`<designpro-root>/scripts/validate_artifacts.py`. A validator confirms
consistency, not design quality.

## Studio workflow

When explicitly authorized:

1. Set comparison and delegation boundaries. When independent creators or
   auditable comparison need a formal plan, select `studio-plan` with that risk
   in `workflow.required_artifacts` and freeze `.designpro/studio-plan.json`.
2. Give blind creators the same product truth and distinct structural mandates.
3. Require one direction and one critical rendered slice from each creator.
4. Use `<designpro-root>/scripts/studio_preview.py` only for self-contained
   revision-bound comparison with exactly four routes. That is a tool limit,
   never a mandatory creativity count; use another bounded format for a
   different explored set.
5. Let an independent critic narrow the set; the parent may reject all.
6. Present finalists neutrally and let the parent/user select or redirect.
7. Continue through Governed Production only for gates relevant to the selected
   direction.

When the selected direction is cinematic, a Cinematic Experience Director may
own narrative, scene direction, continuity, image prompts, motion,
implementation brief, budgets and cinematic QA. The Design Director may reject
the route and retains final authority.

## Progressive specialist routing

- `$direct-web-design`: direction or a real unresolved alternative.
- `$cinematic-scroll-director`: explicit or selected cinematic storytelling.
- `$direct-production-3d`: explicit 3D or an approved spatial-runtime direction.
- `$direct-data-visualization`: explicit D3 or an approved bespoke data-visual direction.
- `$produce-web-visuals`: concept frames and essential non-proof visual production.
- `$plan-web-assets`: consequential assets, proof, rights and derivatives.
- `$architect-web-experience`: complex or genericity-prone page architecture.
- `$route-web-execution`: implementation and renderer selection.
- `$audit-web-experience`: risk-proportionate rendered verification.
- `$critique-web-design`: compact creative correction or governed release
  verdict.

Do not invoke a specialist merely because it exists.

## Non-negotiable quality boundaries

- Read `<designpro-root>/references/operating-policy.md` for the preview
  operating policy. Historical admission records explain prior evidence; they do not add
  new Direct Build ceremony.
- Do not copy a reference site's identity, media or signature composition.
- Do not fabricate proof or present generated media as factual evidence.
- Preserve semantic content, primary action, mobile composition, keyboard
  access, reduced motion and critical fallbacks.
- Inspect the rendered result; a good plan and passing build are insufficient.
- Do not call generic cards, gradients, oversized type or scroll reveals
  premium.
- Keep user-approved ambition primary; use governance to protect it, not dilute
  it.
- Prefer a reusable execution recipe when it fits. A project-local bounded
  solution remains valid when no recipe fits; admitting or promoting a recipe
  is separate work.

## Completion by mode

- **Figma concept only:** the requested editable draft has been visually
  reviewed, actual file/selection links are provided and limitations are stated.
  Do not declare a website built from a canvas concept alone.
- **Direct Build:** the requested experience works, the desktop/mobile render
  has been inspected, relevant hard states pass, and known limitations are
  stated.
- **Governed Production:** required contracts, evidence and release findings
  are complete for the declared risks.
- **Studio:** the user has selected or redirected a finalist and the selected
  result has completed the appropriate Direct or Governed route.
