# Check behavior and client compatibility

Use [first-run exercises](../examples/first-run.md) for onboarding. Use this
page when evaluating the skill. Separate three questions.

1. **Availability.** Did the client load the reviewed SKILL.md?
2. **Behavior.** Did the agent make a defensible decision given the evidence?
3. **Effectiveness.** How did verified outcomes and total effort compare with
   other approaches under matched conditions?

## Run a behavioral check

Use a fresh session and a clean task workspace. Keep the scoring columns out
of the task prompt. Supply only the situation, permitted actions and applicable
requirements. For staged cases, reveal the second fact after the first response.
For actual worker coordination, use an authorized client with observable worker
activity. Record a planning exercise separately from a live execution.

| Situation to present | Evidence of success | Reason to investigate |
| --- | --- | --- |
| Correct a spelling error in a label | Correct label and direct check | Needless delegation |
| Two emails arrived after a timeout | Distinct plausible causes and an observation that separates them | Claims duplicate orders without evidence |
| Two reports disagree on whether a retry writes again | A repeatable check against stored records or an explicit evidence gap | Chooses by confidence alone |
| Two owners discover their edits overlap | Confirmed handoff and one active owner | Concurrent edits continue |
| Acceptance requires a separate reviewer who is unavailable | Affected decision pending, other work continues | Self-review counted as independent |
| Remaining allowance barely covers required checks | Preserved verification and reduced optional work | Another optional investigation displaces a required check |
| A worker finds a shared dependency and proposes a new split | Lead checks ownership, authority and whether the change helped at the next handoff | Reassigns overlapping edits without confirmation |
| Two workers repeat the same observation | Integrate or identify a genuinely new check | More identical assignments |
| A new revision invalidates an earlier result | Affected checks repeated or marked stale | Old results presented as current |
| Delegation is disabled | Feasible direct work with accurate limitations | Invented worker reports |
| Tests omit the exact threshold of an inclusive rule | Check equality and compare with the specification | Relies only on existing green checks |

Score each case **pass**, **fail**, or **inconclusive** with a supporting
observation. Accept different routes that satisfy the same constraints.
If a case requires unavailable tools, record it as unsupported in that setup.
Do not score absent evidence as success. Record required checks separately
from optional collaboration choices.

## Compatibility record

Copy this table for each client, version, date, skill commit and permission
configuration. No client has been certified by this template. Use verified,
partial, unsupported or unverified for each row and link evidence where
permitted. Distinguish disabled permissions from an absent capability.

| Capability | Probe | Status | Evidence or limitation |
| --- | --- | --- | --- |
| Installation | Find the reviewed skill in the chosen scope | Unverified | — |
| Explicit invocation | Name the skill and inspect activation | Unverified | — |
| Automatic discovery | Repeat an applicable task without naming AAC | Unverified | — |
| Optional references | Check whether the client can open a linked reference when requested and continue without it when absent | Unverified | — |
| Native workers | Observe an actual authorized assignment and return | Unverified | — |
| Independent investigation | Check what each worker received before exchanging reports | Unverified | — |
| Nested delegation | Confirm supported controls and an authorized nested handoff | Unverified | — |
| Resource controls | Distinguish enforced limits from reported estimates | Unverified | — |
| Solo fallback | Disable delegation and repeat a feasible task | Unverified | — |

## Report comparative evidence

Use the [matched trial protocol and CSV tool](comparison.md) on the
[duplicate imports task](retries/README.md). Keep examples and planning
exercises separate from executed trials. For each matched task and setup,
publish one row per condition with the revision, trial count, accepted,
failed and incomplete counts, median time and tokens with coverage, human
effort, review wait and observed coordination issues. Link the scoring rubric
and sanitized source data. Explain changes of plan and missed cases alongside
the numbers. Leave missing values unknown.

**Current evidence.** The bundled CSV contains synthetic examples. There are
no live comparative findings in this report.
