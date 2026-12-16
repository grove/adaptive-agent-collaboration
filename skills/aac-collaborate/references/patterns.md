# Collaboration patterns

Pick the simplest pattern that fits the problem in front of you. Each flow
below uses the [primitives](primitives.md) conceptually, and any step can expand
into another pattern using [composition.md](composition.md).

These are practical engineering patterns inspired by the named AI techniques,
not literal implementations of the original research papers. Never add a pattern
just because a task feels complex.

| Family | What you need to do | Patterns |
| --- | --- | --- |
| Execution | Complete a change or ask for narrow advice | [Direct execution](#1-direct-execution) · [Specialist consultation](#2-specialist-consultation) · [Divide and conquer](#3-divide-and-conquer) |
| Exploration | Find plausible causes and decide what to investigate | [Independent exploration and self-consistency](#4-independent-exploration-and-self-consistency) · [Scout and deepen](#11-scout-and-deepen) · [Adaptive hypothesis portfolio](#16-adaptive-hypothesis-portfolio) |
| Synthesis and selection | Combine ideas or choose between proposals | [Mixture of Agents (MoA)](#5-mixture-of-agents-moa) · [Focused debate](#6-focused-debate) · [LLM-as-a-judge](#7-llm-as-a-judge) |
| Verification and improvement | Check a result or correct a failure | [Generator-verifier](#8-generator-verifier) · [Evaluator-optimizer](#9-evaluator-optimizer) · [Red teaming for correctness](#12-red-teaming-for-correctness) · [Independent implementation and differential testing](#15-independent-implementation-and-differential-testing) |
| Coordination | Agree on interfaces or share findings | [Contract negotiation](#13-contract-negotiation) · [Blackboard collaboration](#14-blackboard-collaboration) |
| Adaptation | Change assignments or effort in any family | [Adaptive effort and team reshaping](#10-adaptive-effort-and-team-reshaping) |

## 1. Direct execution

Start here when the task is clear. Make the smallest authorized change,
run the applicable checks and inspect the result. Continue alone while you
can resolve the next question cheaply. Preserve required independent review.

## 2. Specialist consultation

Ask a specialist one bounded question when a missing fact affects the next
decision. Supply the relevant context and request supporting observations.
Check the answer before using it. Resume direct work when the gap closes.
Advice alone cannot satisfy an independent approval requirement.

## 3. Divide and conquer

**Use when:** sub-tasks can move forward independently with clean interfaces,
clear ownership, and a straightforward integration plan.

**Flow:** `Fork → Delegate → Join → Integrate → Verify combined result`.

**Watch out for:** Integration is real work, not something that happens
automatically when workers finish. Only parallelize work whose interactions you
understand, and don't outrun your review capacity. If two tasks turn out to be
coupled, pause and combine or sequence them under one owner while letting
unrelated work continue.

## 4. Independent exploration and self-consistency

**Use when:** there's real uncertainty and separate attempts are likely to catch
different mistakes. (Inspired by self-consistency sampling across multiple
reasoning paths.)

**Flow:** Give each worker the exact same question, contract, and raw evidence
without your hunch or each other's answers. `Fork → Join → Compare conclusions
and evidence`. If they disagree on something that matters, follow up with a
focused challenge or test.

**Watch out for:** Agreement is a signal, not proof. Models share blind spots
and can fail the exact same way. Don't spin up lots of near-identical runs when
a single test would settle it.

## 5. Mixture of Agents (MoA)

**Use when:** multiple proposals or specialist views each have strong parts,
especially on open-ended design questions.

**Flow:** `Fork (or reuse existing reports) → Join → Synthesize → Select / Verify`.

**Watch out for:** Keep track of where each idea came from, and don't paper
over incompatible trade-offs by blending contradictory designs together.
Synthesis can introduce its own bugs, so test and review the combined result
just like any other candidate.

## 6. Focused debate

**Use when:** independent investigations disagree in a way that changes what
you'll build, and a concrete test could settle it.

**Flow:** `Exchange competing claims → Ask for counterexamples or differing
predictions → Pick the cheapest test that tells them apart → Verify → Select
(or keep uncertainty open)`.

**Watch out for:** Start with one short round, and skip the debate completely if
you already see a direct test to run. Keep original positions intact. The goal
is a test, not persuasion; an agent changing its mind isn't verification.

## 7. LLM-as-a-judge

**Use when:** you want structured help comparing candidates on readability,
maintainability, requirement coverage, or another explicit rubric.

**Flow:** `Delegate evaluation (hiding any favored answer when helpful) → Join
→ Inspect findings → Select or run a targeted check`.

**Watch out for:** Model judges share biases, miss subtle bugs, and can be
swayed by polished prose. Use deterministic tests for objective claims, and
never treat a judge score as a substitute for required review or human
sign-off.

## 8. Generator-verifier

Check a candidate against explicit requirements. Use a deterministic check
where possible and obtain any required independent review. Retain actual
results, the revision tested and coverage gaps. Route a specific failure to
correction and an unexplained failure back to investigation.

## 9. Evaluator-optimizer

When feedback identifies a fixable defect, preserve the failing observation,
make a targeted change and recheck the affected behavior on the new revision.
Continue only while another correction can make concrete progress. Revisit
the cause if the same failure repeats. Keep acceptance criteria intact.

## 10. Adaptive effort and team reshaping

**Use when:** adjusting the model, reasoning effort, delegation count, or team
structure mid-task would make a real difference.

**Flow:** `Evaluate need → Pick pattern / effort / model → Execute → Observe →
Branch or Reconfigure`. Workers can also flag friction and suggest a better
setup.

**Watch out for:** This wraps other patterns rather than generating answers
itself. Make the smallest change that addresses the friction, check whether it
helped, and return to solo work as soon as it's enough. More agents can easily
hurt quality through rework and integration drag, so stop spending extra effort
as soon as it stops paying off.

## 11. Scout and deepen

**Use when** several areas could explain a problem and a full investigation of each would be expensive.

Give each scout a distinct question and a small effort limit. Ask for an observation, its source, and the cheapest follow-up. Compare the expected value and cost of those checks. Deepen only a lead that could change the next decision.

Keep inconclusive leads available. If no scout finds useful evidence, improve the reproduction or report the gap. Stop scouting when a direct check can settle the question.

## 12. Red teaming for correctness

**Use when** an important correctness claim rests on a narrow set of examples.

Give the reviewer the requirement, revision, and claim. Ask which valid input or ordinary event sequence would contradict it. Record expected behavior before checking the candidate. Return a reproducible mismatch to the owner for correction and regression testing.

Limit the review to the agreed claim and cases. Report what was checked and what remains uncertain. Finding no counterexample leaves the broader claim open.

## 13. Contract negotiation

**Use when** a producer and a consumer rely on different assumptions about data, units, errors, or ordering.

Have each owner state what it provides or needs. Compare example inputs and outputs against the governing requirements. Resolve differences within existing authority, assign ownership, and turn the agreed examples into shared checks. Verify the integrated path.

An agreement cannot change project requirements. Escalate unresolved policy choices to the decision owner and pause only dependent work.

## 14. Blackboard collaboration

**Use when** several workers need changing evidence over multiple handoffs.

Use an existing task record or let the lead consolidate reports. Capture each observation with its source, revision, owner, and open question. Separate hypotheses from verified facts. Reconcile contradictions and mark superseded entries before relying on them.

Collect independent initial judgments before sharing conclusions. Share only permitted context. Stop maintaining the board once handoffs no longer benefit from it.

## 15. Independent implementation and differential testing

**Use when** a compatibility change or tricky algorithm warrants the cost of a second implementation or an existing independent reference.

Define the common contract, meaningful output differences, and controlled inputs first. Keep implementations separate during development. Run identical cases with comparable state, isolate a small failing input, and check both results against an independent expectation. Retain the case for regression testing.

Agreement can hide a shared mistake. A mismatch alone cannot identify the correct result. Stop at the planned coverage limit and report unresolved differences or missing expectations.

## 16. Adaptive hypothesis portfolio

**Use when** multiple causes remain credible after initial exploration and new findings could change which to investigate next.

For each live hypothesis, keep its prediction, supporting and conflicting observations, and the next useful check. Prefer a low-cost test that separates several predictions. Update the record after each result. Pause contradicted lines with a reason and reopen them if evidence changes.

Allow multiple causes. Avoid arbitrary confidence scores or fixed effort shares. Stop when evidence supports the decision or no affordable check can change it. Report residual uncertainty and reserve required verification time.
