# Optional Figma collaboration

Use this route after the user requests or accepts designing together in Figma.
Offering it alone does not authorize uploading content or writing to a file.
Keep the current Direct, Governed or Studio mode; Figma is a concept medium,
not another operating mode or an automatic reason to add specialists.

## Offer and continue

When discussing a new visual direction or substantial redesign, offer once in
the user's language, before full implementation. A natural Russian example:

> Хотите сначала набросать дизайн в Figma? Сделаем редактируемый макет,
> обсудим его и будем дорабатывать вместе, как в дизайн-студии.

If Figma has already been requested or accepted, proceed without asking again.
If declined, omit it for the rest of the task. Do not interrupt a small fix,
an explicit code-first/autonomous build, or a task that prohibits external
services. If the user has not chosen this route, continue independently useful
brief/direction work; do not create a file, upload assets or treat silence as
consent. An optional offer must not become a mandatory checkpoint for all work.

## Resolve tools and destination

- Use the available official Figma connector/tools. This package declares its
  registered connection as optional in `.app.json`; it does not bundle the
  Figma service, credentials or the provider's skills. Tool availability and
  account linking still depend on the host and workspace.
- If unavailable, explain the missing connection and use the host's official
  Figma installation/linking flow when the user requests setup. OAuth consent
  belongs in that flow; never request tokens or passwords in chat, save them
  in project artifacts, or create a substitute auth server.
- Follow the tool's required provider guidance: `figma-create-new-file` before
  creating a file, `figma-use` before native writes, and `figma-design-to-code`
  before reading implementation context. Prefer installed provider skills or
  the skill resources advertised by the tools. If required guidance cannot
  be loaded, stop that operation and report the missing prerequisite.
- Reuse a supplied file/node and plan selection. For a new file, resolve plans
  through `whoami` when needed; use its actual plan key, asking only if multiple
  plans remain unresolved. Create a Design draft with `create_new_file`.
  Follow the provider's current seat/edit-permission rules. A visible tool or
  OAuth connection is not proof of permission to write.
- For an existing file, inspect the requested area and its components/tokens
  first. Place proposals in a new page/frame when the task is exploration.
  Edit the original when the user requested that change; do not alter unrelated
  pages or libraries, publish components, or change sharing permissions.

## Build a reviewable concept

Use `use_figma` to create native text, frames, components and Auto Layout for
the screens/states that expose the consequential decisions. Reuse suitable
existing design-system components and tokens in an established project. A new
brand can establish its own system. Keep product-specific direction primary.
Show desktop/mobile and important states when they affect the decision; do
not require a fixed number of screens or unrelated alternatives.

A generated image may inform the visual world or serve as an owned asset.
Use `upload_assets` only when supported and authorized. A single image placed
on the canvas is an image concept, not an editable interface design. Confirm
available fonts and asset support through provider guidance/tools rather than
promising custom fonts or arbitrary import formats.

Respect provider lifecycle rules, font loading and returned affected node IDs.
On a partially successful write, inspect affected content before retrying;
avoid duplicate pages/components. Review a screenshot of the actual resulting
frame, correct material visual problems, and stop once the relevant checks
pass. Inspect supported structure when needed; a successful tool response
alone does not establish visual quality.

`generate_figma_design` captures already running web UI; it is not the tool
for a concept from scratch. Use it for an authorized code-to-canvas workflow
and follow provider guidance. It requires browser/capture activity and must
not run when the task prohibits that activity.

## Review and handoff

Return the actual file/selection links and name what is ready for review.
If the user requested approval before implementation, wait for their choice
on the concrete frames. Existing authorization to implement autonomously
does not require a new approval merely because Figma was used.

When a durable handoff is needed, keep file/page/node IDs, the selected frame
links, approved state and pending decisions in `.designpro/design-language.md`
using the existing direction-continuity guidance. Store no credentials or
invented approval. A small task can keep these decisions in context.

Read the selected nodes with `get_design_context` and, where relevant,
variables/Code Connect. Adapt to the actual project stack and components;
do not replace the stack with the context tool's default generated code.
Compare the rendered implementation with the selected Figma frame and check
responsive behavior, interactions and accessibility in the normal build loop.
A Figma screenshot does not prove these runtime properties. If only a concept
was requested, completion is the reviewed editable draft and its links; code
is a separate deliverable.

On access, seat or tool failure, state the failed operation and useful existing
result. Offer an image or coded concept when appropriate; do not silently
switch an explicit Figma-only request to a different deliverable. Installing
this package does not complete OAuth or verify the Figma round trip.

## Provider sources

Current documentation checked 2026-09-30; consult the provider's live guidance
when executing. This route has not completed a live Figma pilot.

- [Remote connection and OAuth](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/)
- [Native canvas editing and permissions](https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/)
- [Tools and asset support](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/)
- [Code to canvas](https://developers.figma.com/docs/figma-mcp-server/code-to-canvas/)
