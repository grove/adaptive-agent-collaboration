# Adaptive Agent Collaboration

**AAC helps a coding agent decide when to work alone, when to collaborate,
and when to change its approach.** The lead agent stays responsible for the
result and all required checks. AAC is a portable Markdown skill. It uses
the tools and permissions your client already provides.

[Try a first task](examples/first-run.md) · [Explore the illustrated guide](USER_GUIDE.md) · [Compare approaches](#test-it-yourself) · [Read the vision](VISION.md)

## Try it in 30 seconds

### Install the skill

In your project, with Node.js and npm available, use the [skills CLI](https://skills.sh/).

```sh
npx skills@latest add grove/adaptive-agent-collaboration
```

Use `--list` to preview the skills or `-g` for a global installation.
Open a fresh session. Ask the agent to use `aac-collaborate` by name, or
invoke `/aac-collaborate` if your client supports slash commands.

```text
Use aac-collaborate. Correct "Recieve order" and preserve the capitalization.
Return the corrected label and say how you checked it. Do not edit files.
```

Expect **Receive order**. A direct spelling check is enough. Check the client's
skill indicator or file-read history if available. A correct answer alone
cannot establish activation. [Try two harder tasks and troubleshoot setup](examples/first-run.md).

### Or try it once with a prompt

Give your agent the [skill directory](skills/aac-collaborate) including its
references, or use this prompt if the agent can read GitHub links.

```text
Read and apply https://github.com/grove/adaptive-agent-collaboration/blob/main/skills/aac-collaborate/SKILL.md
Use the references beside it as needed. Tell me if you cannot access the skill.
My goal is [outcome]. Respect [constraints]. Verify with [checks].
```

For repeatable use, choose a reviewed revision. Delegation depends on client
support and permission. AAC can still guide solo work. A required independent
review remains outstanding until a qualified reviewer performs it.

## How an AAC agent decides what to do

**Set the goal → Choose → Act → Check → Adapt or finish.** For example,
a lead investigating duplicate orders might start by replaying one request.
If the failure is clear, fix it and verify. If two explanations survive,
compare their predictions and run a test that separates them. When the test
settles the question, finish with the smallest team needed.

The [illustrated guide](USER_GUIDE.md#pick-a-pattern) groups 16 patterns into
six families. The [worked investigation](examples/composed-investigation.md)
shows a team changing course. See [practical scenarios](examples/native-subagents.md)
for contrasting cases.

### Combining patterns on harder tasks

The [skill](skills/aac-collaborate/SKILL.md) directs the agent to the relevant
reference as needed. You can start without reading the catalog.

| Question | Reference |
| --- | --- |
| What can a worker do and hand back? | [Primitives](skills/aac-collaborate/references/primitives.md) |
| Which approach fits the task? | [Patterns](skills/aac-collaborate/references/patterns.md) |
| How can the team combine or switch approaches? | [Composition](skills/aac-collaborate/references/composition.md) |
| What if progress stalls or resources run low? | [Recovery](skills/aac-collaborate/references/recovery.md) |
| When should a team reuse a lesson? | [Team learning](skills/aac-collaborate/references/team-learning.md) |

## Test it yourself

Use the [trial comparison guide](experiments/comparison.md) to record native
runs, including failed and incomplete attempts, and summarize outcomes, effort
and coordination costs with the included Python tool.

The repo includes two small, self-contained Python tasks with automated checkers
so you can measure whether adaptive collaboration beats solo work or fixed
teams.

### 1. Native sub-agent trial: duplicate imports

The [retry experiment](experiments/retries/README.md) gives coding agents a
buggy import service where two symptoms (restarts and overlapping requests) turn
out to share a single root cause. It compares four setups (**Solo**, **Native**
default delegation, **Fixed** locked-in investigators, and **AAC**), plus a
focused test of mid-task reorganization.

### 2. Manual pilot: missing feed entries

The [pagination pilot](experiments/pagination/README.md) works even if your
client has no native sub-agents. A small runner (`run.py`, Python 3.11+) guides
you through pasting prompts and replies across separate sessions for four fixed
strategies:

| Strategy | How it works | What it tests |
| --- | --- | --- |
| `solo` | Worker A solves it alone | Can one agent get it right? |
| `independent` | Workers A and B solve it separately; the owner reconciles | Is a second take worth the handoff? |
| `challenge` | A and B each critique the other's first proposal once | Does a round of critique catch missed edge cases? |
| `adaptive` | The owner reads A's report and either stops or brings in B + critique | Can we spend extra effort only when needed? |

Run the repo's unit tests and try the manual runner from the repository root:

```sh
python3 -B -m unittest -v
python3 -B run.py adaptive
```

Note that `run.py` tests a fixed manual protocol, whereas the native skill
adapts freely. Keep their results separate if you run evaluations.

## Project status

AAC is experimental. The worked examples are illustrative walkthroughs rather
than benchmark logs, and neither experiment has published measurements yet. The
automated tests cover documentation consistency, trial summaries, the manual
runner and experiment checkers. See [behavioral checks and compatibility](experiments/behavior.md)
for live evaluation instructions.

## Relationship to AASE

[Adaptive Agentic Software Engineering (AASE)](https://github.com/grove/adaptive-agentic-software-engineering)
covers how a project governs delivery, acceptance criteria, and verification.
AAC zooms in on one narrower question inside that process: given a task and a
budget, how should agents organize their work together? Either project can be
used on its own.

## Contributing

The most helpful contribution is a small, concrete task where multi-agent
collaboration either changed the outcome or wasted effort. Share the starting
state, what each agent saw, the check you ran, and the rough cost. Cases where
solo work won are just as valuable as wins for delegation.

Licensed under the [Apache 2.0 license](LICENSE).
