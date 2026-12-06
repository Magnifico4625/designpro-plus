# Design and Technical QA

In Direct Build, select checks for the scene and its actual risks; no serialized
QA matrix is required. When the full governed recipe QA plan is selected, use
the complete IDs in `catalogs/qa-matrix.json` for comparable coverage. Mark an
inapplicable row `not-applicable` with a specific reason. The recipe format does
not make every row a required check for every project.

## Evidence states

| Status | Meaning |
|---|---|
| `specified` | design rule and future evidence are defined |
| `requires-browser` | the project still needs runtime evidence |
| `blocked` | required input, equipment or authority is missing; rationale required |
| `not-applicable` | genuinely outside this scene; rationale required |
| `measured` | a named browser or inspection artifact exists |

`passed` is not a status. A schema-valid plan is not a visual, accessibility or
runtime pass.

## Design QA evidence

Use keyframes, screen recordings, viewport captures and annotated comparison.
Verify story comprehension, emotional arc, continuity, subject, motion
hierarchy, typography, CTA, reverse behavior, visual stability, pattern
variety, premium coherence and originality.

Taste adjectives are not evidence. Tie every verdict to the narrative, visual
contract and rendered artifact.

## Technical QA evidence

The matrix covers:

- desktop/tablet/mobile;
- touch, wheel and trackpad;
- resize and orientation;
- slow/failed loading;
- disabled animation and reduced motion;
- console and hydration;
- listener/timeline cleanup and memory;
- reverse scroll and repeated navigation;
- routing/history restoration;
- keyboard/focus, semantic order and no-JS route where applicable;
- performance profile and Core Web Vitals.

Record environment, route, viewport, input, mode, artifact path and observation.
Do not collapse multiple untested cells into one generic “responsive pass”.

## Completion gate

Convert `requires-browser` to `measured` only with a named artifact and declared
environment. Package validation, a build, a screenshot or visual confidence
cannot silently satisfy other matrix cells.
