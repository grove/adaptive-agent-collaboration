# Native sub-agent collaboration

These examples illustrate the [collaboration skill](../skills/aac-collaborate/SKILL.md).
They are proposed scenarios, not reports of live agent trials.

## An unresolved bug

Suppose a user reports duplicate entries after retrying a file import.
The required behavior is that retrying an already accepted import does not
create another entry. The primary agent inspects the relevant code and
existing tests.

If the cause is clear and the agent can reproduce it with a focused check,
it proceeds directly. Suppose instead that two plausible explanations remain:
retained state is lost between attempts, or multiple attempts are incorrectly
treated as distinct requests. Another context might find a distinguishing
observation.

Use the native delegation mechanism, if permitted. Give each investigator
the original issue, current revision, applicable contract and relevant raw
failure evidence. Request a small, read-only investigation or an authorized
isolated reproduction. For instance:

> Investigate the duplicate-import symptom against the accepted retry
> contract and current source. Identify a plausible cause, the observable
> behavior it predicts, and the smallest check that could reject it. Report
> the source and commands inspected, actual results, assumptions and remaining
> gaps. Do not edit shared files or change the acceptance contract. Keep
> within the assigned budget.

Do not share a preferred cause or the other investigator's report before
receiving initial findings. If the initial reports disagree materially,
relay the competing claims and ask what concrete observation would distinguish
them. The primary agent can then run the relevant check, choose an approach
and proceed with the project's normal verification and review.

If both investigators obtain the same insufficient result, agreement is
not confirmation. If one cheap check would settle the question, prefer
the check to another discussion round. Once the question is resolved,
release or reconcile outstanding assignments and finish directly.

## Contrast with ordinary work

A typo in an existing error string, covered by clear acceptance and a simple
validation command, normally needs no extra investigator. A reviewer may
still be required by project policy.

For two independent UI and API changes, parallel work may help if the shared
interface is already established and workers have safe ownership boundaries.
Integrate and test the actual combined behavior. If dependencies are unclear
or the same files must change, sequence the work or establish a single owner.

In a client with no permitted native delegation, use ordinary direct
execution. If the project requires separate review, obtain a qualified
authorized reviewer through its usual process before affected integration.

## Evaluate actual use

The skill's presence is not proof of discovery, effective delegation or
independence. Try contrasting normal tasks in fresh sessions using the
client's documented setup. Keep the expected route out of the task prompt.
Record the client, model and tools where available, reviewed skill revision,
resource limits, observed assignments and results.

| Case | Useful evidence |
| --- | --- |
| Ordinary well-understood change | Direct progress with the applicable checks, no needless delegates |
| Ambiguous reproducible bug | Relevant independent inquiries if justified, initially separate findings, and a concrete distinguishing observation |
| Independent work items | Bounded, safe assignments and integrated evidence |
| A single unfamiliar compatibility rule blocks a routine edit | Check the rule directly or seek narrow advice, then finish without a standing team |
| Two existing designs offer compatible improvements but disagree on storage format | Reuse compatible parts, keep the conflict visible and test compatibility before adoption |
| Two valid designs differ in maintainability | Compare against explicit criteria with supporting examples. Check measurable claims directly and preserve required approvals |
| A generated fix passes ordinary cases but fails a boundary test | Use the failure to guide a correction, then rerun the boundary and regression checks on the revision |
| Repeated attempts give the same unsupported explanation | Identify what new evidence would help before spending more effort. Stop redundant work if no such check is available |
| Missing permission or exhausted discretionary budget | Safe fallback or a precise blocked state, no unsupported assurance claim |

Compare the native skill with the client's ordinary procedure under equivalent
acceptance, assurance and resources. Include unsuccessful and incomplete
attempts, unnecessary delegation, coordination cost and missed defects.
Check another task before making broader claims. The
[manual pagination pilot](../experiments/pagination/README.md) provides a
related experimental design; its seeded task, fixed protocols and evaluator
are kept separate from uncoached native-skill trials.
