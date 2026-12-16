# Adaptive Agent Collaboration

When is a second agent worth calling? AAC explores that question through
small, repeatable software engineering tasks. The first experiment asks
whether a second investigation or a round of criticism helps diagnose a
pagination bug.

This is an early experiment. There are no comparative agent results yet.

## Try a session

Use Python 3.11+ from the repository root. No packages or API keys are needed.

```sh
python3 -B -m unittest -v
python3 -B run.py adaptive
```

The runner prints assignments. You relay them to people or coding agents in
separate sessions and paste their reports back. It controls who sees which
report and when. You supply the sessions, isolated working copies and budget.
See the [experiment guide](experiments/pagination/README.md) before sharing
any files with participants.

## Choose how to collaborate

| Strategy | Who works on the problem | Question |
| --- | --- | --- |
| `solo` | A submits a patch directly | Can one worker solve it? |
| `independent` | A and B propose patches separately. The owner reconciles them. | Does another proposal justify the handoff? |
| `challenge` | A and B also examine each other's original proposals once. | Does criticism reveal a missed case? |
| `adaptive` | The owner reads A's report and stops or requests B and a challenge round. | Can we reserve collaboration for unresolved questions? |

For example, two investigators might disagree about whether missing records
require concurrent writes. Replaying the failure on a fixed input can settle
that question more cheaply than another round of discussion. Once the issue
is understood, a single worker can finish the correction. Agreement still
leaves the patch to be checked.

## Relationship to AASE

[Adaptive Agentic Software Engineering](https://github.com/grove/adaptive-agentic-software-engineering)
defines how a project owns delivery, preserves acceptance criteria and verifies
results. AAC studies a narrower decision within that process. Given an objective
and a budget, how should workers share the investigation?

Either project can be used independently. The project commissioning the work
retains authority over acceptance, integration and release. Stopping a trial
ends discretionary investigation. All required verification still applies.

## Contributing

Bring a small task where collaboration changed a decision or wasted effort.
Include the starting state, what each worker saw, the competing explanations,
an independent check and the cost or missing measurements. Failures and
inconclusive comparisons are useful. See the [Apache 2.0 license](LICENSE).
