# Collaboration primitives

Use this vocabulary to describe what a collaboration is doing. An operation
may be a native agent call, a tool call, a decision by the parent, or a
combination of these. The names below describe responsibilities; they are
not an API, execution engine or source of authority. Nested work can be
coordinated by the parent when workers cannot invoke other workers directly.

| Operation | Input and result |
| --- | --- |
| **Execute** | Perform a bounded action directly and return its result and evidence. |
| **Delegate** | Assign a bounded question or deliverable to an authorized worker and retain ownership of the overall outcome. |
| **Fork** | Derive multiple assignments with specified context and dependencies from a common question or plan. Run concurrently only when supported and safe. |
| **Join** | Collect the required worker results, distinguishing complete, partial, failed, running and unavailable assignments. |
| **Exchange** | Share selected findings or a question with another worker; record what information has been exposed when independence matters. |
| **Synthesize** | Combine complementary findings into a coherent candidate or account, retaining consequential conflicts, sources and gaps. |
| **Evaluate** | Compare candidates against declared criteria and identify the basis and limits of judgments. |
| **Verify** | Inspect or execute a relevant check against independently justified expectations; return actual observations and their scope. |
| **Select** | Choose a supported candidate, retain the baseline, make an authorized provisional decision, or preserve uncertainty. |
| **Branch** | Select the next action or pattern using a stated condition and the observed result. |
| **Repeat** | Revisit a bounded question or step when further observations could change the decision. Reconcile the remaining budget. |
| **Reconfigure** | Propose or make an authorized change to assignments, dependencies, participants or communication. Reconcile active work before the change. |
| **Stop** | Finish a discretionary assignment or halt affected work with its disposition, remaining obligations and any resumption condition. |

## Handoffs

A result should be usable by the next operation. Preserve the few facts that
matter for its decision in the existing task or work record, or carry them
in the current session. Add fields only as needed.

- **Question and scope:** the relevant objective, acceptance contract,
  constraints, source or artifact revision, task ownership and permitted
  actions. A nested assignment inherits its parent's boundaries.
- **Result:** answer, hypothesis, candidate, patch, findings or other
  deliverable; its disposition (complete, unresolved, blocked, or still
  running).
- **Evidence:** source identity, actual observation, method, applicable
  conditions and gaps. Distinguish reported findings, observations checked by
  the receiver, and checks that have not run. Include evidence pointers rather
  than copying large logs.
- **Uncertainty and next action:** material competing explanations, dependent
  work, and a proposed test, decision or resumption condition.
- **Resource and ownership state:** active assignments, relevant remaining
  allowance and known or unknown effort when they affect continuation.

For an unresolved investigation, a compact handoff might be:

```yaml
question: Which mechanism permits duplicate imports?
status: unresolved
hypotheses:
  - retry state is lost after restart
  - concurrent requests race before insertion
evidence:
  - source: identified candidate revision
    observed: static inspection suggests both paths are plausible
    limit: neither failure has been reproduced
next_action: isolate a restart retry and a concurrent retry
```

This is illustrative, not a required serialization, file or tool interface.
The recipient checks that the evidence and contract apply to its actual task.

## Boundaries

Do not assume a join establishes that every worker has exited, a fresh
context is an independent oracle, a delegated worker has a separate
sandbox, or a proposed reconfiguration has taken effect. Inspect relevant
client state. Hold overlapping mutations until ownership is reconciled.

Operations never grant new permissions or change the acceptance contract.
Reconcile affected evidence when a revision, dependency, scope or governing
decision changes. Preserve required assurance even when stopping
discretionary exploration.
