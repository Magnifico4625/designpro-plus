# Studio agent orchestration

## Purpose

Turn an open website request into a governed studio workflow in which a parent
agent remains accountable for business truth, user communication, selection
and release while bounded specialists produce independent work. The capability
exists to gain cognitive diversity without allowing delegation to fragment the
brief, contaminate shared files or turn several opinions into an unowned final
decision.

## Core decision

Use manager-style orchestration for bounded specialist work only when the user
explicitly asks for comparison or delegation. The parent owns final decisions;
specialists receive the minimum useful context, authority boundary, isolated
output location and one testable deliverable. A specialist may propose,
critique or block within its assigned work, but may not silently change scope,
approve its own work or replace the parent in the user-facing conversation.

## Applies when

- A project benefits from independent strategy, direction, asset, engineering
  or critique passes.
- Several materially different directions should be explored without sharing
  premature visual assumptions.
- Long production work would otherwise overload one conversation context.
- The runtime exposes bounded subagent execution and observable run results.

## Blocks

- The parent cannot state which decisions remain exclusively user- or
  parent-owned.
- Agents would write concurrently to the same canonical files.
- A delegated role requires private assets that are not authorized for that
  agent or tool.
- Runtime capacity, model availability or failure reporting cannot be observed.
- Delegation adds ceremony without an independently useful deliverable.

## Procedure

1. State the unresolved decision, requested comparison or delegation and the
   authority that remains with the parent.
2. Create a Studio Plan only when a durable handoff, reproducibility or release
   risk needs one; otherwise keep the same boundaries in the working brief.
3. Schedule independent work in waves. Direction creators receive the same
   product truth but distinct creative constraints and do not see peer outputs
   during the first pass.
4. Pass canonical artifacts by immutable ID and revision. Do not relay business
   truth through a chain of agent-written prose summaries.
5. Choose capable model profiles under host/project policy, and record actual
   profiles, paths and exceptions only when the selected governed gate needs
   traceability.
6. Keep creator and reviewer identities separate. A reviewer can return
   `approved`, `rework` or `blocked`, but cannot mutate the reviewed artifact.
7. Let the parent compare evidence, reject every proposal if necessary, request
   a bounded correction and decide what reaches the user.
8. Stop when the gate passes, the retry budget is exhausted or new user
   authority is required. Never hide a partial or capacity-limited run.

## Better alternatives and adaptations

- Keep a simple one-agent flow for small changes with no independent creative
  or review value.
- Use deterministic code orchestration for fixed validation, fan-out and
  artifact checks; reserve model judgment for ambiguous design decisions.
- Run specialists sequentially when filesystem isolation or concurrency is
  limited.
- Use a handoff only when a specialist should genuinely own the subsequent
  user interaction. Ordinary studio roles should remain bounded tools of the
  parent.
- Route future cost tiers through semantic profiles rather than embedding a
  vendor model name in every prompt.

## Failure modes

- Four nominally independent agents receive the same aesthetic seed and return
  cosmetic variants of one template.
- The parent accepts a majority vote instead of exercising design judgment.
- A critic reviews work it created or edits evidence before issuing a verdict.
- Shared context exposes rejected ideas and collapses blind exploration.
- Several agents edit one registry, contract or implementation path.
- Actual runtime profile differs from the requested profile without a recorded
  exception.
- Unlimited review loops consume tokens without changing the governing
  decision.
- The parent forwards agent prose as truth without checking artifacts.

## Verification

- Every run resolves to a Studio Plan assignment and immutable input revisions.
- Parallel assignments have non-overlapping write scopes.
- Only the parent records final direction selection and user-facing approval.
- Creator and reviewer run identities differ for every independent gate.
- Failure, timeout, retry exhaustion and unavailable-profile paths are tested.
- A seeded authority violation is rejected rather than normalized into output.
- Two distinct product pilots demonstrate materially different role schedules.
- The parent can reconstruct decisions from receipts without the hidden model
  reasoning or full specialist transcripts.

## DesignPro+ relationship

This capability powers explicit Studio Mode, with optional role records and
agent-run receipts when those controls are selected.
It extends the existing workflow orchestrator from a sequence of skills into an
observable studio hierarchy. It does not authorize specialists to bypass
Project, Direction, Asset, QA or critique gates, and it remains useful when the
runtime can execute only one specialist at a time.

## Sources

- S17
- S18
- S19

## Current policy interpretation

Historical Studio evidence remains evidence for that formal route. It does not
turn an ordinary Direct Build into Studio, impose a fixed candidate count, or
bind creative methods to a vendor model. Use host/project profile policy for
capable-model selection. See `<designpro-root>/references/operating-policy.md`.
