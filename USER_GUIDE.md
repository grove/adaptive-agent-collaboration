# AAC user guide

[Back to the project](README.md) · [Agent skill](skills/aac-collaborate/SKILL.md) · [Pattern reference](skills/aac-collaborate/references/patterns.md)

Adaptive Agent Collaboration (AAC) helps an AI agent decide how to work with other agents as a task unfolds. An agent is an AI assistant that can reason about a task, use available tools and carry out authorized work.

Imagine a project lead who can do a small job alone, consult a specialist, organize a team, or ask someone to check a result. A good lead chooses the right approach for the situation and changes it when new information arrives.

AAC applies that idea to software work. It supplies a portable set of instructions for a coding agent. The agent leading the work remains accountable for the outcome, integration and required checks.

The examples in this guide are illustrative. AAC is experimental, and its comparative benefits have yet to be demonstrated.

## Choose a pattern

Each pattern handles a particular need. The following table is a quick way to find the right one.

| What does the task need? | Pattern |
| --- | --- |
| A straightforward, checkable change | [Direct execution](#1-direct-execution) |
| An answer to a narrow question | [Specialist consultation](#2-specialist-consultation) |
| Several separate pieces of work | [Divide and conquer](#3-divide-and-conquer) |
| Different possible explanations or solutions | [Independent exploration and self-consistency](#4-independent-exploration-and-self-consistency) |
| Useful contributions from several proposals | [Mixture of Agents](#5-mixture-of-agents-moa) |
| Evidence to resolve a disagreement | [Focused multi-agent debate](#6-focused-multi-agent-debate) |
| A comparison involving qualitative judgment | [LLM-as-a-judge](#7-llm-as-a-judge) |
| A check that a result meets its requirements | [Generator–verifier](#8-generatorverifier) |
| A correction based on evaluation feedback | [Evaluator–optimizer](#9-evaluatoroptimizer) |
| A different allocation of effort or organization | [Adaptive compute and organizational adaptation](#10-adaptive-compute-and-organizational-adaptation) |

## Meet the patterns

The examples follow an imaginary team improving an online shop. The diagrams show how information and assignments move between the lead agent, any workers, and the checks. Each task may use as few or as many of these patterns as its evidence and constraints justify.

### 1. Direct execution

**Do it yourself, then check it.**

The lead agent already has the information and tools it needs. It completes the task and verifies the outcome.

```mermaid
flowchart LR
    A[Lead agent] --> B[Make change]
    B --> C[Run checks]
    C --> D[Result]
```

**Example.** Correct a typo on the shop's checkout button and check that it displays correctly.

**Useful when** the task is clear and a reliable check is available. Stop when the required outcome and checks are satisfied.

### 2. Specialist consultation

**Ask someone who can answer a specific question.**

The lead keeps ownership of the task and asks a worker for focused advice. It evaluates the findings and uses them to continue.

```mermaid
flowchart TD
    A[Lead agent] -->|Narrow question| B[Specialist]
    B -->|Advice and evidence| C[Lead evaluates advice]
    C --> D[Continue work and verify]
```

**Example.** A checkout change raises a question about how the database handles concurrent updates. Ask a worker to investigate that rule and report relevant evidence.

**Useful when** a narrow knowledge gap matters. Check readily available documentation or run a cheap test first if either can answer the question.

### 3. Divide and conquer

**Give independent pieces of a job to different workers.**

Assignments proceed concurrently within clear ownership boundaries. The lead combines the results and tests how they work together.

```mermaid
flowchart TD
    A[Lead defines shared requirements] --> B[Worker A changes search]
    A --> C[Worker B changes inventory]
    A --> D[Worker C updates docs]
    B --> E[Lead integrates results]
    C --> E
    D --> E
    E --> F[Combined checks]
```

**Example.** Improve product search, update inventory reporting and revise help pages in parallel, if their interfaces and dependencies are settled.

**Useful when** work can proceed independently and edits can be safely coordinated. If two assignments turn out to depend on each other, reconsider their boundaries or put the coupled change under one owner.

### 4. Independent exploration and self-consistency

**Ask several agents to think about the same problem independently.**

Give each worker the same question, requirements and relevant raw evidence. Compare their initial findings only after they have formed their own conclusions.

```mermaid
flowchart TD
    A[Same question and evidence] --> B[Independent investigation A]
    A --> C[Independent investigation B]
    B --> D[Compare observations and assumptions]
    C --> D
    D --> E{Important uncertainty?}
    E -->|Yes| F[Seek a distinguishing check]
    E -->|No| G[Proceed with supported findings]
```

**Example.** Investigate why a checkout occasionally fails. One worker suspects concurrent updates, while another suspects missing session data.

**Useful when** different reasoning paths may reveal overlooked possibilities. Self-consistency can indicate which conclusion recurs across independent attempts. Shared assumptions can still lead everyone to the same mistake, so verify consequential claims.

### 5. Mixture of Agents (MoA)

**Combine the compatible strengths of different ideas.**

The lead collects existing proposals or complementary specialist reports and creates a coherent candidate, retaining the evidence behind contributions and any unresolved conflicts.

```mermaid
flowchart TD
    A[Proposal A] --> D[Synthesize compatible contributions]
    B[Proposal B] --> D
    C[Specialist findings] --> D
    D --> E[Coherent candidate]
    E --> F[Check requirements and trade-offs]
```

**Example.** One design makes checkout faster, another simplifies the code and a specialist identifies a security improvement. Combine compatible contributions and test the resulting design.

**Useful when** different proposals contain valuable parts. Preserve incompatible options for further evaluation. Synthesis can introduce new problems, and the combined candidate still needs verification.

### 6. Focused multi-agent debate

**Let competing explanations face a test.**

When independent findings materially disagree, the lead asks workers to challenge assumptions and make predictions that can be checked.

```mermaid
flowchart TD
    A[Explanation A] --> C[Exchange claims and counterexamples]
    B[Explanation B] --> C
    C --> D[Choose a distinguishing test]
    D --> E[Observe actual behavior]
    E --> F[Assess both explanations]
```

**Example.** The concurrency explanation predicts duplicate updates under simultaneous purchases. The session explanation predicts failures when a session expires. Reproduce the relevant conditions and compare observations with the predictions.

**Useful when** resolving a disagreement would change the decision. Prefer a direct experiment when it is cheaper than further discussion. Keep unresolved uncertainty visible if the test is inconclusive.

### 7. LLM-as-a-judge

**Ask an AI to assess competing options against explicit criteria.**

Provide comparable candidates, relevant context, evidence and an evaluation rubric. The lead uses the resulting assessment to inform its decision.

```mermaid
flowchart TD
    A[Design A] --> D[AI evaluator]
    B[Design B] --> D
    C[Criteria and evidence] --> D
    D --> E[Assessment with reasons]
    E --> F[Lead checks claims and decides]
```

**Example.** Compare two valid search designs using maintainability, readability and implementation complexity as criteria. Measure any performance claims separately.

**Useful when** qualitative evaluation could help select a candidate. Where practical, keep the evaluator unaware of the lead's preference. AI judgments can share biases and overlook defects. Required tests, independent assurance and approval still apply.

### 8. Generator–verifier

**Create a solution and check it against requirements.**

A candidate comes from the lead or a worker. Appropriate tools and required reviewers check the actual result.

```mermaid
flowchart TD
    A[Requirements] --> B[Generate candidate]
    B --> C[Run tests and applicable review]
    C --> D{Checks satisfied?}
    D -->|Yes| E[Verified within checked scope]
    D -->|No| F[Findings to resolve]
```

**Example.** Implement a checkout fix, run a test that reproduces the original failure, run regression tests and obtain any required independent review.

**Useful when** a candidate has checkable acceptance conditions. Independent review is especially valuable for consequential changes. It requires an appropriately independent reviewer with the requirements, candidate and evidence.

### 9. Evaluator–optimizer

**Improve a result using specific feedback.**

Evaluate the current candidate, identify a defect or improvement, make a targeted revision and check again.

```mermaid
flowchart TD
    A[Current candidate] --> B[Evaluate against criteria]
    B --> C{What do checks show?}
    C -->|Specific correctable gap| D[Revise candidate]
    D --> B
    C -->|Requirements satisfied| E[Finish applicable checks]
    C -->|Unresolved blocker| F[Reinvestigate or report blocker]
```

**Example.** A new search implementation fails a boundary test for empty results. Correct the defect, then rerun the boundary test and relevant regression checks.

**Useful when** feedback can guide a meaningful improvement. Reconsider the cause when repeated efforts yield no new evidence. Retain failed observations so the next attempt can learn from them. Stop discretionary refinement when its cost exceeds its likely value. Keep the original acceptance criteria intact.

### 10. Adaptive compute and organizational adaptation

**Change the way the team works when the situation changes.**

The lead can choose a different pattern, add or release workers, revise assignments, or adjust model selection and reasoning effort where the client supports and authorizes those controls.

```mermaid
flowchart TD
    A[Observe current evidence and constraints] --> B{What would help next?}
    B -->|Clear next step| C[Work directly]
    B -->|Independent question| D[Recruit or consult]
    B -->|Coupled work| E[Reassign or combine work]
    B -->|Reasoning gap| F[Reconsider effort]
    C --> G[Observe effect]
    D --> G
    E --> G
    F --> G
    G --> H{Further change justified?}
    H -->|Yes| A
    H -->|No| I[Continue simplest sufficient approach]
```

**Example.** Two workers discover that the checkout and inventory changes depend on the same transaction rules. The lead reconciles their active assignments, appoints one owner for the coupled implementation and retains an appropriate check of the result.

**Useful when** uncertainty, dependencies or coordination costs change. Reconcile existing commitments before reassigning work. Account for in-flight work, integration and review in the available budget. Required assurance remains part of the task.

## See how patterns combine

Suppose the shop occasionally reserves the wrong quantity of stock during checkout.

1. The lead starts with direct investigation and tries to reproduce the problem.
2. The evidence remains ambiguous, so two workers explore competing explanations independently.
3. Their findings disagree. A focused challenge identifies a test that distinguishes their predictions.
4. The test reveals a shared transaction dependency. The lead reorganizes the affected work under one owner.
5. The owner implements a fix, and the lead verifies it against the requirements.
6. A failed boundary check leads to targeted refinement. The relevant checks run again before the lead reports the outcome.

```mermaid
flowchart TD
    A[Investigate directly] --> B{Cause established?}
    B -->|Yes| F[Implement fix]
    B -->|No| C[Explore independently]
    C --> D[Challenge explanations and test]
    D --> E{Diagnosis supported?}
    E -->|No| M[Seek another check or report limit]
    E -->|Yes| N{Shared dependency found?}
    N -->|Yes| G[Coordinate one owner]
    G --> F
    N -->|No| F
    F --> H[Verify candidate]
    H --> I{Check result}
    I -->|Specific defect| J[Refine fix]
    J --> H
    I -->|Evidence challenges diagnosis| C
    I -->|Requirements satisfied| K[Finish and report]
    I -->|Required assurance unavailable| L[Report affected blocked decision]
```

This is one hypothetical route. If a test cannot resolve an important question, retain that uncertainty and find another useful check or report the affected limit.

The same principles apply beyond debugging. In a design task, for instance, independent exploration can supply candidates to MoA synthesis, which can then feed a judge's evaluation and a verified implementation.

See the [composition guide](skills/aac-collaborate/references/composition.md) and [worked investigation](examples/composed-investigation.md) for more detail.

## Try AAC on your own task

1. Give your coding agent access to a reviewed revision of the [AAC skill](skills/aac-collaborate/SKILL.md) through your client's supported mechanism, or ask it to read the file directly.
2. Describe the outcome you want, applicable requirements and any resource or permission constraints.
3. Let the agent select useful patterns as evidence arrives. Check that it actually applied the instructions if you rely on repeated use.

You can start with this prompt.

```text
Read and apply the AAC collaboration skill at
https://github.com/grove/adaptive-agent-collaboration.

Choose collaboration patterns based on the task and evidence.
Use independent perspectives when useful and authorized, resolve
disagreements through evidence, and simplify as appropriate.

Task: Diagnose and fix the intermittent checkout failure.
Requirements: Preserve existing behavior, reproduce the failure
where feasible, and run the applicable regression checks.
Report the outcome, supporting evidence and any material
collaboration choices.
```

Change the task and requirements to suit your own work. A straightforward task may need only one agent.

## What good collaboration looks like

| Sign | What to look for |
| --- | --- |
| Purposeful delegation | Every additional worker has a useful question or independent assignment. |
| Evidence-based decisions | Findings lead to checks, and consequential disagreements remain visible until addressed. |
| Safe coordination | Workers have clear ownership and operate within actual permissions and resource limits. |
| Adaptation | The lead revises or reduces collaboration when new information justifies it. |
| Accountable completion | The lead integrates the result, preserves required checks and reports remaining limitations. |

AAC cannot create delegation permissions, isolated workspaces or model controls by itself. If a client cannot delegate, direct work and feasible checks remain available. If independent assurance is required and unavailable, report the affected blocked decision and continue unaffected authorized work.

The project provides guidance and experiments for exploring these practices. Better results, shorter completion times and lower costs remain hypotheses to test.

**The guiding idea is to use as much collaboration as the task needs, and reconsider that choice as the work progresses.**

[Try an example](examples/native-subagents.md) · [Read the technical patterns](skills/aac-collaborate/references/patterns.md) · [Explore the research vision](VISION.md)
