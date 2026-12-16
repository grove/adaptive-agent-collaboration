# Vision: adaptive collaboration between AI agents

AI agents should be able to organize and reorganize their own collaboration
as they work on a problem. Adaptive Agent Collaboration (AAC) explores how to
make that possible in everyday work, beginning with coding agents and software
engineering. People establish the objective, constraints and authority;
agents should be able to adapt how they pursue that objective together as
they discover what the work requires.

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
An investigator might discover that two assignments depend on the same
transaction invariant and propose combining them under one owner. Another
might identify an independent reproduction that could run while work
continues. The agents can use these observations to change their division of
work, rather than waiting for a human to redesign the team.

If explanations disagree, the agents seek an observation capable of
distinguishing them. Once the uncertainty is resolved, they can simplify the
team, implement the correction and obtain the assurance the project requires.

The person receives a useful result, its evidence and any material remaining
uncertainty. They should not have to specify an agent roster, initiate every
handoff or repeatedly manage routine technical decisions.

## Agents adapting their own collaboration

The ambition goes beyond an orchestrator following a predefined sequence or
selecting from a catalog of patterns. Agents should be able to recognize when
the way they are working together has become a constraint, propose a better
organization and change it within their authority.

The ability to initiate organizational changes should not belong exclusively
to a central coordinator. Workers may encounter dependencies, missing expertise,
redundant investigation or integration conflicts before the outcome owner
does. AAC explores how they can surface ready work, suggest
different assignments, request help or propose changes to communication and
coordination. With appropriate delegated authority and enforceable ownership,
workers could also carry out some of those changes themselves. This is
bounded self-organization: adaptation of the organization serving an agreed
outcome, with an accountable owner and intact acceptance and assurance.

The arrangement need not remain central, decentralized, parallel or
sequential throughout a task. An owner-led investigation might split into
independent inquiries, use a short peer challenge to resolve disagreement,
combine coupled work, and return to single-agent execution. Who participates,
what they own, which decisions they can make, and how they exchange findings
are all potential subjects of adaptation. Agents might also devise a better
way to exchange intermediate findings or resolve a new coordination problem
that the original plan did not anticipate. They can propose and test such
changes, observe their effects, and keep, revise or reverse them. The value of
a change depends on the evidence and its total cost.

Native sub-agents coordinated by a parent are the starting point. Where they
cannot communicate directly or change assignments themselves, the parent can
relay proposals and coordinate authorized changes. More delegated or peer
coordination is an experimental direction where the client supports it and
the need is established. Respect actual context, isolation and resource
controls. An agent cannot create authority, enlarge its budget, bypass a
required review or take over contested work by proposing a new organization.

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
- **Adapt the structure.** Let workers and the owner identify organizational
  friction. Revise roles, assignments, dependencies and communication when
  justified; reduce parallelism when integration or review becomes the
  constraint.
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
[practical examples](examples/native-subagents.md), a
[manual comparison](experiments/pagination/README.md) and a
[native reorganization experiment](experiments/retries/README.md). These let us
experiment using existing coding agents, including direct work and native
sub-agent delegation, without requiring an additional runtime.

The research direction is to learn when independent proposals, reciprocal
challenge, model diversity, adaptive effort and changes to the organization
of work improve decisions. Start with an accountable parent agent and bounded
delegates. Investigate more delegated or decentralized coordination when an
actual constraint suggests it could help.

A central question is whether agents can discover and resolve organizational
problems that no workflow designer anticipated. Compare fixed coordination,
owner-directed adaptation and worker-initiated proposals for reorganization.
Where supported and authorized, investigate agents carrying out organizational
changes within standing delegation. Distinguish who detects the problem,
proposes the change, decides it and executes it. Observe whether the new
arrangement actually addresses the constraint, and whether the system
recognizes when to simplify or revert it. A collaboration practice discovered
in one task can become a candidate for reuse if it proves useful on another.
Preserve ownership and assurance in every comparison.

Compare against the simplest credible baseline under equivalent acceptance,
assurance and resource conditions. Measure accepted outcomes, time, cost,
human technical intervention, rework, missed defects and maintenance burden.
Include the overhead of detecting, negotiating and implementing organizational
changes as well as any avoided duplication or coordination delays.
Include failed attempts, routine tasks where no collaboration should be needed,
and distinct problems that were not used to tune the approach. An observation
that collaboration adds no value is a useful result.

Add infrastructure, specialist roles and reusable procedures when observed
work justifies them. AAC's scope is adaptive collaboration around authorized
work. It does not aim to replace project governance, enforce controls the
client does not expose, or prescribe a permanent multi-agent team.

The vision is a research and design direction. The current reference skill
and teaching experiment are early steps. Comparative benefits and client
behavior remain to be established.
