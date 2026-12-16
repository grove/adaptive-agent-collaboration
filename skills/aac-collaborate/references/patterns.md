# Collaboration patterns

Use a pattern to address a specific need. The sequences below use the
[primitives](primitives.md); their steps are conceptual, and each may expand
into another pattern using the [composition guidance](composition.md).
Input and output are shared handoffs rather than a required data format.

These are practical engineering applications inspired by the named reasoning
techniques. They are not implementations or replications of the original
research algorithms. Choose the simplest sufficient variant; no technique is
required just because a task is complex.

## Direct execution and specialist consultation

**Use when:** the task is clear, or one narrow question needs expertise or
another reasoning context.

**Input:** bounded objective and applicable checks.

- Direct: execute → verify → stop or continue.
- Consultation: delegate a narrow question → join → evaluate the answer and
  its evidence → continue direct work.

**Output:** an observed result, or advice qualified by its evidence and limits.
A worker's advice is not an approval or independent verification by itself.
Stop consultation when the question is answered or another check is cheaper.

## Divide and conquer

**Use when:** assignments can advance independently with clear contracts,
prerequisites, ownership and an integration path.

**Input:** work items, dependencies and applicable shared interfaces.

Fork → delegate → join → integrate within authority → verify the combined
behavior. Integration is a bounded execution step, not a consequence of a
successful join. Parallelize only work whose interactions are understood
well enough; review capacity and outstanding commitments constrain concurrency.

**Output:** integrated candidate or partial results with unresolved dependencies.
If an assignment discovers coupled work, reconcile ownership, sequence or
combine affected tasks, then continue unaffected ready work.

## Independent exploration and self-consistency

**Use when:** uncertainty across possible solutions matters and independent
attempts may expose different errors. Classical self-consistency samples
multiple reasoning paths and aggregates their final answers.

**Input:** same governing question and criteria, with sufficient raw evidence.
Keep the initial proposals separate, including the parent's preferred answer.

Fork independent attempts → join → compare conclusions and evidence. For
objective, comparable answers, aggregation can summarize which conclusion
recurs. For open-ended proposals, compare their claims and constraints.
Investigate material contradictions with a focused challenge or check.

**Output:** candidates, common findings, disagreements and unresolved questions.
Agreement is useful as a signal, not evidence of correctness; shared model
assumptions can produce correlated errors. Stop when a sufficient check or
supported decision is available. Avoid generating many near-identical attempts.

## Mixture of Agents (MoA)

**Use when:** more than one proposal or perspective could contribute useful
parts of a solution, especially on an open-ended design question.

**Input:** independent proposals or complementary specialist reports with
their supporting observations.

Fork or reuse applicable existing reports → join → synthesize. Preserve
provenance and incompatible claims instead of blending contradictory designs.
Additional synthesis layers are optional and need a reason. Select or verify
the resulting candidate as appropriate.

**Output:** one coherent candidate with traceable contributions, trade-offs,
unresolved disagreements and required checks. Synthesis can introduce errors;
apply the same contract and assurance as for a single-agent candidate.

## Focused multi-agent debate

**Use when:** initially separate interpretations materially disagree and a
distinguishing observation could change the decision.

**Input:** original findings, governing contract, candidate revision and
unresolved claims.

Exchange competing claims → ask for concrete counterexamples or differing
predictions → identify the least costly authorized discriminating test →
verify → select, retain uncertainty, or repeat if another round is justified.
Preserve original positions. Start with a focused exchange rather than a
long debate; a direct experiment may make exchange unnecessary.

**Output:** tested predictions, supported explanation or remaining uncertainty,
and the next appropriate action. Persuasion or consensus is not the goal.
Do not treat a changed opinion as verification.

## LLM-as-a-judge

**Use when:** an evaluator can help compare candidates on requirements,
maintainability, relevance or another explicit criterion.

**Input:** comparable candidates, rubric, actual context and evidence.

Delegate an evaluation (prefer assessment without seeing a favored answer
when helpful) → join → evaluate the findings → select or request a targeted
check. Seek grounded findings and explain unknowns; use independent expected
results or deterministic checks for objective claims.

**Output:** ranked or qualified assessments and actionable findings. Judges can
share biases, miss defects or prefer a persuasive answer. A model score cannot
substitute for required evidence, independent assurance or human approval.

## Generator–verifier and evaluator–optimizer

**Use when:** a candidate can be checked against an acceptance contract or
improved through attributable feedback.

**Input:** current revision, acceptance, relevant checks and candidate change.

Execute or delegate generation → verify through appropriate tools and required
independent review → branch on actual results. Correct known failures; return
a material unresolved question to investigation. Repeat only if progress
warrants it. Recheck affected evidence on the new candidate and integration
base.

**Output:** a verified candidate within the examined scope, a precise set of
findings to resolve, or an explicit blocked state. Preserve failed observations.
Do not adjust criteria or retry failures merely to get green status.

## Adaptive compute and organizational adaptation

**Use when:** the choice of model, reasoning effort, delegation, structure or
continued investigation materially affects the work.

**Input:** current objective and evidence, unresolved question, actual
available controls and remaining resources including required assurance.

Evaluate the need → select direct work, a pattern, model or effort level within
authority → execute → observe → branch or reconfigure. Workers may surface
coordination friction and propose a better arrangement. Choose the smallest
justified change and observe its effect; return to direct work when sufficient.
Use the client's actual controls and do not assume worker-initiated
reconfiguration is supported or authorized.

**Output:** the useful result plus material allocation decisions, observed
effects and remaining limits. This is an allocation and adaptation strategy,
not an independent answer generator, and it may wrap any other pattern.
Extra work can reduce quality through correlated errors, rework or integration
overhead. Stop when discretionary effort no longer earns its cost; maintain the
outcome and required checks.
