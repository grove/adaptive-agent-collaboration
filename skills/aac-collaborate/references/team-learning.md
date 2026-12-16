# Team structures, retrospectives and pattern discovery

Change how agents coordinate only when a concrete constraint makes the
current arrangement costly or ineffective. The primary agent remains
responsible for integration and the final result across every structure.

## Choose how information moves

| Structure | Useful signal | How it works | When to simplify |
| --- | --- | --- | --- |
| Centralized | One shared decision controls progress | Workers send evidence to the lead, who reconciles it and assigns the next change. | Finish solo once the decision is settled. |
| Hierarchical | The lead is delaying several genuinely independent workstreams | Give each authorized sub-lead a bounded deliverable, scope, remaining allowance and integration check. | Flatten the team when handoffs obscure evidence or changes become coupled. |
| Peer exchange | Two owners need to reconcile incompatible predictions | After independent findings are preserved, exchange only the disputed claims and seek one distinguishing test. | End the exchange when the test is clear or another round adds no information. |
| Shared workspace | Several workers repeat checks because findings change often | Record permitted observations with sources, revisions and owners in an existing task record. | Retire stale entries and return to direct handoffs once the evidence stabilizes. |

Use only client-supported communication and delegation. If workers cannot
talk directly, the lead can relay findings. If nested delegation is unavailable,
the lead coordinates permitted assignments directly. If a shared record is
unavailable, summarize at handoffs. Preserve independent initial judgments
before sharing. Select different specialists or models only for a specific
capability gap within existing permissions and the same total budget.

## Try a change safely

Use the [handoff rules](composition.md) before changing ownership. Confirm
the previous owner has stopped or relinquished overlapping edits. Keep the
same requirements, remaining resources and review obligations. Name an
observable benefit and a reason to reverse the change.

For example, a search worker and a catalog worker repeatedly ask the lead
which price units to use. Let them exchange one example through the lead
and check it against the documented interface. If the shared example resolves
the ambiguity, return to separate work and run the integration test. If both
must edit the same converter, pause overlapping edits and give it one owner.

## Capture a useful lesson

After a consequential change, answer these questions in the existing task
report or another permitted record. Skip routine cases.

- What constraint appeared, on which task and revision?
- What changed, who authorized it, and what simpler alternative was available?
- What changed in the outcome, review wait, rework or total effort? Which
  measurements are missing? What else could explain the result?
- Under what conditions should someone try this again or avoid it?

Keep only shareable task evidence. Do not assume persistent memory or write
new project policy. When an earlier lesson is available, check its revision,
constraints, tools and failure cases against the current task. Discard stale
advice. Recheck the expected effect even when the contexts look similar.

## Discover and evaluate a new pattern

1. Identify a recurring gap in [existing patterns](patterns.md) and their
   combinations. Reuse an existing approach if it already fits.
2. Propose the smallest reversible change. Specify its trigger, participants,
   permitted inputs, handoff, expected evidence, effort limit and stop rule.
3. Try it within the current authorization only. If the proposed mechanism
   is unavailable, use the simplest feasible alternative and record the limit.
4. Compare with the simpler approach under equal acceptance conditions and
   budgets. Include failures and coordination costs. A single observation
   supports a candidate for further testing.
5. Repeat on a fresh task, including a case where the change should be skipped.
   Seek normal project review before adopting a durable pattern. Preserve
   inconclusive results and retire a candidate when its costs outweigh benefits.

### A candidate worth testing

Suppose workers repeatedly discover a broken interface only at integration,
even after agreeing on examples. Try exchanging the first executable example
as soon as either side can run it. Each owner checks the same example locally
before broadening the change. Keep a single owner for the shared example.

Limit the trial to one exchange. Stop if the interface is already stable or
the exchange delays unrelated work. Compare integration failures, rework
and total time with ordinary contract negotiation. Include a stable-interface
task to measure overhead. If existing contract checks already provide the
same feedback, keep the existing pattern.
