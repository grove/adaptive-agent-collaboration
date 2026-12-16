# Collaboration patterns

Pick the simplest pattern that fits the problem in front of you. Each flow
below uses the [primitives](primitives.md) conceptually, and any step can expand
into another pattern using [composition.md](composition.md).

These are practical engineering patterns inspired by the named AI techniques,
not literal implementations of the original research papers. Never add a pattern
just because a task feels complex.

## 1. Direct work & quick consultation

**Use when:** the task is clear, or you only need a specialist opinion on one
narrow question.

**Flow:**
- *Solo:* `Execute → Verify → Stop` (or keep going).
- *Consultation:* `Delegate narrow question → Join → Evaluate evidence → Continue solo`.

**Watch out for:** A worker's advice isn't proof or an independent approval.
Stop consulting once the question is answered or a direct check is cheaper.

## 2. Divide and conquer

**Use when:** sub-tasks can move forward independently with clean interfaces,
clear ownership, and a straightforward integration plan.

**Flow:** `Fork → Delegate → Join → Integrate → Verify combined result`.

**Watch out for:** Integration is real work, not something that happens
automatically when workers finish. Only parallelize work whose interactions you
understand, and don't outrun your review capacity. If two tasks turn out to be
coupled, pause and combine or sequence them under one owner while letting
unrelated work continue.

## 3. Independent exploration & self-consistency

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

## 4. Mixture of Agents (synthesis)

**Use when:** multiple proposals or specialist views each have strong parts,
especially on open-ended design questions.

**Flow:** `Fork (or reuse existing reports) → Join → Synthesize → Select / Verify`.

**Watch out for:** Keep track of where each idea came from, and don't paper
over incompatible trade-offs by blending contradictory designs together.
Synthesis can introduce its own bugs, so test and review the combined result
just like any other candidate.

## 5. Focused debate

**Use when:** independent investigations disagree in a way that changes what
you'll build, and a concrete test could settle it.

**Flow:** `Exchange competing claims → Ask for counterexamples or differing
predictions → Pick the cheapest test that tells them apart → Verify → Select
(or keep uncertainty open)`.

**Watch out for:** Start with one short round, and skip the debate completely if
you already see a direct test to run. Keep original positions intact. The goal
is a test, not persuasion; an agent changing its mind isn't verification.

## 6. LLM-as-a-judge

**Use when:** you want structured help comparing candidates on readability,
maintainability, requirement coverage, or another explicit rubric.

**Flow:** `Delegate evaluation (hiding any favored answer when helpful) → Join
→ Inspect findings → Select or run a targeted check`.

**Watch out for:** Model judges share biases, miss subtle bugs, and can be
swayed by polished prose. Use deterministic tests for objective claims, and
never treat a judge score as a substitute for required review or human
sign-off.

## 7. Generator–verifier (refine loop)

**Use when:** a candidate can be checked against clear acceptance tests and
improved with concrete, actionable feedback.

**Flow:** `Execute / Delegate draft → Verify (tools + required review) → Branch`.
Fix clear failures directly; bounce deeper unknowns back to investigation. Only
repeat while each pass makes real progress, and re-check affected tests after
every edit.

**Watch out for:** Keep records of failed attempts. Never weaken tests or retry
blindly just to get green output.

## 8. Adaptive effort & team reshaping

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

## 9. Scout and deepen

**Use when** several areas could explain a problem and a full investigation of each would be expensive.

Give each scout a distinct question and a small effort limit. Ask for an observation, its source, and the cheapest follow-up. Compare the expected value and cost of those checks. Deepen only a lead that could change the next decision.

Keep inconclusive leads available. If no scout finds useful evidence, improve the reproduction or report the gap. Stop scouting when a direct check can settle the question.

## 10. Red teaming for correctness

**Use when** an important correctness claim rests on a narrow set of examples.

Give the reviewer the requirement, revision, and claim. Ask which valid input or ordinary event sequence would contradict it. Record expected behavior before checking the candidate. Return a reproducible mismatch to the owner for correction and regression testing.

Limit the review to the agreed claim and cases. Report what was checked and what remains uncertain. Finding no counterexample leaves the broader claim open.

## 11. Contract negotiation

**Use when** a producer and a consumer rely on different assumptions about data, units, errors, or ordering.

Have each owner state what it provides or needs. Compare example inputs and outputs against the governing requirements. Resolve differences within existing authority, assign ownership, and turn the agreed examples into shared checks. Verify the integrated path.

An agreement cannot change project requirements. Escalate unresolved policy choices to the decision owner and pause only dependent work.

## 12. Blackboard collaboration

**Use when** several workers need changing evidence over multiple handoffs.

Use an existing task record or let the lead consolidate reports. Capture each observation with its source, revision, owner, and open question. Separate hypotheses from verified facts. Reconcile contradictions and mark superseded entries before relying on them.

Collect independent initial judgments before sharing conclusions. Share only permitted context. Stop maintaining the board once handoffs no longer benefit from it.

## 13. Independent implementation and differential testing

**Use when** a compatibility change or tricky algorithm warrants the cost of a second implementation or an existing independent reference.

Define the common contract, meaningful output differences, and controlled inputs first. Keep implementations separate during development. Run identical cases with comparable state, isolate a small failing input, and check both results against an independent expectation. Retain the case for regression testing.

Agreement can hide a shared mistake. A mismatch alone cannot identify the correct result. Stop at the planned coverage limit and report unresolved differences or missing expectations.

## 14. Adaptive hypothesis portfolio

**Use when** multiple causes remain credible after initial exploration and new findings could change which to investigate next.

For each live hypothesis, keep its prediction, supporting and conflicting observations, and the next useful check. Prefer a low-cost test that separates several predictions. Update the record after each result. Pause contradicted lines with a reason and reopen them if evidence changes.

Allow multiple causes. Avoid arbitrary confidence scores or fixed effort shares. Stop when evidence supports the decision or no affordable check can change it. Report residual uncertainty and reserve required verification time.
