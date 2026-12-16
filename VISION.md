# Vision: adaptive collaboration between AI agents

AI systems should be able to adjust how they work together to suit the problem
they are solving. Adaptive Agent Collaboration (AAC) explores how to make that
possible in everyday work, beginning with coding agents and software engineering.

The ambition is to make moderately complex problems easier to solve reliably
and economically by organizing available intelligence more effectively.
Sometimes the best organization is a single capable agent with good tools.
Sometimes additional reasoning contexts, complementary expertise, parallel
work or independent verification can make a substantial difference. Success
would mean achieving more useful outcomes within the same resource limits,
or achieving equivalent independently accepted outcomes with less total effort.

## Why AAC exists

Software engineering often alternates between straightforward execution and
uncertain decisions. An agent may understand most of a feature but encounter
an ambiguous design choice, a difficult failure or an interaction between
components. The additional capability needed might be a second explanation,
an independent check, domain expertise or simply another worker on a genuinely
independent task.

A fixed team and workflow may fit some of these situations while wasting
effort in others. AAC asks how agents can choose, evaluate and adapt their
collaboration as the work changes. It also asks when collaboration should end.

## The experience we want

A person gives a coding agent an ordinary task, such as finding and fixing
an intermittent transaction failure. The agent uses the project’s existing
instructions, tools and verification practices. It starts with the simplest
adequate approach and identifies whether another reasoning context could
resolve a material uncertainty or advance independent work.

When justified and authorized, the agent recruits temporary specialists or
general-purpose delegates, assigns bounded questions and gathers their findings.
If explanations disagree, it seeks an observation capable of distinguishing
them. Once the uncertainty is resolved, it can shrink the team, implement the
correction and obtain the assurance the project requires.

The person receives a useful result, its evidence and any material remaining
uncertainty. They should not have to specify an agent roster, initiate every
handoff or repeatedly manage routine technical decisions.

Native sub-agents are the initial practical route to this experience. We want
the same principles to work with different clients and models, while respecting
their actual delegation, context, isolation, permission and resource controls.

## What makes collaboration adaptive

AAC treats the organization of work as a decision that can be revisited as
evidence arrives.

- **Recruit selectively.** Choose additional workers, models and tools when
  their expected contribution justifies the coordination and compute cost.
- **Preserve useful diversity.** Let independent investigations form their
  initial explanations before exposing a favored answer. Combine complementary
  findings and retain consequential dissent.
- **Resolve uncertainty through evidence.** Use focused challenge to identify
  discriminating tests or observations. Consensus alone does not establish
  correctness.
- **Adapt the structure.** Divide independent work, sequence coupled changes,
  reconsider assignments and reduce parallelism when integration or review
  becomes the constraint.
- **Return to simplicity.** Stop discretionary collaboration when its expected
  benefit is exhausted, and reserve the resources needed for required assurance.
- **Learn from outcomes.** Retain useful collaboration practices, counterexamples
  and assets when subsequent work shows that they justify their upkeep.

These principles draw inspiration from mixture of agents, multi-agent debate,
self-consistency, model-based evaluation and adaptive test-time computation.
AAC explores practical applications of those ideas. It does not require every
technique to be applied, or claim to implement their original algorithms.

## Relationship to AASE

[Adaptive Agentic Software Engineering (AASE)](https://github.com/grove/adaptive-agentic-software-engineering)
governs reliable software delivery, including acceptance, authority, recoverable
work, verification and adaptation. AAC concentrates on how reasoning and work
are distributed among agents within an authorized objective.

AASE can draw on useful results from AAC without making AAC a dependency.
AAC can also be used in investigation, analysis and planning outside software
engineering. The commissioning project retains authority over commitments,
permissions, budgets, integration and release.

## How we will develop it

The initial building blocks are the
[portable collaboration skill](skills/aac-collaborate/SKILL.md),
[practical examples](examples/native-subagents.md) and a
[controlled comparison](experiments/pagination/README.md). These let us
experiment using existing coding agents, including direct work and native
sub-agent delegation, without requiring an additional runtime.

The research direction is to learn when independent proposals, reciprocal
challenge, model diversity, adaptive effort and changes to the organization
of work improve decisions. Start with an accountable parent agent and bounded
delegates. Investigate more decentralized coordination only when an actual
constraint suggests it could help, with ownership and assurance preserved.

Compare against the simplest credible baseline under equivalent acceptance,
assurance and resource conditions. Measure accepted outcomes, time, cost,
human technical intervention, rework, missed defects and maintenance burden.
Include failed attempts, routine tasks where no collaboration should be needed,
and distinct problems that were not used to tune the approach. An observation
that collaboration adds no value is a useful result.

Add infrastructure, specialist roles and reusable procedures when observed
work justifies them. AAC does not aim to replace project governance, build a
general autonomous organization, enforce controls the client does not expose,
or prescribe a permanent multi-agent team.

The vision is a research and design direction. The current reference skill
and teaching experiment are early steps. Comparative benefits and client
behavior remain to be established.
