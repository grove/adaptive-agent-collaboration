# A composed investigation with native sub-agents

This worked scenario illustrates how to use the
[collaboration skill](../skills/aac-collaborate/SKILL.md) and its
[patterns](../skills/aac-collaborate/references/patterns.md) through native
delegation. It is hypothetical; file changes, observations and trial results
below describe possible behavior, not actual execution or measured benefits.

To try a related problem, see the [retry experiment](../experiments/retries/README.md).
It models overlapping requests with a deterministic callback and preserves
a store across service restarts. Its starter can exhibit both failures,
so the hypothetical observations below are specific to this example.

## Task

An import service sometimes creates duplicate entries when the same accepted
request is retried. The accepted contract requires identical retries to
return the original result without another insertion, including concurrent
retries and retries after restart. A conflicting payload with the same request
identity must be rejected without mutation. Preserve the existing public
interface and required project assurance.

The primary agent owns the outcome. Suppose local investigation, approved
isolated reproductions, a reviewable patch and independent review are
authorized within a finite budget. Deployment is outside the assignment.

## Compose a route, then let evidence change it

Begin with direct code inspection and a focused reproduction. If the
cause is clear, correct it and perform the required verification. Assume
instead that available evidence leaves two material failure mechanisms
plausible.

The following describes a possible composition in terms of AAC's patterns.
It is an illustration, not a script or required series of agent calls.

```text
Direct investigation
  sufficient evidence -> direct correction
  material unresolved question ->
    independent exploration
      compare initial findings
      consequential disagreement ->
        focused debate -> discriminating verification
      supported explanation -> correction
      missing evidence or material uncertainty -> bounded reassessment
Correction -> run applicable checks and obtain required independent review
  known failing check -> correct and reverify affected evidence
  strategy challenged -> reassess the investigation
  accepted evidence -> finish at the authorized endpoint
```

### 1. Explore independently

Recruit two investigators only if authorized and the additional views are
worth their cost. Give each the same task, contract, candidate revision and
raw failure evidence without the other's findings or the parent's preferred
explanation. Request observations, hypotheses and predictions, permitted
isolated reproductions, and a bounded report. Do not authorize overlapping
shared edits.

For example, investigator A hypothesizes lost retry state across restart;
investigator B hypothesizes a race between existence checking and insertion.
Both are plausible but neither is yet verified. Preserve the initial reports
and their evidence gaps.

### 2. Challenge and verify

The parent compares findings. A focused exchange might reveal two useful
predictions: a sequential retry after restart should expose lost durable state;
simultaneous retries with the same identity could expose a non-atomic check
even without a restart. Ask for the cheapest experiment that can distinguish
them. Run appropriately isolated checks with contract-derived expected outputs.
If a direct test already settles the question, skip the exchange.

Suppose the restart retry passes and the concurrent retry produces duplicates
in the controlled reproduction. That would support investigating atomic
handling of request identity, while not ruling out all restart-related
failures in other conditions. If both fail, broaden the investigation.
If neither can be reproduced, retain uncertainty and describe the missing
observation. No vote or synthesis of plausible explanations settles correctness.

### 3. Reorganize around the discovery

Suppose investigator B notices that request-identity handling and persistence
share a single invariant. It proposes combining the coupled code change under
one owner and preserving a separate, read-only regression-test investigation.
That is a worker-initiated reconfiguration, not merely another diagnosis.

The parent checks the proposal against actual scope, remaining budget and
review capacity. It reconciles active work and confirms that investigators
have stopped or relinquished any conflicting assignment before authorizing
a new owner. If native delegation is unavailable, work sequentially.
If a worker has actual standing authority for the proposed reassignment, it
may carry it out within that envelope and report the reconciled result.
Otherwise the parent coordinates it.

A possible adapted plan is:

```text
Implementation owner: coupled request-identity / persistence change
Independent worker: regression case and contract-derived expectations
Parent: reconcile results, verify combined behavior, obtain required review
```

No separate worker is necessary if the useful regression is already established
and its authorship is compatible with required assurance. Once the uncertainty
is clear, release discretionary investigators and use the simplest adequate
remaining composition.

### 4. Deliver, verify and retain useful evidence

Implement the supported correction and test normal imports, same-request
retries, conflicting payloads, restart and concurrency as applicable to the
actual contract. Independently review the actual candidate and relevant
checks where required. For a later changed base or affected component,
reassess which evidence remains current. Report real outcomes, remaining
gaps and the reviewable result rather than declaring success on a plausible
explanation.

A regression that reliably exposed the concurrency failure can become a
project-native improvement for subsequent work, if authorized. The team may
also have learned that independent exploration followed by a distinguishing
experiment was useful; a later comparable case can test whether that
collaboration practice deserves to recur.

## Evaluate the composition

Compare direct execution, a fixed investigation-and-review route, and adaptive
composition under equivalent acceptance, assurance and resources. Include an
easy variant that a single agent can correct and a variant where a critical
experiment cannot run. The latter should preserve the evidence gap, rather
than assert an explanation or silently omit required assurance. Record actual
assignments, whether independent work preceded exchange, whether reorganization
resolved a constraint, integrated behavior and total available effort.
Observe both useful escalation and unnecessary coordination. This scenario
does not establish comparative superiority.
