# Choosing the next action and recovering from collaboration problems

Use this when a decision is hard or progress stalls. Routine work needs no
extra record. Keep a single owner for the final outcome.

## At a decision point

1. **Name the decision.** What would you do differently if the next observation
   went the other way? If both answers lead to the same action, skip the inquiry
   unless a check is required.
2. **Choose the smallest useful step.** Prefer a direct observation when one
   settles the question. Use [patterns](patterns.md) for the remaining needs.
3. **Predict the result.** Name the observation that would support continuing,
   switching, or stopping. Bound the next attempt before starting it.
4. **Check at the handoff.** Compare actual evidence and cost with the prediction.
   Revisit the cause on a contradiction, simplify on resolution, and preserve
   uncertainty if evidence runs out. See [composition](composition.md) for
   reassignments.

| Competing choices | Deciding observation |
| --- | --- |
| Explore independently or divide work | Use independent attempts for one uncertain question. Split deliverables only when each can advance safely on its own. |
| Debate or test | If predictions already differ observably, run the distinguishing check. Otherwise clarify just the disputed claim. |
| Synthesize or choose | Combine compatible parts. For incompatible requirements, ask the decision owner to resolve the conflict. |
| Fix or investigate again | A known defect with a reproducible cause warrants correction. A failed prediction challenges the diagnosis. |

## Protect the budget

For each known limit, reserve capacity for integration, required verification
and reviews. Subtract spent resources and remaining commitments once. For
elapsed time, use the remaining critical path including waits. For tokens or
cost, count all workers, including retries and outstanding work.

For example, a 40,000-token cap with 18,000 spent, 7,000 still committed
and 12,000 reserved leaves 3,000 discretionary tokens. A proposed 5,000-token
investigation needs a smaller scope or a different check. A concurrent worker
can still exceed the token cap even if there is ample time.

Unmeasured usage stays unknown. Use an available conservative bound or pause
optional spending if a hard limit cannot be respected. If required checks
cannot fit, identify the affected acceptance decision and report the gap.
Reading these instructions cannot enforce a budget.

## Recognize and repair anti-patterns

| Anti-pattern | Observable symptom | Recovery and evidence of improvement |
| --- | --- | --- |
| Agent proliferation | Two new assignments seek the same answer without an independence goal | Consolidate after reconciling active work. Confirm each remaining assignment can change a decision. |
| Consensus illusion | Several reports cite one untested assumption | Check a case where the assumption could fail and record the outcome. |
| Recursive delegation | Each handoff restates the original request | Bring the smallest unresolved question back to one owner and obtain a concrete result. |
| Debate loop | Another round repeats the same claims | Run a distinguishing test or record why the dispute remains unresolved. |
| Context pollution | A supposedly independent reviewer saw the preferred answer | Label the exposure. If independence is required, seek a qualified unexposed review or report the block. |
| Coordination overload | Completed changes wait longer for integration as new work starts | Pause new assignments and check whether the review queue shrinks. |
| Premature convergence | A live alternative disappears without a reason | Restore its prediction and inspect the cheapest observation that could support it. |
| Verification theater | Green checks omit the reported failure | Reproduce it on the original revision and rerun the same check on the fix where feasible. |
| Synthesis drift | An accepted constraint disappears in a combined proposal | Trace each requirement to the integrated behavior and recheck the missing one. |
| Responsibility diffusion | Two workers assume the other owns the final change | Confirm one owner, reconcile edits, and verify the combined revision. |

## When to stop

A repeated failure without a changed input, a new prediction or fresh evidence
is a reason to pause. Ask what one more attempt could establish and what it
would displace. If the answer is unclear, wind down discretionary work.
Complete required checks and report any unmet conditions.

For example, two investigators suspect different causes of a missing record.
A local reproduction rules out one cause. Cancel any redundant investigation
where supported, confirm ownership, and test the surviving explanation.
If the reproduction instead contradicts both predictions, reopen the diagnosis
before editing. In either case, reserve the final regression check.
