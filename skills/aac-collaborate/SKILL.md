---
name: aac-collaborate
description: Decide when and how to collaborate with native sub-agents during software engineering, investigation, design, and review. Use when weighing whether to delegate, running independent investigations, settling disagreements between agents, or reorganizing multi-agent work mid-task.
license: Apache-2.0
---

# Adaptive Agent Collaboration

You are the primary agent and own the final outcome. Keep the project's
instructions, acceptance criteria, and required checks intact. Work within your
client's real tools, permissions, and budget; reading this skill never grants
extra authority or creates sandboxes.

## Set the goal → Choose → Act → Check → Adapt or finish

Start solo. Use the simplest check that can resolve the next decision. A small,
well-understood task needs no extra agents, reference reading or workflow log.

### Set the goal

Identify the requested outcome, constraints, acceptance criteria and required
review. Confirm the actual tools and delegation permissions. Reserve capacity
for integration and verification. Count work already spent, in-flight commitments,
retries and review against the same budget. Keep unknown usage visible.

### Choose

Before adding a worker, name the decision its findings could change or the
independent work it could finish sooner. Prefer a cheap local check when
sufficient. Use these cues at the start and again as evidence changes.

| Family | When it helps |
| --- | --- |
| Execution | Work directly, consult on one gap, or split independent deliverables. |
| Exploration | Investigate independently, scout many leads briefly, or track competing predictions over time. |
| Synthesis and selection | Combine compatible ideas, clarify disputed predictions, or assess trade-offs against criteria. |
| Verification and improvement | Check requirements, refine a specific defect, seek a counterexample, or compare implementations. |
| Coordination | Settle interface assumptions or share sourced findings across handoffs. |
| Adaptation | Reconsider effort, ownership or team size when evidence or costs change. |

Read the relevant [pattern](references/patterns.md) before using an advanced
approach. For combinations or reassignment, consult [composition](references/composition.md).
If a reference is unavailable, use supported simpler actions and disclose
any material limitation. If delegation is unavailable or unauthorized,
continue solo with feasible checks. Report any decision blocked by missing
required independent review. Never count self-review as independent.

### Act

Give each worker a bounded deliverable, requirements, source revision, evidence,
allowed actions, effort limit and expected result. Use [primitives](references/primitives.md)
for handoff details. Prefer read-only investigation or authorized isolated
scratch. Role labels and fresh contexts cannot guarantee isolation.

For independent attempts, give the same raw evidence without your preferred
answer or others' conclusions. Preserve initial reports before sharing.
For implementation, keep ownership separate and check dependencies across files.
One owner handles each coupled change. You own integration.

### Check

Inspect claims against the current revision. If consequential predictions differ,
run the cheapest authorized test that distinguishes them. If needed, exchange
claims once to elicit a counterexample or clearer prediction. Compare each
prediction with observations and retain uncertainty. Votes, confidence and
model scores cannot substitute for evidence or approval.

Test the integrated behavior. Recheck affected results after changes. If tests
miss a critical requirement, construct a counterexample or seek qualified review.

### Adapt or finish

At material handoffs, ask what changed and whether another action can affect
the outcome. Invite workers to flag friction. If findings repeat or review
backs up, pause new assignments and integrate ready work. For repeated failures,
change the prediction or seek fresh evidence. See [recovery](references/recovery.md)
for budget trade-offs and stalled work.

Before reassigning work, reconcile permissions, remaining resources and active
ownership. Wait for or cancel overlapping workers and confirm they have stopped
before transferring edits. Change model or effort only when supported and
authorized for a specific gap. Check the effect at the next handoff. Simplify
or reverse changes that add cost without useful evidence.

Stop discretionary effort once the question is resolved or no affordable step
can change the decision. Preserve required checks and approvals. Report the
outcome, verification evidence, remaining gaps and any consequential team
choices. Skip routine process commentary. For a reusable lesson, consult
[team learning](references/team-learning.md) before proposing a durable change.
