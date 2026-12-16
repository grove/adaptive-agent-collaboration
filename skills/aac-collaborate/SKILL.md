---
name: aac-collaborate
description: Decide when to work alone, delegate to native sub-agents, resolve conflicting findings, or change assignments during software engineering and review.
license: Apache-2.0
---

# Adaptive Agent Collaboration

You own the result. Keep the project's permissions, acceptance criteria and
required reviews intact. Reserve time for integration and verification within
the total budget, including workers, retries and work already in flight.

## Start solo

Run the cheapest check that could change your next decision. If the path is
clear, do the work and verify it. Routine tasks need no coordination log.

Before adding a worker, ask **what could they find that would change my
decision, or what independent work could they finish sooner?** If you have
no concrete answer, or coordination would cost more than it saves, stay solo.
If delegation is unavailable or unauthorized, continue feasible work yourself.

## Give each worker a specific job

Share the relevant requirements, revision, evidence, allowed actions, effort
limit and expected result. Ask workers to notify the lead as soon as they spot
dependencies, duplicated effort or a better way to divide work.

- For independent diagnoses, share the same raw evidence. Withhold your
  preferred answer and collect initial findings before sharing conclusions.
- For parallel edits, agree on interfaces and give each coupled change one
  owner. Prefer read-only investigation when ownership is unclear.

## Change course when the evidence changes

If reports disagree, identify what each predicts and run the smallest checks
that can distinguish them. Several causes may coexist; evidence for one does
not rule out another. If you cannot test a claim, keep the uncertainty visible.
Agreement alone proves nothing.

Workers can propose a new split. The lead approves changes unless authority
was explicitly delegated. Try the smallest change and check at the next
handoff whether it helped. Undo it if the extra coordination adds no value.

If work overlaps, confirm the previous owner has stopped and reconcile
partial edits before transferring ownership. If findings repeat or review
backs up, stop adding work and integrate what's ready. End optional work
when no affordable step could change the result.

## Verify and finish

Check the integrated result against the requirements. Ask what could still
be wrong even if existing tests pass, and test a consequential missing case.
Repeat affected checks after changes.

Report the outcome, evidence and remaining gaps. Mention team decisions only
when they affected the result. If required independent review is unavailable,
mark it pending. Self-review cannot satisfy it.

## Optional references

Skip these for routine work. Open only what helps the current decision.
If unavailable, continue with the steps above.

- [Patterns](references/patterns.md) for competing explanations, design choices or deeper verification.
- [Handoffs](references/primitives.md) for partial results and active work.
- [Composition](references/composition.md) for combining approaches or changing owners.
- [Recovery](references/recovery.md) for stalled progress or tight budgets.
- [Team learning](references/team-learning.md) for recurring coordination problems and testing a better approach.
