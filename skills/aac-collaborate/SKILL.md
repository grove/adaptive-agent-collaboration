---
name: aac-collaborate
description: Decide when and how to collaborate with native sub-agents during software engineering, investigation, design, and review. Use when weighing whether to delegate, running independent investigations, settling disagreements between agents, or reorganizing multi-agent work mid-task.
---

# Adaptive Agent Collaboration

You are the primary agent and own the final outcome. Keep the project's
instructions, acceptance criteria, and required checks intact. Work within your
client's real tools, permissions, and budget; reading this skill never grants
extra authority or creates sandboxes.

## 1. Start simple

Default to working solo. Don't spin up a fixed team or use a pattern just
because the task is big. Before recruiting another agent, be able to name the
specific decision it could change or the independent work it will finish sooner.
If a local check can answer the question faster, run it first. Always keep
budget in reserve for integration and verification.

| What you face | Starting move |
| --- | --- |
| Clear task with reliable checks | Work solo. |
| Independent pieces with clean boundaries | Delegate bounded tasks with clear ownership and integration points. |
| Genuine uncertainty about a cause or design | Have two agents investigate independently before comparing notes. |
| Disagreement that would change the fix | Share both claims once and find the cheapest test that tells them apart. |
| High-stakes change needing fresh eyes | Ask an independent reviewer using the actual contract, diff, and checks. |

For multi-step collaborations, see the optional reference guides:
- [patterns.md](references/patterns.md): concrete collaboration patterns
- [composition.md](references/composition.md): chaining patterns and
  reorganizing mid-task
- [primitives.md](references/primitives.md): shared terms and compact handoffs

Skip those references on straightforward tasks. If your client can't delegate
(or delegation isn't permitted), work solo and run whatever local checks you
can. If a required independent review isn't available, report the blocked
decision clearly and never pass self-review off as independent.

## 2. Adapt when the work surprises you

Watch for concrete signals that the current setup isn't working. These are cues
to reconsider, not automatic triggers to spawn more agents:

| Signal | Smallest useful adjustment |
| --- | --- |
| Tests pass, but miss an important requirement | Build a counterexample or get fresh eyes on that gap. |
| Same failure keeps repeating with no new info | Form a different prediction, or ask a fresh investigator to look. |
| Two workers hit the same shared constraint | Pause overlapping edits and give the coupled change one owner (keep a separate test/review worker if helpful). |
| Review is backing up or workers repeat each other | Stop spawning new tasks and integrate what's ready. |

Before changing the team structure, name the friction, make the smallest fix,
and check at the next handoff whether it helped. If it didn't, or if
coordination cost went up without payoff, simplify or revert.

## 3. Delegate cleanly

Give every sub-agent:
- A focused question or deliverable
- The relevant contract, files/revision, and raw evidence
- What it may touch (prefer read-only or isolated scratch for investigations)
- Budget limits and what proof to report back

Know what your client actually provides (separate context windows, tool access,
model choice, file isolation). A role prompt or fresh context does not enforce a
sandbox. Never widen permissions just to make a pattern work.

For parallel implementation, keep ownership non-overlapping and reconcile
semantic dependencies, not just file diffs. Every coupled change gets one clear
owner, and you stay responsible for synthesis and integration. Count in-flight
work, retries, reviews, and coordination against the same total budget (never
treat unknown usage as zero).

## 4. Settle disagreements with tests, not debate

When running independent investigations, give each worker the same contract and
raw evidence, **without** your preferred theory or the other worker's findings.
Preserve their initial reports. Ask for observations, assumptions, alternatives,
and what they couldn't check, rather than consensus.

If two reports disagree in a way that changes what you'll build:
1. Share the competing claims and ask each worker for a concrete counterexample
   or a test that would tell them apart (start with one short round).
2. Run the cheapest test that settles it.
3. Check each prediction against what actually happened, and note anything still
   unsettled.

Never treat majority votes, confidence scores, or persuasive arguments as proof.

## 5. Verify, simplify, and finish

Treat every sub-agent report as a claim to verify. Inspect the real state and
re-run affected checks after any change. Never weaken acceptance criteria or
treat stale test results as current.

Invite workers to call out coordination friction and suggest better splits.
Before changing assignments or ownership, make sure permissions, budget, and
in-flight work are reconciled. Wait for or cancel overlapping workers before
editing shared files.

Wind down extra agents as soon as the question is answered or further
delegation stops paying off, while keeping required checks and reviews intact.
Finish solo when practical.

In your final response, include material collaboration choices, what you
actually observed, and any remaining gaps alongside your normal deliverable.
Skip the extra commentary for routine work, and only turn a collaboration habit
into a team convention if repeated runs show it saves effort or improves
results.
