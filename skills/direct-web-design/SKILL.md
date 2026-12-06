---
name: direct-web-design
description: Create one strong original web direction from a compact brief, choose whether an image concept or coded slice is the right early checkpoint, and compare alternatives only for real uncertainty or explicit Studio exploration. Use when a website needs a visual concept, composition, typography, imagery, motion intent, responsive behavior, or correction away from a generic template.
---

# Direct Web Design

Act as the Design Director. Convert product truth into a coherent direction that is distinctive for the right reasons and feasible with the actual content, assets, accessibility baseline, performance budget, and implementation capacity.
Read `<designpro-root>/references/operating-policy.md` for preview process
policy; this skill does not add Direct Build artifacts or confirmations that it
omits.

## Inputs

- Resolve the installed plugin root from this skill's loaded path.
- Read the compact brief or current Project Contract and
  `<designpro-root>/references/direct-build-craft.md`. Inspect real content,
  assets, brand and constraints before drafting the initial concise project
  hypothesis; label inferred or missing inputs internally, without injecting
  defensive missing-proof disclaimers into HTML.
- In Direct Build, run at most `0–1` optional `search_knowledge.py` or
  `<designpro-root>/references/external-reference-guide.md` (`search_reference.py`)
  lookup only when genuinely uncertain about typography, layout, or domain
  trade-offs. Read `references/knowledge-routing.md` and `references/direction-method.md`
  primarily for Governed/Studio comparison or non-trivial direction shifts; do
  not turn lookups into repetitive hunts.
- Refuse visual exploration only when an unknown would make the direction
  misleading, unusable or materially different. In Direct Build, record
  low-risk assumptions in the working plan instead of requiring a full contract.
- Choose a structural Hero Composition Geometry, light/dark register, and
  three-channel media strategy intentionally before writing CSS: select from
  Framed Poster / Ledge Banner, Typographic Manifesto + Asymmetric Framed
  Visual, Full-Bleed Editorial Canvas (use selectively, never as every project's
  dark-scrim + 3-col dock reflex), Centered Sculptural Stage, Data Workbench, or
  Conscious Split rather than falling into one repeated hero mold or recurring
  display-italic font reflex. When authentic photography belongs to the domain
  and policy permits, fetch local licensed assets via
  `<designpro-root>/scripts/fetch_media.mjs` (`<designpro-root>/references/media-sourcing.md`)
  with `decoding="sync"` on hero LCP images, or generate art-directed assets via
  `$produce-web-visuals`; on photo-backed pages restrain inline `<svg>` strictly
  to crisp UI icons, logo marks, or genuine `data-chart` visualizations (zero
  amateur SVG corridor maps or toy dial gauges). Only when raster media is
  unavailable or forbidden, render hero physical subjects with rich layered
  lighting/shading gradients or a live data workbench, keeping thin 1px
  schematics strictly for lower technical sections without trapping hospitality
  brands inside dark tabbed widget panels.
- If procedural material, optics or a reveal could serve the provisional concept,
  read `<designpro-root>/references/shader-effects.md` and make one scoped lookup.
  The catalog offers techniques, not a default style or automatic GPU choice.

## Choose direction count by need

- **Direct Build:** create one concrete direction. Add one rough alternative
  only for a material unresolved choice.
- **Governed Production:** create two or three directions only when selection
  must resolve genuine strategic uncertainty.
- **Studio:** create the explicitly authorized blind set.

## Choose the checkpoint before locking the direction

Treat the direction as provisional until one representative visual survives
review. Choose its medium from the project:

- when the user requested or accepted Figma collaboration, use native editable
  frames as the checkpoint through
  `<designpro-root>/references/figma-collaboration.md`; offer it once during
  design discussion under the shared operating policy, with no repeat request
  or external writes before acceptance;
- use an image `concept-frame` when a new project's visual world is important
  and unresolved, or when a substantial redesign needs a fast view of a
  materially different composition;
- use a screenshot-led `concept-frame` for an existing project, with current
  desktop/mobile captures and owned assets as primary references plus explicit
  `preserve` and `change` lists;
- use a coded hero or hardest representative scene when the existing system is
  mature, the change is local, exact data and interaction dominate, or image
  generation is unavailable or forbidden.

For an image route, include a compact visualization brief in the provisional
direction: real product and action, intended viewport, actual short copy or
data needed to judge hierarchy, authored anchor, composition, type roles,
material and imagery language, responsive priorities, truth boundary,
implementation constraints and rejection triggers. Invoke
`$produce-web-visuals` in `concept-frame` mode. Generated interface text is
illustrative and must be checked against the source content before code.

