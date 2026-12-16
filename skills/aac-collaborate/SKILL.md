---
name: aac-collaborate
description: Select and adapt collaboration with native sub-agents for software engineering, investigation, design, and review. Use when deciding whether to delegate, when independent work or explanations could help, or when coordinating, composing, or adapting collaboration patterns and resolving disagreement among agents.
---

# Adaptive agent collaboration

Keep the authorized outcome, acceptance conditions, project instructions and
required checks intact. Work as the primary agent accountable for completing the
assignment. Apply this skill within the client's actual tools, permissions and
resource limits. Reading the skill grants no additional authority.

## Allocate effort

Start with the simplest adequate approach. Consider the unresolved question,
consequence of a mistake, dependencies, ability to check the result, cost of
another context and remaining budget. Use deterministic tools when they can
resolve the question. Reserve capacity for required assurance and integration.

Before adding a worker, name the decision their result could change or
the independent work they could finish sooner. If a local check can answer
the question more cheaply, run it first. Choose the simplest option that
could change the decision. Reconsider it as evidence arrives.

| Need | Smallest useful approach |
| --- | --- |
| Clear task with reliable checks | Work directly and verify. |
| One narrow knowledge gap | Consult a specialist on that question, check the advice and resume direct work. |
| Independent work with clear boundaries | Divide and conquer with distinct owners and an integration check. |
| Uncertain cause or approach | Explore independently. Compare results for self-consistency and check shared assumptions. |
| Existing proposals have complementary strengths | Use Mixture of Agents synthesis. Reuse reports, trace contributions and flag incompatible claims. Verify the combined proposal. |
| Competing explanations predict different outcomes | Run the distinguishing test. Use focused debate if the predictions need clarification. |
| Comparable options involve judgment calls | If a second opinion would help, use an AI evaluator (LLM-as-a-judge) with explicit criteria and evidence. Withhold preferences where practical. A ranking cannot grant approval. |
| A candidate has a checkable requirement | Use generator–verifier with a tool or qualified reviewer. |
| A consequential change warrants independent assessment | Give a qualified reviewer the requirements, candidate and evidence. Preserve all required reviews. |
| Feedback identifies a correctable defect | Use evaluator–optimizer. Correct the defect and recheck the revision. If progress stalls, revisit the cause before retrying. |

For an advanced pattern, read its section in [patterns](references/patterns.md)
before applying it. For combinations and changes of plan, read
[composition](references/composition.md).
Use [primitives](references/primitives.md) for its operations and handoffs.
A small, direct task does not require these references or a workflow record.

Do not create a fixed roster or require each pattern on every task.
If delegation is unavailable or unauthorized, use direct work and feasible
checks. If required independent assurance cannot be obtained, report the
specific blocked acceptance or integration decision and continue unaffected
authorized work. Do not describe self-review as independent.

## Reconsider the plan

Look for observable reasons to revisit a decision even when the current
answer seems convincing. These cues invite a check, never automatic delegation.

| Observation | Smallest useful response |
| --- | --- |
| Tests pass but never exercise a consequential requirement | Construct a counterexample or seek an independent assessment of that gap. |
| Repeated attempts produce the same failure without new evidence | Identify a different prediction or ask a fresh investigator for one. |
| Two workers discover the same shared constraint | Reconcile active work, then give the coupled change one owner. Keep a separate check if useful. |
| Review is backing up or workers repeat each other's findings | Pause new assignments and integrate what is ready. |

Adapt effort as well as assignments. If a specific unresolved question
justifies a different model or reasoning effort, use only available,
authorized controls. Compare the new evidence with what was missing.
Return to simpler work once the decision is supported.

For a material change, identify the problem, the smallest adjustment and
what would show it helped. Check the result at the next handoff. Simplify
or reverse the change if the original problem persists or costs increase
without a compensating benefit. No separate log is needed for routine work.

## Delegate deliberately

Give each worker a bounded question or deliverable, governing contract,
relevant source revision and context, permitted actions, budget and requested
evidence. Confirm what the client actually supports, including separate
reasoning contexts, access to source and tools, model selection if available,
and whether concurrent edits can be isolated. Never broaden permissions to
enable a pattern. Do not assume a role label or a fresh context enforces
isolation or independence.

Prefer read-only investigation or authorized isolated scratch when several
workers address the same question. For parallel implementation, assign
nonoverlapping or otherwise safely coordinated work and reconcile semantic
dependencies as well as file changes. Ensure one accountable owner for each
coupled change. Keep the parent responsible for synthesis and integration.
Account for in-flight work, review, corrections and coordination in the same
available budget; do not treat unknown usage as zero.

## Resolve disagreement

When exploring alternatives independently, give workers the same relevant
contract and raw evidence without the preferred answer or each other's
conclusions. Preserve initial findings. Ask for concrete observations,
assumptions, plausible alternatives and evidence gaps rather than agreement.

If a consequential disagreement remains, relay the competing claims and
request a concrete counterexample, predicted difference or test capable of
distinguishing them. Start with one focused exchange. Continue only if further
investigation is worth its cost. Run the cheapest
authorized, relevant observation that can change the decision. Check the
predictions against the result and retain material dissent or uncertainty.
Do not use majority voting, confidence scores or persuasive arguments as
substitutes for checking observable behavior.

## Reconcile and finish

Integrate only evidence-backed conclusions or an explicitly provisional
choice within authority. Confirm the current state and affected checks; an
agent report is a claim to inspect. Keep any required independent review and
approval practices. Do not weaken acceptance or treat an earlier result as
current after a material change.

Reconsider collaboration when evidence changes, attempts stop producing useful
observations or review/integration capacity is saturated. Invite workers to
report coordination problems and propose changes when they find them. Use the
composition guidance for material changes to assignments or dependencies;
reconcile authority, budget and active work before carrying them out. Stop
unnecessary delegation when the question is resolved, uncertainty is immaterial to the
next action, or further discretionary work cannot justify its cost within
budget. Do not terminate required assurance to save effort. If supported,
wait for or cancel outstanding workers as appropriate and verify ownership
before editing overlapping work. Continue directly when practical.

Report material collaboration choices, observations, unresolved findings,
and known limitations alongside the normal outcome evidence. Preserve useful
counterexamples or lessons in existing project records when they warrant reuse.
Routine choices need no extra report. The skill does not establish productivity
improvement; compare accepted results and total effort before retaining a
recurring collaboration practice.
