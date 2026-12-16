# Compose and adapt collaboration

A pattern solves a particular kind of problem and produces a result that
another pattern can use. Select from [patterns](patterns.md) and reason about
their constituent [primitives](primitives.md). Compose only as much
collaboration as the work needs. A plan is a temporary description of the
next useful steps, not a workflow that must run to completion.

## Compose patterns by their inputs and results

- **Sequence:** use an investigation's candidate hypotheses as the input to
  challenge; use the resulting observation as the input to implementation.
- **Parallelize:** delegate independent assignments with compatible contracts,
  isolated or safely coordinated ownership and a defined join. Reconcile
  required results and test the combined candidate. One failed or missing
  result must not silently count as complete.
- **Branch:** let evidence choose the next pattern. A clear reproduction may
  lead to a direct correction. Competing explanations may warrant a
  focused exchange and a test. Missing required authority may block the
  affected step.
- **Repeat:** revise and reverify while a useful next correction is available.
  Stop discretionary repetition when the question is resolved, no useful
  observation can be obtained, or the remaining cost does not justify it.
- **Nest:** treat an investigation, implementation or evaluation as a bounded
  subproblem that may itself benefit from a composition. Use the same inherited
  objective, resource and authority envelope. If native nested delegation is
  unavailable or unauthorized, the parent coordinates the necessary permitted
  assignments. Do not spawn recursively just to realize a diagram.
- **Reconfigure:** revise the organization itself as dependencies, uncertainty
  and capacity change. Simplify or remove a pattern when it is unnecessary.

A composition can be as short as a direct action followed by an independently
required review. For a more complex problem, record only the structure that
helps coordinate it: next question or deliverable, applicable contract,
dependencies, active owner, useful pattern, expected evidence and conditions
that advance, alter or stop the work. Use existing project state or a short
in-session plan. Do not create a second task tracker or invent an executable
workflow language.

## Example: choose and implement a design

Suppose a feature has several viable designs and a consequential compatibility
constraint. One possible composition is:

- **Explore:** obtain independent designs against the same contract.
- **Synthesize (MoA):** construct a coherent alternative from compatible
  contributions, keeping the original candidates and their trade-offs.
- **Evaluate (judge):** compare the candidates against the contract and
  explicit design criteria. If an assessment depends on an unproven
  assumption, use a focused challenge or prototype to investigate it.
- **Implement:** select a supported design; parallelize only genuinely
  independent work. If a dependency invalidates that division, reorganize.
- **Verify and refine:** check the integrated result and required assurance.
  Fix a specific defect directly; revisit the design only if evidence
  challenges it.

The synthesized candidate need not win and a judge's preference is not an
acceptance decision. A straightforward design that meets the contract
can bypass exploration and synthesis completely. Use the same handoffs
within each nested pattern and retain a single accountable outcome owner.

## Reconcile boundaries at each handoff

Use the previous pattern's result rather than just its conclusion. Check that
the next pattern has the context, evidence, authority, budget and dependencies
it needs. For example, a plausible diagnosis from independent exploration is
an input to a reproduction, not a verified bug fix. A passing unit test is
not evidence for an untested integration path. An unavailable independent
review blocks only affected acceptance or integration where that review is
required.

A composition's success means the original assignment satisfies its applicable
acceptance and assurance. A subpattern finishing does not mean the outcome
is complete. No pattern may relax the parent's requirements, allocate resources
beyond the approved envelope, alter assurance, broaden permissions or confer
release authority.

Share task-local context selectively. Retain source identities, applicable
contracts and useful findings. Keep initial independent proposals separate
until their exchange is intentional; a worker exposed to a favored explanation
cannot be described as having formed an unexposed initial judgment.
Inspect actual candidate and integration revisions; stale evidence must be
reassessed. Count coordination, review, in-flight work, corrections and failed
attempts against the same budget. Unknown cost remains unknown.

## Let the collaboration reorganize

Invite workers to report concrete coordination constraints alongside task
findings. A worker may discover coupled changes, duplicate effort, a ready
dependency, missing expertise, inaccessible evidence or saturated review
capacity. It can propose a different assignment, division of labor, exchange
of findings or sequence of patterns. The parent may also notice these
conditions.

Consider the observation and its consequence, compare keeping the arrangement
with a small change, and ask what evidence would justify retaining or
reversing the change.

Before implementing a reconfiguration:

1. Identify which assignments, participants, dependencies, evidence and
   resource commitments it affects.
2. Determine who has authority to approve and carry out that change.
   With native parent-controlled delegation, relay worker proposals and let
   the parent make authorized changes. A worker may act on standing delegation
   only where it is actually granted and supported.
3. Reconcile outstanding work. Confirm an old assignment stopped, relinquished
   its scope, or is enforceably excluded before another worker takes over
   coupled mutations. Hold contested work if ownership is unclear, while
   continuing unrelated ready work.
4. Transfer the applicable contract, current revision, material findings,
   remaining budget and next action. Check whether prior evidence still applies
   to the changed situation.

Observe whether the new organization resolves the original friction. Keep,
revise or revert it within authority. If additional coordination increases
delays or produces no useful observation, simplify. A proposal for a new
collaboration mechanism is a hypothesis until evaluated; use normal project
approval for durable practice changes.

## Evaluation

Assess composed workflows on accepted results and total effort at equivalent
acceptance and assurance. Compare ordinary execution, one pattern, a fixed
composition and an adaptive composition where useful. Isolate individual
additions when practical: compare independent exploration with and without
challenge, or fixed versus adaptive coordination under the same starting
conditions. Include routine cases where a larger composition should not run,
unresolved and failed attempts, and a fresh case not used to tune the guidance.

Record observed routes, consequential decisions, integration/review wait,
total available resource use, human effort, rework and independently checked
outcomes. For reorganization, distinguish who discovered the constraint,
proposed a change, decided it and carried it out. Count overhead along with
benefits. The [worked example](../../../examples/composed-investigation.md)
illustrates one possible adaptive route; it is not a validated protocol or
a mandate to use that route.
