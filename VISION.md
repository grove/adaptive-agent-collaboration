# Vision

AI agents shouldn't be stuck choosing between working completely alone or
following a rigid, human-designed org chart. People should set the goal,
constraints, and boundaries; agents should figure out how to organize and
reorganize their own teamwork as they learn what the problem actually needs.

Adaptive Agent Collaboration (AAC) explores how to make that practical in
everyday engineering, starting with coding agents. Sometimes the best team is
one capable agent with good tools. Sometimes a second perspective, parallel
work, or an independent check makes all the difference. The goal is simple:
better, more reliable outcomes for the same budget, or the same verified outcome
with less wasted effort.

The [portable skill](skills/aac-collaborate/SKILL.md) puts this idea into a
decision cycle. **Set the goal → Choose → Act → Check → Adapt or finish.**
The research question is whether revisiting these choices improves verified
outcomes at comparable cost. The [evaluation plan](experiments/behavior.md)
separates client support, observed behavior and comparative results.

## Why fixed workflows fall short

Software engineering swings back and forth between straightforward execution
and genuine uncertainty. An agent might cruise through most of a feature, then
hit a subtle race condition, an ambiguous design trade-off, or an unexpected
interaction between two modules.

A fixed multi-agent pipeline treats every task the same: it burns tokens on
routine changes and gets in the way when two supposedly separate sub-tasks turn
out to be tangled. AAC treats team structure as a live decision that changes
with the evidence, including knowing when to stop collaborating and finish solo.

## What the experience should feel like

Imagine handing a coding agent an ordinary task, like tracking down an
intermittent transaction bug. You don't pick a team roster, wire up handoffs,
or micromanage every turn.

1. **Start simple.** The agent inspects the code using your repo's normal tools
   and checks. If the cause is obvious, it fixes it and moves on.
2. **Bring in help when stuck.** When two plausible theories remain, the agent
   spins up temporary investigators with clean, unbiased context and focused
   questions.
3. **Adapt when the picture changes.** If a worker discovers that two
   assignments touch the same transaction invariant, it says so and proposes
   merging them under one owner while another worker writes an independent
   reproduction. The team reshapes itself without waiting for a human to redraw
   the diagram.
4. **Test instead of arguing.** When two agents disagree, they look for the
   cheapest test that settles it.
5. **Simplify and deliver.** Once the root cause is clear, the extra agents
   stand down. The primary agent implements the fix, runs the required checks
   and review, and reports the result along with real evidence and any open
   questions.

## Beyond top-down orchestration

The ambition here goes past a central orchestrator picking patterns from a
menu. Workers often spot trouble before the lead agent does: hidden coupling,
duplicate effort, missing expertise, or review bottlenecks.

AAC explores **bounded self-organization**:
- Workers can flag friction and propose a better split of work, different
  handoffs, or simpler coordination.
- Today, with parent-controlled sub-agents, the primary agent receives those
  proposals and makes the approved changes.
- Where clients support delegated authority and safe ownership boundaries,
  workers may eventually carry out routine reorganizations directly.

One rule never bends: reorganizing a team never creates new permissions,
expands the budget, weakens acceptance criteria, or lets an agent skip required
review.

## Core principles

- **Start solo.** Add another agent only when its expected value beats the cost
  of coordinating it.
- **Protect independent thinking.** Let investigators form their own theories
  before showing them a preferred answer or a peer's conclusions.
- **Settle disagreements with evidence.** Agreement isn't proof; find the test
  or observation that distinguishes competing claims.
- **Reshape the team around the work.** Combine coupled tasks under one owner,
  and throttle parallelism when integration or review becomes the bottleneck.
- **Know when to stop.** End discretionary collaboration once the uncertainty
  is gone, and keep budget for verification.
- **Keep what actually works.** Turn recurring wins into lightweight project
  practices; drop what doesn't pay for itself.

These ideas draw loosely from mixture of agents, multi-agent debate,
self-consistency, LLM-as-a-judge, and adaptive test-time compute. AAC borrows
the practical intuition behind them rather than trying to replicate academic
algorithms verbatim.

## How we'll test it

Right now AAC consists of the [portable skill](skills/aac-collaborate/SKILL.md),
[practical examples](examples/native-subagents.md), a
[manual pagination pilot](experiments/pagination/README.md), and a
[native retry experiment](experiments/retries/README.md). That lets us test
adaptive collaboration in real coding agents without building a new runtime
first.

The central research question is whether agents can spot and fix coordination
problems that no workflow designer predicted. To find out honestly:

- Compare fixed splits, parent-led adaptation, and worker-proposed
  reorganization against a strong **solo baseline** under the same rules,
  checks, and budget.
- Track total cost (including the overhead of proposing and switching plans),
  not just final pass rates.
- Include easy tasks (where delegating is a mistake), failed runs, and fresh
  problems never used to tune the skill.
- Treat "collaboration didn't help here" as a useful finding, not a failure.

We'll add infrastructure or specialist roles only when real experiments prove
they're worth the upkeep.

## Relationship to AASE

[Adaptive Agentic Software Engineering (AASE)](https://github.com/grove/adaptive-agentic-software-engineering)
defines how a project governs delivery, acceptance, and verification. AAC
focuses on how agents share reasoning and execution inside an authorized task.
AASE can adopt what works from AAC without depending on it, and AAC can also be
used outside software engineering for investigation, analysis, and planning.
