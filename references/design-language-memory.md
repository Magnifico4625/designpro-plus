# Design language memory for related pages

Use a durable record only when several pages, a long build or a handoff could
otherwise lose the direction that survived visual review. In an existing
project, read the current brand, tokens, components and rendered pages before
writing it. For a new project, wait until an image concept or coded critical
slice has survived review. The record captures decisions; it does not invent a
design system from a product category.

At the project root, keep `.designpro/design-language.md` short enough to read
before implementing a page. Include:

- the product promise, audience action and authored visual anchor;
- the visual checkpoint and its status: concept only or rendered in code;
- shared composition, type roles, color/material roles, imagery treatment,
  proof treatment and motion purpose;
- component behavior and desktop/mobile transformations that must remain
  coherent across routes;
- where variation is welcome, what must remain invariant, and any known
  accessibility, performance, content or asset constraint.

When a particular page needs a real departure, create
`.designpro/pages/<page-id>.md` containing only the page's job, the differing
decision, its reason and how it will be judged in the render. A page file does
not override truthful content, user instructions, accessibility or the
project's approved hard limits. If an existing page file conflicts with a new
direction, inspect both and revise the actual decision explicitly; do not
silently replace one record with a generated default.

Before building a related page, read the shared record and the page file if
present. After rendering desktop and mobile, compare the result with the
record and the page's task. Correct accidental drift; record intentional
departures that improve the product. Do not mistake matching color variables
for coherent experience: hierarchy, proof, imagery and interaction matter too.

This record is optional in a focused Direct Build and is never an approval gate.
