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
