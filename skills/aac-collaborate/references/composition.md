# Composing and adapting patterns

Combine [patterns](patterns.md) when a result changes the question.
Skip any step that no longer affects the decision. Preserve required checks.

## Six ways to combine patterns

- **Sequence:** feed hypotheses from independent exploration into a focused
  challenge, then feed the test result into implementation.
- **Parallelize:** run independent tasks concurrently with clear ownership and
  a defined join, then test the combined result. Never silently treat a failed
  or missing worker as done.
- **Branch:** let actual test results choose the next pattern. A clean
  reproduction goes straight to a fix; competing theories go to a quick
  distinguishing test; missing permissions mark that step blocked.
- **Repeat:** refine and re-verify while another pass can actually improve the
  result and still fits the budget.
- **Nest:** treat a hard sub-problem as its own mini-composition under the same
  rules and budget. If sub-agents can't spawn children, the primary agent
  coordinates those steps. Don't nest just to match a diagram.
- **Reconfigure:** reshape assignments, owners, or patterns when the problem
  changes, and strip patterns back out as soon as they stop helping.

On small tasks, a single action plus a required review is plenty. On bigger
ones, keep only a lightweight note of the next question, active owner,
dependencies, and stop conditions. Don't invent a separate task tracker or
workflow DSL.

## Example: picking and building a tricky design

Say a feature has several viable designs and a strict backwards-compatibility
constraint:

1. **Explore:** ask two agents for independent designs against the same
   contract.
2. **Synthesize (MoA):** combine compatible strengths into a third option while
   keeping the originals and their trade-offs visible.
3. **Evaluate (judge):** compare the options against explicit criteria; if a
   key assumption is untested, run a quick prototype or challenge.
4. **Implement:** pick the supported design and parallelize only genuinely
   independent parts (reorganizing if hidden coupling shows up).
5. **Verify & refine:** test the integrated result and run required reviews.
   Fix small bugs directly; revisit the design only if evidence forces it.

The synthesized option doesn't have to win, and a judge's ranking isn't final
approval. If the right design is already obvious, skip steps 1–3 completely.

## Reorganizing mid-task

Encourage workers to report coordination friction alongside technical findings:
coupled files, duplicated investigation, newly unblocked work, missing context,
or review backlogs.

Compare the proposed split with staying put. What delay or error should
it prevent? Which dependencies, active edits and remaining resources change?

The lead approves and applies the change unless the worker already has that
authority. Pause contested edits while unrelated work continues. Use a
[clean handoff](primitives.md#transfer-ownership) before transferring edits.

At the next handoff, check the predicted benefit. For example, combining
two owners may eliminate conflicting changes but leave review blocked.
Keep the single owner and redirect spare effort to a missing check only
if it can unblock review. Reverse changes that add cost without benefit.

For recurring problems, [compare team structures](team-learning.md) and
test the proposed change against a simpler alternative.
