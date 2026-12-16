# Adaptive Agent Collaboration

When is a second agent worth calling? When should two workers combine
their assignments, change direction or stop? AAC helps a coding agent
revisit those decisions as evidence arrives. The parent remains responsible
for the result.

| I want to… | Start here |
| --- | --- |
| Understand the collaboration patterns | [Illustrated user guide](USER_GUIDE.md) |
| Try AAC on my own task | [Portable skill](skills/aac-collaborate/SKILL.md) · [Usage](#use-aac-in-a-coding-agent) |
| See a team change course | [Worked investigation](examples/composed-investigation.md) |
| Compare delegation strategies on a simple bug | [Manual pagination pilot](experiments/pagination/README.md) |
| Test whether changing assignments helps | [Native retry experiment](experiments/retries/README.md) |
| Understand the research questions | [Vision](VISION.md) |

**Status** · Experimental. The examples are hypothetical. Client discovery
and comparative benefits remain unverified. The automated tests exercise
the manual protocol and evaluators, without running agents.

## Use AAC in a coding agent

Start with the portable [aac-collaborate skill](skills/aac-collaborate/SKILL.md).
Give your coding agent access to a reviewed revision of the skill using its
supported skill mechanism, or ask it to read the file directly for one task.
When adopting it for repeated work, check that a fresh ordinary session
actually discovers and applies it.
No AAC runtime, API key or permanent team is needed.

### Quick-start prompt

Copy this prompt into your coding agent and replace the task placeholder:

```text
Read and apply the AAC collaboration skill at https://github.com/grove/adaptive-agent-collaboration.

Adapt your collaboration strategy as the work progresses. Recruit additional agents where useful and authorized, preserve independent perspectives, resolve disagreements through evidence, and reorganize or simplify the collaboration when appropriate.

Your task: [describe the task here].
```

Use a reviewed revision when relying on AAC for repeated work. The agent
should preserve the project's instructions, acceptance criteria and required
checks, and report the result with supporting evidence and any consequential
collaboration choices.

The skill also supports direct execution. It cannot grant delegation
permission, create separate sandboxes, change model settings or enforce budgets.
Use the controls actually exposed by your client. See the
[native sub-agent examples](examples/native-subagents.md) for a practical
investigation and contrasting cases to check before relying on the skill.

## Choose how to collaborate

| Situation | Approach |
| --- | --- |
| Routine, easily checked work | Direct execution |
| Independent work with clear boundaries | Parallel delegation |
| Unresolved technical uncertainty | Independent investigation |
| Competing explanations with consequential differences | Reciprocal challenge and a discriminating test |
| A consequential claim needs independent assessment | Independent review |
| Uncertainty resolved or integration becomes the bottleneck | Reduce delegation and finish |

## Compose collaboration patterns

A pattern's findings can become the input to another pattern. For complex
tasks, combine direct execution, independent exploration, synthesis, focused
challenge, verification and bounded refinement. Revise assignments or the
composition as new evidence warrants; return to simpler execution when it
suffices. Use the skill's optional [primitives](skills/aac-collaborate/references/primitives.md),
[patterns](skills/aac-collaborate/references/patterns.md) and
[composition guide](skills/aac-collaborate/references/composition.md).

The [composed investigation](examples/composed-investigation.md) illustrates
a native sub-agent route that changes as a bug investigation exposes coupled
work. These are portable instructions and examples, not a runtime or
validated orchestration protocol.

## Compare approaches

For native coding agents, try the [retry experiment](experiments/retries/README.md).
It compares solo work, ordinary delegation, a fixed division of work and AAC.
A second comparison starts two teams with the same assignments and lets one
revise them. Both use the same task and an external checker.

### Manual comparison

The [pagination pilot](experiments/pagination/README.md) is a separate teaching
and evaluation exercise. Its runner coordinates manual handoffs across
different sessions or people. It is useful even if the client does not support
native sub-agents. Use Python 3.11+ from the repository root:

```sh
python3 -B -m unittest -v
python3 -B run.py adaptive
```

The operator supplies isolated working copies, worker sessions and a budget.
The runner executes a fixed protocol for each strategy:

| Strategy | Who works on the problem | Question |
| --- | --- | --- |
| `solo` | A submits a patch directly | Can one worker solve it? |
| `independent` | A and B propose patches separately. The owner reconciles them. | Does another proposal justify the handoff? |
| `challenge` | A and B also examine each other's original proposals once. | Does criticism reveal a missed case? |
| `adaptive` | The owner reads A's report and stops or requests B and a challenge round. | Can we reserve collaboration for unresolved questions? |

The native skill can select or change patterns more freely. Results from
the fixed manual protocol do not establish the skill's effectiveness.
Keep the conditions separate if evaluating them.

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
