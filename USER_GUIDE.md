# AAC user guide

[Back to README](README.md) · [Portable skill](skills/aac-collaborate/SKILL.md) · [Pattern reference](skills/aac-collaborate/references/patterns.md)

Imagine a good tech lead. On a quick typo fix, they just handle it themselves.
When an unfamiliar database rule comes up, they ask a specialist. When three
features are independent, they split them across the team. And when two tasks
turn out to be tangled, they stop parallelizing and put one person in charge.

**Adaptive Agent Collaboration (AAC)** brings that same judgment to coding
agents. It is a portable Markdown skill that helps a primary agent choose how
to work with sub-agents (and change course as new facts show up) while staying
responsible for the final result and all project checks.

*(The online-shop examples below are illustrative walkthroughs, not live
benchmarks. AAC is experimental.)*

## Pick a pattern

Start solo. Reach for a pattern only when the task genuinely calls for it:

| What the task needs | Pattern |
| --- | --- |
| A straightforward, easily checked change | [1. Direct execution](#1-direct-execution) |
| An answer to one narrow question | [2. Specialist consultation](#2-specialist-consultation) |
| Several independent pieces of work | [3. Divide and conquer](#3-divide-and-conquer) |
| Different theories or candidate approaches | [4. Independent exploration & self-consistency](#4-independent-exploration-and-self-consistency) |
| Strong ideas spread across several proposals | [5. Mixture of Agents (MoA)](#5-mixture-of-agents-moa) |
| A test to settle competing explanations | [6. Focused debate](#6-focused-debate) |
| Comparing trade-offs tests can't score alone | [7. LLM-as-a-judge](#7-llm-as-a-judge) |
| Checking that a solution meets requirements | [8. Generator-verifier](#8-generator-verifier) |
| Fixing specific issues from feedback | [9. Evaluator-optimizer](#9-evaluator-optimizer) |
| Changing effort, models, or team shape mid-task | [10. Adaptive effort & team reshaping](#10-adaptive-effort-and-team-reshaping) |
| Many possible starting points | [11. Scout and deepen](#11-scout-and-deepen) |
| A strong claim with untested edge cases | [12. Red teaming for correctness](#12-red-teaming-for-correctness) |
| Two components disagree about an interface | [13. Contract negotiation](#13-contract-negotiation) |
| Findings keep getting lost or duplicated | [14. Blackboard collaboration](#14-blackboard-collaboration) |
| Two implementations should behave alike | [15. Independent implementation and differential testing](#15-independent-implementation-and-differential-testing) |
| Several explanations remain plausible over time | [16. Adaptive hypothesis portfolio](#16-adaptive-hypothesis-portfolio) |

## Meet the patterns

Each pattern below uses a fictional online shop to show how work, findings, and
checks move between the lead agent and any sub-agents. Use only as many
patterns as the job actually earns.

### 1. Direct execution

**Do it yourself, then check it.**

The lead agent already has the context and tools it needs. It makes the change
and verifies the result directly.

```mermaid
flowchart LR
    A[Lead agent] --> B[Make change]
    B --> C[Run checks]
    C --> D[Done]
```

**Example:** Fix a typo on the shop's checkout button and verify it renders
correctly.

**Use when** the task is clear and reliable checks exist. Stop as soon as the
change works and passes its checks.

### 2. Specialist consultation

**Ask one focused question without handing over the task.**

The lead keeps ownership of the job and asks another agent for targeted advice,
checks the evidence, and keeps going solo.

```mermaid
flowchart TD
    A[Lead agent] -->|Narrow question| B[Specialist]
    B -->|Advice + evidence| C[Lead checks advice]
    C --> D[Continue solo & verify]
```

**Example:** A checkout change raises a question about how the database handles
concurrent row updates. Ask a specialist agent to check that rule and cite the
relevant code or docs.

**Use when** one narrow knowledge gap blocks progress. Check local docs or run
a quick test first if that's faster than asking another agent.

### 3. Divide and conquer

**Split independent pieces across separate workers.**

Workers tackle non-overlapping tasks concurrently with clear ownership. The
lead integrates the pieces and tests the combined result.

```mermaid
flowchart TD
    A[Lead sets shared contract] --> B[Worker A: search]
    A --> C[Worker B: inventory]
    A --> D[Worker C: help docs]
    B --> E[Lead integrates]
    C --> E
    D --> E
    E --> F[Run combined checks]
```

**Example:** Improve product search, update inventory reporting, and revise
help pages in parallel once their shared interfaces are settled.

**Use when** tasks can advance independently without colliding on the same
files or invariants. If two pieces turn out to depend on each other, pause and
put the coupled work under one owner.

### 4. Independent exploration and self-consistency

**Have multiple agents think separately before comparing notes.**

Give each worker the exact same question, requirements, and raw evidence without
sharing your hunch or each other's findings. Compare their conclusions only
after they finish.

```mermaid
flowchart TD
    A[Same question & raw evidence] --> B[Investigator A]
    A --> C[Investigator B]
    B --> D[Compare findings & assumptions]
    C --> D
    D --> E{Real uncertainty left?}
    E -->|Yes| F[Run a test that settles it]
    E -->|No| G[Move forward with evidence]
```

**Example:** Investigate why checkout occasionally fails. Investigator A
suspects concurrent updates; Investigator B suspects expired session state.

**Use when** there's genuine uncertainty and independent paths may catch blind
spots. Seeing the same conclusion recur is a helpful signal, not proof: models
share blind spots and can make the exact same mistake, so still verify claims
that matter.

### 5. Mixture of Agents (MoA)

**Combine the best compatible parts from multiple proposals.**

The lead gathers existing proposals or specialist notes and synthesizes one
coherent candidate, keeping track of where each idea came from and flagging
conflicts honestly.

```mermaid
flowchart TD
    A[Proposal A] --> D[Combine compatible strengths]
    B[Proposal B] --> D
    C[Specialist notes] --> D
    D --> E[Single candidate]
    E --> F[Verify requirements & trade-offs]
```

**Example:** Proposal A speeds up checkout, Proposal B simplifies the code, and
a specialist spots a security fix. Combine the compatible parts and test the
result.

**Use when** several proposals each contribute something useful. Don't mash
contradictory designs together; keep incompatible options visible for further
evaluation, and verify the combined candidate like any new change.

### 6. Focused debate

**Turn competing theories into a test.**

When independent reports disagree in a way that changes what you'll build, ask
workers to challenge each other's assumptions and state concrete predictions
you can actually test.

```mermaid
flowchart TD
    A[Theory A] --> C[Exchange claims & counterexamples]
    B[Theory B] --> C
    C --> D[Pick cheapest test that tells them apart]
    D --> E[Run test & observe]
    E --> F[Check predictions against reality]
```

**Example:** The concurrency theory predicts duplicate writes under parallel
checkouts; the session theory predicts failures when a session expires. Run the
cheapest reproduction for each and compare what actually happens.

**Use when** settling a disagreement changes the fix. Skip the debate if you
already see a direct test to run, and keep uncertainty open if the test is
inconclusive.

### 7. LLM-as-a-judge

**Ask an AI evaluator to compare options against clear criteria.**

Give the evaluator comparable candidates, context, evidence, and an explicit
rubric. Use its findings to inform your decision rather than rubber-stamping a
winner.

```mermaid
flowchart TD
    A[Design A] --> D[AI evaluator]
    B[Design B] --> D
    C[Rubric + evidence] --> D
    D --> E[Critique with reasons]
    E --> F[Lead verifies claims & decides]
```

**Example:** Compare two valid search designs on readability, maintainability,
and complexity, while benchmarking speed separately with real code.

**Use when** you're weighing qualitative trade-offs a test suite can't score on
its own. Hide your preferred option when practical. Model judges share biases
and miss subtle bugs, so a judge ranking never replaces real tests or required
approvals.

### 8. Generator-verifier

**Build a candidate and check it against the contract.**

Either the lead or a worker produces a change; deterministic tools and any
required independent reviewers check the actual result.

```mermaid
flowchart TD
    A[Requirements] --> B[Build candidate]
    B --> C[Run tests & required review]
    C --> D{Checks pass?}
    D -->|Yes| E[Verified in tested scope]
    D -->|No| F[Actionable findings]
```

**Example:** Implement a checkout fix, add a reproduction test for the original
bug, run the regression suite, and request any required code review.

**Use when** a candidate has concrete requirements you can test or review. For
high-stakes changes, give an independent reviewer the requirements, diff, and
test output.

### 9. Evaluator-optimizer

**Refine a candidate using concrete failure feedback.**

Check the current draft, pinpoint a specific defect, make a targeted fix, and
re-check the updated version.

```mermaid
flowchart TD
    A[Current candidate] --> B[Check against criteria]
    B --> C{What happened?}
    C -->|Fixable bug| D[Make targeted fix]
    D --> B
    C -->|All checks pass| E[Finish up]
    C -->|Blocked or stalled| F[Revisit root cause or report blocker]
```

**Example:** A new search implementation fails an empty-results boundary test.
Fix that case, then rerun both the boundary test and the regression suite.

**Use when** feedback clearly points to an improvement. Keep notes on failed
attempts so you don't repeat them. If retries stall without new information,
step back and question the root cause instead of looping, and never weaken
tests just to get green output.

### 10. Adaptive effort and team reshaping

**Adjust the team, model, or effort as the problem shifts.**

The lead can switch patterns, spin workers up or down, reassign coupled tasks,
or adjust model choice and reasoning effort when the client exposes those
controls.

```mermaid
flowchart TD
    A[Check latest evidence & limits] --> B{What helps most now?}
    B -->|Clear next step| C[Work solo]
    B -->|Open question| D[Consult or explore]
    B -->|Coupled work| E[Merge under one owner]
    B -->|Hard reasoning gap| F[Adjust model or effort]
    C --> G[Check if it helped]
    D --> G
    E --> G
    F --> G
    G --> H{Need another change?}
    H -->|Yes| A
    H -->|No| I[Continue with simplest setup]
```

**Example:** Two workers discover that checkout and inventory updates share the
same transaction lock. The lead pauses overlapping edits, puts one owner on the
coupled fix, and keeps an independent check on the combined result.

**Use when** hidden coupling, new uncertainty, or review backlogs change what
the task needs. Always sync up and pause overlapping edits before reassigning
work, count in-flight work and review toward the same budget, and keep required
checks intact.

### 11. Scout and deepen

**Look around briefly before deciding where to spend more time.**

Checkout is slow. One scout checks page timing while another checks order processing. The page loads quickly, but saving an order takes four seconds. Follow the slow save first. Revisit the page if the timing changes.

```mermaid
flowchart TD
    A[Slow checkout] --> B[Time page load]
    A --> C[Time order processing]
    B --> D[Compare delays]
    C --> D
    D -->|Slow save| E[Trace order save]
    D -->|No useful signal| F[Improve measurements]
```

Keep inconclusive leads available. If no scout finds useful evidence, improve the reproduction or report the gap. Stop scouting when a direct check can settle the question.

### 12. Red teaming for correctness

**Try to prove one important claim wrong.**

The shop promises free shipping on orders of \$50 or more. All the examples are above \$50. A reviewer tries exactly \$50 and finds a shipping charge. Keep that example as a regression test.

```mermaid
flowchart TD
    A[Free shipping from 50] --> B[Try exactly 50]
    B --> C{Shipping charged?}
    C -->|Yes| D[Record counterexample]
    C -->|No| E[Boundary case passes]
```

Limit the review to the agreed claim and cases. Report what was checked and what remains uncertain. Finding no counterexample leaves the broader claim open.

### 13. Contract negotiation

**Agree on what crosses the boundary.**

The catalog sends prices in cents. The cart expects dollars. Both owners agree that the catalog will send 1250 cents for a \$12.50 item and the cart will display \$12.50. One integration test checks both ends.

```mermaid
flowchart TD
    A[Catalog sends cents] --> C[Agree on units and examples]
    B[Cart expects dollars] --> C
    C --> D[Check both components]
    D --> E[Verify displayed price]
```

An agreement cannot change project requirements. Escalate unresolved policy choices to the decision owner and pause only dependent work.

### 14. Blackboard collaboration

**Give everyone a common place to look up what has been checked.**

One worker reproduces a missing order on Monday’s build. Another finds a fix on Tuesday’s build. The lead keeps both entries with their versions and asks for a repeat on the current build.

```mermaid
flowchart TD
    A[Observation on old build] --> C[Shared record with versions]
    B[Finding on new build] --> C
    C --> D[Identify stale evidence]
    D --> E[Repeat on current build]
    E --> C
```

Collect independent initial judgments before sharing conclusions. Share only permitted context. Stop maintaining the board once handoffs no longer benefit from it.

### 15. Independent implementation and differential testing

**Give two versions the same inputs and look for differences.**

A new discount calculator replaces an old one. On the same basket they return \$8.99 and \$9.00. Check the shop’s rounding rule before deciding which version needs a fix.

```mermaid
flowchart TD
    A[Same basket] --> B[Old calculator]
    A --> C[New calculator]
    B --> D{Same total?}
    C --> D
    D -->|No| E[Check rounding rule]
    D -->|Yes| F[Record matching case]
```

Agreement can hide a shared mistake. A mismatch alone cannot identify the correct result. Stop at the planned coverage limit and report unresolved differences or missing expectations.

### 16. Adaptive hypothesis portfolio

**Keep alternative explanations alive while the evidence changes.**

Duplicate orders might come from a double click or an automatic retry. A single click still produces two orders after a timeout. Prioritize the retry path and compare it with a normal response. The double-click theory can still explain other cases.

```mermaid
flowchart TD
    A[Double click] --> C[Try one click with a timeout]
    B[Automatic retry] --> C
    C --> D{Duplicate order?}
    D -->|Yes| E[Check retry behavior]
    D -->|No| F[Compare other conditions]
    E --> G[Update hypotheses]
    F --> G
```

Allow multiple causes. Avoid arbitrary confidence scores or fixed effort shares. Stop when evidence supports the decision or no affordable check can change it. Report residual uncertainty and reserve required verification time.

**Choosing between two investigation patterns.** Use scout and deepen to find a promising starting point. If several explanations survive those first checks, carry their predictions into an adaptive hypothesis portfolio. When one test settles the question, move on to the fix and verification.

## Seeing patterns work together

Suppose the shop occasionally reserves the wrong stock quantity during
checkout:

1. **Start solo:** the lead reads the code and tries a quick reproduction.
2. **Explore independently:** two plausible causes remain, so two workers
   investigate separately with no spoilers.
3. **Challenge and test:** their theories clash, so a quick exchange yields a
   cheap test that tells them apart.
4. **Reorganize:** the test exposes a shared transaction dependency, so the
   lead merges the coupled fix under one owner.
5. **Verify:** the owner implements the fix and runs the test suite.
6. **Refine and finish:** a failed boundary test leads to one targeted fix,
   affected tests rerun, and the lead reports the result.

```mermaid
flowchart TD
    A[Investigate solo] --> B{Cause clear?}
    B -->|Yes| F[Implement fix]
    B -->|No| C[Explore independently]
    C --> D[Challenge theories & run test]
    D --> E{Cause supported?}
    E -->|No| M[Try another check or report gap]
    E -->|Yes| N{Shared dependency?}
    N -->|Yes| G[Merge under one owner]
    G --> F
    N -->|No| F
    F --> H[Run checks & review]
    H --> I{Result}
    I -->|Specific bug| J[Targeted fix]
    J --> H
    I -->|Theory disproved| C
    I -->|Checks pass| K[Finish & report]
    I -->|Required review unavailable| L[Report what is blocked]
```

This is just one possible route, not a mandatory script. If a test can't settle
an open question, leave the gap visible instead of guessing. The same building
blocks apply outside debugging too: on a design task, independent exploration
can feed MoA synthesis, which can feed an LLM-as-a-judge comparison and then a
verified implementation.

See [composition.md](skills/aac-collaborate/references/composition.md) and the
[worked investigation](examples/composed-investigation.md) for more detail.

## Try AAC on your own task

1. Install the [AAC skill](skills/aac-collaborate/SKILL.md) into your coding
   agent:

   ```sh
   npx skills@latest add grove/adaptive-agent-collaboration
   ```

   *(Add `-g` for a global install, or skip installing and use the URL prompt
   below for a one-off task.)*
2. Invoke it with `/aac-collaborate <your task>`, mention `aac-collaborate` by
   name in your prompt, or describe a complex task and let your client load it
   automatically (check in a fresh session that auto-loading actually fires).
3. State the goal, requirements, and any budget or permission limits without
   prescribing a collaboration pattern. Let the agent adapt as evidence arrives.

To try AAC once without installing the skill, copy and adapt this prompt:

```text
Read and apply the AAC collaboration skill at
https://github.com/grove/adaptive-agent-collaboration/blob/main/skills/aac-collaborate/SKILL.md

Choose collaboration patterns based on what the task actually needs.
Keep independent investigations separate at first, settle disagreements
with tests, and simplify once the path is clear.

Task: Diagnose and fix the intermittent checkout failure.
Requirements: Keep existing behavior intact, reproduce the failure where
feasible, and run the regression suite. Report the result, supporting
evidence, and any notable collaboration choices.
```

Swap in your own task and requirements. A straightforward change should need
only one agent.

## Signs that collaboration is working well

| Sign | What to look for |
| --- | --- |
| Purposeful delegation | Every extra agent answers a real question or handles genuinely independent work. |
| Evidence over debate | Competing theories lead to tests, and open questions stay visible until resolved. |
| Clean ownership | Workers don't collide on shared files and stay within real permissions and budgets. |
| Mid-task adaptation | The lead reshapes or scales back the team as soon as new facts warrant it. |
| Honest finish | The lead integrates the code, runs all required checks, and reports any remaining gaps. |

Remember that AAC is just Markdown guidance: it cannot grant delegation
permissions, create sandboxes, or unlock model controls your client doesn't
have. Without sub-agents, it falls back cleanly to solo work. If a required
independent review isn't available, the agent reports what is blocked rather
than treating self-review as independent.

**Use only as much collaboration as the task needs, and revisit that choice as
you learn more.**

[Try the examples](examples/native-subagents.md) · [Read the pattern reference](skills/aac-collaborate/references/patterns.md) · [Read the vision](VISION.md)