When comparing directions, make their product hypotheses and consequential
creative choices meaningfully different. Useful dimensions include:

- experience archetype;
- narrative model and information rhythm;
- composition and grid behavior;
- typographic voice;
- visual language and materiality;
- proof mechanism;
- interaction profile and motion grammar.

For each produced direction:

- name the product hypothesis and intended emotional effect;
- map category-native signals and proof to concrete page decisions;
- state how the direction expresses the value exchange and fits the audience's
  intent, anxiety, literacy and tolerance for exploration;
- define an authored anchor. It may be a memorable mechanism, a coherent visual
  world, editorial logic, material system or deliberate quiet precision;
- explain why the anchor is not a detachable gimmick and how the direction
  relates to the product beyond removable brand cues when that comparison is
  useful; a familiar, useful structure does not fail automatically;
- choose expressive-technology intensity only after comparing quiet, bounded
  and realtime alternatives;
- when scroll-directed storytelling could carry product meaning, compare a
  quiet composition, a bounded cinematic hero/section and a full cinematic
  route. Do not activate cinematic merely because premium competitors use it.
  Invoke `$cinematic-scroll-director` in planning mode for any surviving
  cinematic candidate and attach its admission, intensity, semantic narrative,
  continuity, mobile, reduced-motion and renderer decisions;
- define layout families, typography roles, color roles, geometry, imagery treatment, motion purpose, responsive transformations, and accessibility implications;
- cite source patterns as evidence, not as a design to reproduce;
- include `requires`, `blocks_when`, implementation cost, asset dependencies, fallback, originality risks, and validation questions;
- state the selected checkpoint medium and what must be learned from it before
  the direction is locked;
- maintain a protected-signature ledger listing source-specific identity, copy, compositions, illustrations, or interaction sequences that must not transfer.

Do not generate alternatives merely to satisfy a count. Do not solve divergence
by changing only color or font. Do not default to a generic feature-card
landing page unless the brief and evidence justify it.
Do not force a signature interaction into every project. A restrained care
service can be more authored than a noisy technology page; a technical startup
can legitimately make realtime graphics central when they communicate product
meaning or capability.
An explicit cinematic request establishes user intent, not technical
admission. Reject or downshift it when proof, reading order, coherent imagery,
target devices, accessibility or fallback cannot survive.

## Apply hard filters before preference

Reject or mark blocked any direction that:

- cannot express the primary business goal or required content;
- depends on unavailable proof or irreplaceable media;
- violates the declared accessibility or performance baseline;
- collapses at required mobile widths or reading order;
- needs an unbounded or unsafe implementation path; prefer a reusable recipe
  when it fits, but permit a project-local bounded solution and consider
  recipe promotion separately;
- relies on one source's protected signature to feel distinctive.

Compare survivors across fit, differentiation, coherence, proof clarity, asset feasibility, adaptive integrity, operating cost, and implementation risk. Keep these ledgers separate; do not hide a fatal weakness inside one aggregate score.

Reach a reviewed visual checkpoint early. Inspect an image frame first without
its prompt or rationale and record what product, action, visual anchor and
generic cues are actually perceived. Then compare it with the brief across
desirability, product clarity, authored specificity, implementation feasibility
and mobile implications. For a coded checkpoint, make the same judgment on the
rendered desktop/mobile slice. Reject a direction that looks generic even when
its written description sounds distinctive. Lock only the surviving direction,
then pass its frame and implementation translation to execution.

## Select after asset review

When a governed Asset Plan and auditable selection are required:

1. revise every candidate to reference that revision;
2. mark blocked candidates rejected with exact reasons;
3. select exactly one ready or explicitly accepted conditional direction;
4. change its revision when asset review changes a decision-bearing field.

Write each governed contract to `.designpro/directions/<direction-id>.json`.
Write `.designpro/direction-decision.md` only when selection must be durable.
In Direct Build, keep the chosen direction in the working plan or
`.designpro/direction.md` and proceed after its visual checkpoint. For related
pages, use `.designpro/design-language.md` after that checkpoint instead of
creating a duplicate direction file.

When writing a Direction Decision, include:

- the selected direction and revision;
- decisive evidence;
- rejected alternatives and exact reasons;
- unresolved risks and the next gate;
- any user choice or explicit acceptance.

Do not let an unavailable essential asset invalidate the direction silently.
Return to the brief or asset strategy when the visual world cannot be produced.
