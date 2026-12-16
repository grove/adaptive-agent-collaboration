# Walkthrough: a team that changes course mid-investigation

This walkthrough illustrates how a coding agent can chain together
[collaboration patterns](../skills/aac-collaborate/references/patterns.md) and
reorganize mid-task using the
[aac-collaborate skill](../skills/aac-collaborate/SKILL.md). It is an
illustrative scenario, not a transcript of a live run.

Want to run a real coding agent on a related problem? Try the runnable
[retry experiment](../experiments/retries/README.md). (Its starter code actually
triggers *both* bugs below, whereas this walkthrough assumes only one turns up
in testing.)

## The task

An import service occasionally inserts duplicate rows when an already-accepted
request is retried.

- **Expected behavior:** Retrying the same `(key, payload)` must return the
  original receipt without inserting a duplicate, even across concurrent retries
  or service restarts. Sending the same key with a *different* payload must
  raise a conflict without mutating stored entries.
- **Constraints:** Keep the public interface unchanged, run the project's
  normal checks and review, and stay within budget. The primary agent owns the
  outcome.

## How the route unfolds

Instead of following a fixed script, the primary agent adapts at each step:

```text
Start solo (inspect code + quick repro)
  ├─ cause is clear ──► fix, verify, finish
  └─ still unclear ───► 2 independent investigators (read-only)
                          ├─ theories disagree ──► 1 test to tell them apart
                          └─ coupled root cause ─► merge implementation under 1 owner
                                                   (+ optional separate regression test)
                                                     └─► verify, review, finish solo
```

### Step 1: Investigate independently

After a quick solo look leaves two plausible explanations on the table, the
primary agent spins up two read-only investigators. Both get the exact same bug
report, contract, code revision, and raw failure output, without seeing the
parent's hunch or each other's notes:

- **Investigator A** suspects retry state is lost when the service restarts.
- **Investigator B** suspects two concurrent retries race between checking for
  an existing key and inserting the new row.

Both theories fit the symptom, and neither is proven yet.

### Step 2: Settle it with one cheap test

Rather than letting A and B argue, the primary agent compares their predictions
and runs the cheapest check that distinguishes them:

1. **Sequential retry after restart:** should fail if A is right.
2. **Simultaneous retries with the same key:** should fail if B is right.

Suppose the restart test passes, while the concurrent retry produces a
duplicate. Now there's real evidence to focus on atomic request-key handling
(without pretending every possible restart edge case has been ruled out).

*(If both failed, the investigation would broaden. If neither reproduced, the
agent would keep the uncertainty open instead of guessing.)*

### Step 3: Reorganize around what you just learned

While looking closely at the race, **Investigator B** notices that request-key
tracking and persistence enforce the same invariant. Splitting them across two
implementers would create merge conflicts and mismatched assumptions, so B
proposes a new setup:

- **One implementation owner** handles the coupled request-key and persistence
  fix together.
- **One separate worker** writes contract-based regression tests (read-only
  against the main branch until integration).

This is the core idea of AAC: a worker spots structural friction and suggests a
better team shape. The primary agent checks scope and remaining budget, pauses
any overlapping assignments so nobody edits the same files, and adopts the new
split:

```text
Implementation owner ──► coupled key-check + persistence fix
Independent worker   ──► regression tests derived from the contract
Primary agent        ──► integrate, run full checks, obtain required review
```

*(If no sub-agent delegation is available, the primary agent simply does these
steps sequentially. And if the regression test is already covered, there's no
need for the second worker at all.)*

### Step 4: Simplify, verify, and wrap up

With the fix clear, extra investigators stand down. The primary agent merges the
change, tests normal imports, identical retries, conflicting payloads, restarts,
and concurrent retries, and then runs any required independent review.

In the final summary, the agent reports what actually happened, what checks ran,
and any remaining gaps. The regression test that caught the race stays in the
repo as a lasting improvement.

## How to evaluate this kind of route

If you benchmark adaptive collaboration against solo work or a fixed team:

- Keep the task, checks, review bar, and total budget identical across runs.
- Include an **easy control** (where solo should win) and a **blocked case**
  (where the key experiment can't run, so the agent should report the gap
  instead of guessing).
- Track what actually happened: whether investigators stayed independent before
  sharing, whether reorganizing removed a real bottleneck, and what the whole
  run cost (not just whether the final patch passed).
