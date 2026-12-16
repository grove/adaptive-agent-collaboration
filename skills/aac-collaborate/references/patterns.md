# Collaboration patterns

Choose by the decision you face. These techniques can share a worker or
run sequentially. Each entry describes when to use it and when to move on.

| Question | Options |
| --- | --- |
| Who can do the work? | [Direct execution](#1-direct-execution) · [Specialist consultation](#2-specialist-consultation) · [Divide and conquer](#3-divide-and-conquer) |
| What might explain this? | [Independent exploration](#4-independent-exploration-and-self-consistency) · [Scout and deepen](#11-scout-and-deepen) · [Track hypotheses](#16-adaptive-hypothesis-portfolio) |
| How should we choose? | [Synthesize](#5-mixture-of-agents-moa) · [Challenge](#6-focused-debate) · [Compare with a rubric](#7-llm-as-a-judge) |
| How could this fail? | [Verify](#8-generator-verifier) · [Refine](#9-evaluator-optimizer) · [Seek counterexamples](#12-red-teaming-for-correctness) · [Compare implementations](#15-independent-implementation-and-differential-testing) |
| How should we coordinate? | [Reshape the team](#10-adaptive-effort-and-team-reshaping) · [Agree on interfaces](#13-contract-negotiation) · [Share evidence](#14-blackboard-collaboration) |

## 1. Direct execution

When the next step is clear, make the smallest authorized change and check
the result. Stay solo while direct checks settle the open questions.

## 2. Specialist consultation

When one missing fact blocks a decision, ask a specialist for that fact
and its source. Verify the answer and resume direct work. Advice alone
cannot satisfy a required approval.

## 3. Divide and conquer

Split independent deliverables with explicit interfaces, owners and an
integration check. Limit parallelism to what you can review. If edits become
coupled, [reassign them safely](composition.md#reorganizing-mid-task).

## 4. Independent exploration and self-consistency

For one uncertain question, give workers identical raw evidence without
suggesting an answer. Preserve initial reports, then compare predictions.
Even unanimous reports can share a mistaken assumption. Test it directly.

## 5. Mixture of Agents (MoA)

When proposals have complementary strengths, combine compatible parts.
Preserve the originals, sources and conflicting trade-offs. Check the
combined candidate against the same requirements as each original.

## 6. Focused debate

When conflicting conclusions matter but the test is unclear, exchange just
the disputed claims. Ask each side for a counterexample or prediction.
Allow one round, then test or report the remaining gap. Skip the exchange
when the test is already clear.

## 7. LLM-as-a-judge

For qualitative choices, give a reviewer the candidates and an explicit
rubric. Hide preferences and inspect the evidence behind each judgment.
Use tests for objective claims. Model scores cannot grant approval.

## 8. Generator-verifier

Check a candidate against the contract. Record the revision, observed
results and coverage gaps. Correct a known defect directly. Investigate
again if a result contradicts the diagnosis.

## 9. Evaluator-optimizer

Preserve the failing case, change one relevant behavior and rerun the check.
If the same failure recurs, revisit the cause before spending another pass.
Keep the original acceptance criteria.

## 10. Adaptive effort and team reshaping

Ask workers where effort is being wasted. Try one authorized adjustment to
scope, model, effort or ownership. Predict the benefit, check it at the next
handoff and simplify if it fails. See [composition](composition.md).

## 11. Scout and deepen

When many areas could explain a symptom, give each scout a different area
and a small effort limit. Request one sourced observation and the cheapest
follow-up. Pursue the most informative lead first. If none helps, improve
the reproduction before adding scouts.

## 12. Red teaming for correctness

When a claim rests on narrow examples, ask for a valid input or event
sequence that could disprove it. Derive the expected result before testing.
Keep any mismatch as a regression case. Report the limits of coverage.

## 13. Contract negotiation

When interfaces disagree, have each owner show an input and expected output.
Resolve units, ordering and errors against the governing requirements. Take
unresolved policy choices to the decision owner. Turn agreed examples into
shared checks and verify the integrated path.

## 14. Blackboard collaboration

When evidence changes across handoffs, keep permitted observations in an
existing shared record with source, revision, owner and open question.
Collect independent judgments first. Mark stale entries, separate facts from
hypotheses and retire the record when direct handoffs suffice.

## 15. Independent implementation and differential testing

For tricky compatibility work, use an independent reference or build a
second implementation if the cost is justified. Define meaningful differences
up front. Run identical inputs under equivalent conditions, minimize a
mismatch and check both outputs against the contract. Neither implementation
wins by default. Report unresolved cases at the coverage limit.

## 16. Adaptive hypothesis portfolio

When several explanations survive initial checks, track each prediction,
supporting and conflicting observations, and the next useful test. Prefer
one test that separates several predictions. Update after each result.
Pause contradicted hypotheses with a reason and reopen them if facts change.

Allow several causes to coexist. Stop when the decision is supported or no
affordable check could change it. Report residual uncertainty and preserve
time for verification.
