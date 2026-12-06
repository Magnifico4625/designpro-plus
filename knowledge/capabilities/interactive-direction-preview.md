# Interactive direction preview

## Purpose

Let a user compare genuinely different design directions through a temporary
local experience before a full site is built. The preview should expose
composition, typography, proof hierarchy, media behavior, interaction tone and
responsive intent rather than presenting polished mood labels or static color
swatches as if they were complete decisions.

## Core decision

Preview the smallest live slice that makes each direction falsifiable. A local
comparison surface may present several candidate routes, but every route must
remain semantically usable when optional media fails and stop cleanly after the
decision. A Direction Contract revision is needed only when a selected governed
gate requires it. The preview informs selection; it never selects a direction
by itself.

## Applies when

- Several directions differ in layout, narrative, media or interaction and the
  user would benefit from seeing them rather than reading descriptions.
- A risky responsive, typographic or motion assumption should be tested before
  production implementation.
- Studio Mode is configured for staged comparison and explicit user selection.
- A loopback-only local server or equivalent file preview can be controlled.

## Blocks

- Candidate directions are color or font substitutions of one structure.
- A governed preview is presented without the revision selected for its named
  traceability risk.
- Essential meaning depends on an unavailable generated asset or runtime.
- The process cannot prove server health, route inventory and cleanup.
- User data, credentials or production services would be exposed by the demo.

## Procedure

1. Choose one critical slice per candidate that includes the governing
   relationship, primary proof carrier and intended transition to the next
   decision.
2. Record candidate IDs, viewport targets, required states and known omissions
   in a manifest only when durable comparison evidence is needed.
3. Build each candidate in an isolated route and asset namespace. Shared
   infrastructure may be reused, but candidate-specific composition must not
   inherit a common page template by accident.
4. Create a comparison index with neutral names, equivalent descriptive depth,
   keyboard access and visible prototype limitations.
5. Start on a loopback address, record the actual port and verify health before
   claiming that the preview is available.
6. Inspect desktop and mobile routes, focus order, overflow, missing-media and
   reduced-motion states. Record console and route failures.
7. Collect an explicit selection, rejection or request for revision. Preserve
   rejected direction IDs and reasons so they are not regenerated unchanged.
8. Stop the process, verify that the port no longer accepts connections and
   write a stop receipt even when preview or selection fails.

## Better alternatives and adaptations

- Use a single responsive HTML file when no runtime behavior is needed.
- Use rendered boards when implementation cost would obscure an early
  composition decision, but label them as non-interactive evidence.
- Compare the actual finalists after a broader paper exercise when more live
  slices would create disproportionate work.
- Use ordinary static content in place of motion or realtime effects when that
  better serves the brief; a bounded local implementation is also valid when
  no reusable recipe fits.
- Keep the server optional for environments where a trusted file preview
  already provides the same evidence.

## Failure modes

- Every candidate uses the same hero, section rhythm and footer beneath a new
  style label.
- One preview receives more polish or content than its competitors.
- The index leaks which direction the agent prefers before the user evaluates
  it.
- A server binds to a public interface or serves files outside its root.
- Port collision, browser error or missing asset is reported as a healthy demo.
- An orphan process survives cancellation or route failure.
- Mobile is a scaled screenshot instead of a designed composition.
- Selection silently upgrades prototype assets to production approval.

## Verification

- The manifest contains the required candidate count and unique Direction
  Contract revisions.
- Every candidate route passes desktop, mobile, keyboard and missing-media
  checks appropriate to the slice.
- Health and stop receipts are machine-readable and the final port probe fails.
- Path traversal, occupied-port and partial-build fixtures fail closed.
- The comparison index does not encode a preselected winner.
- A user or independent reviewer can name the structural differences without
  relying on direction titles.
- Two different product pilots complete start, inspect, select and stop cycles.

## DesignPro+ relationship

This capability supplies an optional interactive demonstration in Studio Mode. It
is distinct from a Build Receipt preview, which verifies a selected
implementation after direction approval. Its future execution pack should own
only serving, route isolation, health and cleanup; design judgment remains in
the direction and critique capabilities.

## Sources

- S08
- S09
- S11
- S16
- S17
- S18

## Current policy interpretation

The bundled preview requires exactly four routes because of a tool limitation;
it does not require four concepts, a manifest or a formal selection round. A
project may use another bounded exploratory format for a different set. See
`<designpro-root>/references/operating-policy.md`.
