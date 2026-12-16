# Adaptive Agent Collaboration

Coding agents usually work in one of two modes: do everything alone, or follow a
rigid multi-agent pipeline. **Adaptive Agent Collaboration (AAC)** is a
lightweight skill that helps a coding agent decide *as it works* when to stay
solo, when to bring in another agent, how to settle disagreements with tests
instead of debate, and when to simplify and finish.

There is no runtime, framework, API key, or permanent agent team to set up.
It's just plain Markdown instructions your coding agent can use today, plus two
small Python experiments to test whether adaptive teamwork actually helps.

| I want to… | Start here |
| --- | --- |
| See the collaboration patterns visually | [Illustrated user guide](USER_GUIDE.md) |
| Try AAC on a real task right now | [Install & quick start](#try-it-in-30-seconds) · [Portable skill](skills/aac-collaborate/SKILL.md) |
| See what adaptive teamwork looks like | [Practical scenarios](examples/native-subagents.md) · [Worked investigation](examples/composed-investigation.md) |
| Test whether reorganizing sub-agents helps | [Retry experiment](experiments/retries/README.md) |
| Compare delegation strategies by hand | [Pagination pilot](experiments/pagination/README.md) |
| Read the long-term research idea | [Vision](VISION.md) |

## Try it in 30 seconds

### Install the skill

Install `aac-collaborate` into your coding agent with [`skills`](https://skills.sh/):

```sh
npx skills@latest add grove/adaptive-agent-collaboration
```

Add `-g` to install it globally instead of just the current project, or `--list`
to preview what will be installed first.

Once installed, invoke it in your coding agent in any of three ways:

- **Slash command (most reliable):** `/aac-collaborate <your task>`
- **By name:** `"Use the aac-collaborate skill to <your task>"`
- **Automatic:** describe a complex task and mention sub-agents if helpful
  (check in a fresh session that your client actually loads the skill)

State the goal, constraints, and checks, and let the agent decide whether extra
sub-agents are worth it rather than prescribing a pattern up front.

### Or try it once with a prompt

Copy this prompt into your coding agent and fill in your task:

```text
Read and apply the AAC collaboration skill at https://github.com/grove/adaptive-agent-collaboration/blob/main/skills/aac-collaborate/SKILL.md

Adapt how you collaborate as you learn more about the problem. Work solo when
that's simplest, bring in extra agents only when they add real value, keep
independent investigations separate at first, settle disagreements with tests,
and simplify once the path is clear.

Your task: [describe your task here]
```

AAC works with whatever sub-agent tools, permissions, and budgets your client
already gives you. It cannot grant new permissions or create sandboxes, and if
your client doesn't support sub-agents, the skill falls back cleanly to solo
work. The primary agent always stays responsible for the final result and all
project checks.

## How an AAC agent decides what to do

Start solo. Only add another agent when you can name the specific question it
will answer or the independent work it can finish sooner.

| What's happening | What to do |
| --- | --- |
| Straightforward task with clear checks | Work solo |
| Independent pieces with clean boundaries | Split the work and run in parallel |
| Real uncertainty about the cause or design | Have two agents investigate separately (no spoilers) |
| Competing theories that lead to different fixes | Run the cheapest test that tells them apart |
| High-stakes change that needs fresh eyes | Ask an independent reviewer |
| The answer is clear, or coordination is slowing you down | Wind down extra agents and finish solo |

### Combining patterns on harder tasks

Complex tasks rarely fit a single pattern. An agent might start solo, spin up
two independent investigators when a bug resists an obvious fix, run a quick
test to settle their competing theories, merge two tangled tasks under one
owner, and finish solo with an independent review.

When a task needs more structure, the skill links to three optional reference
guides:
- [Primitives](skills/aac-collaborate/references/primitives.md): shared names
  for collaboration actions and clean handoffs
- [Patterns](skills/aac-collaborate/references/patterns.md): building blocks
  like parallel work, independent exploration, debate, synthesis, and review
- [Composition](skills/aac-collaborate/references/composition.md): how to
  chain patterns together and reorganize mid-task

See [examples/composed-investigation.md](examples/composed-investigation.md) for
a step-by-step walkthrough of a team changing course mid-investigation.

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
automated tests verify `run.py` and the two experiment checkers, and cover trial summaries without calling
live agents.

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
