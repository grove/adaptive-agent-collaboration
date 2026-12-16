# Composing and adapting patterns

One pattern's output can feed straight into the next. Combine pieces from
[patterns.md](patterns.md) using the [primitives](primitives.md), adding only as
much structure as the task actually warrants. Treat a plan as a scratchpad for
the next useful move, never a script you have to finish.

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

## Keep handoffs honest

Pass the *evidence* forward, not just a headline conclusion:

- A plausible diagnosis from exploration is input to a reproduction, not a
  verified fix.
- A passing unit test doesn't prove an untested integration path works.
- A sub-pattern finishing doesn't mean the overall task is done; the original
  requirements and checks still govern.
- Keep initial independent reports unexposed until you deliberately share them;
  once a worker sees a hunch, it's no longer an independent view.
- Re-check earlier evidence whenever the code or base commit changes, and count
  all retries, reviews, and coordination toward the same budget.

## Reorganizing mid-task

Encourage workers to report coordination friction alongside technical findings:
coupled files, duplicated investigation, newly unblocked work, missing context,
or review backlogs.

When someone proposes a better split, compare the small change against staying
put, and follow four quick steps before switching:

1. **Check the blast radius:** which workers, dependencies, files, and budget
   does the change affect?
2. **Confirm who can approve it:** with parent-controlled sub-agents, the
   primary agent approves and applies the change. A worker only re-assigns work
   directly if it actually has standing authority to do so.
3. **Sync in-flight work:** make sure the previous worker has stopped or handed
   off its scope before anyone else edits overlapping files. Pause contested
   areas if ownership isn't clear while keeping unrelated work moving.
4. **Hand off cleanly:** pass the contract, current commit, key findings,
   remaining budget, and next step, and re-verify any prior assumptions that
   might now be stale.

Check at the next handoff whether the reorganization actually solved the
friction. Keep it if it did; simplify or revert if it added delay without
payoff.

When the coordination structure itself is the problem, use the
[team structure and learning guide](team-learning.md) to compare alternatives,
try a bounded change, and decide whether a lesson is worth reusing.

## Evaluating composed workflows

To test whether composing patterns actually beats simpler setups:

- Compare solo work, a single pattern, a fixed composition, and an adaptive
  composition under the same rules, checks, and total budget.
- Isolate one change at a time when you can (e.g., independent exploration with
  vs. without a challenge round, or fixed vs. adaptive starting from the exact
  same split).
- Include easy tasks (where big workflows should *not* trigger), failed runs,
  and fresh problems not used to tune the prompts.
- Track total effort, wait times, rework, who spotted/proposed/executed any
  reorganization, and independently verified outcomes.

See the
[worked investigation](https://github.com/grove/adaptive-agent-collaboration/blob/main/examples/composed-investigation.md)
for a full walkthrough of an adaptive route in action.
