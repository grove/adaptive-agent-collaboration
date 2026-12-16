# Collaboration primitives

This is a shared vocabulary for talking about what a multi-agent workflow is
doing. Each primitive is just a conceptual move (a sub-agent call, a tool call,
or a decision by the primary agent), not an API or runtime. When workers can't
spawn sub-agents themselves, the primary agent coordinates nested steps.

| Primitive | What it does |
| --- | --- |
| **Execute** | Do a bounded piece of work directly and return the result with evidence. |
| **Delegate** | Hand a focused question or deliverable to a worker while keeping overall ownership. |
| **Fork** | Split a question or plan into multiple assignments with explicit context and dependencies. Run in parallel only when safe. |
| **Join** | Gather results from workers, clearly separating done, partial, failed, still-running, and unavailable work. |
| **Exchange** | Share selected findings or a question with another worker, tracking what's been exposed when independence matters. |
| **Synthesize** | Combine compatible findings into one coherent proposal while keeping real conflicts, sources, and gaps visible. |
| **Evaluate** | Compare candidates against explicit criteria and state what each judgment is based on (and what it didn't check). |
| **Verify** | Run or inspect a concrete check against contract-derived expectations and report what actually happened. |
| **Select** | Pick a supported candidate, stay with the baseline, make a clearly marked provisional choice, or keep uncertainty open. |
| **Branch** | Pick the next step or pattern based on an observed result. |
| **Repeat** | Re-run a bounded step when another pass could change the decision and fits the remaining budget. |
| **Reconfigure** | Propose or apply a change to assignments, dependencies, participants, or communication after syncing active work. |
| **Stop** | Wind down discretionary work (or halt affected tasks) with a clear status, remaining obligations, and when to resume. |

## Clean handoffs

Pass along only the facts the next step actually needs, either in your existing
task notes or directly in the conversation. Skip fields that don't apply:

- **Scope:** the goal, contract, constraints, relevant commit/files, owner, and
  what actions are allowed (nested tasks inherit parent limits).
- **Result:** the answer, hypothesis, diff, or findings, plus status (`done`,
  `unresolved`, `blocked`, or `running`).
- **Evidence:** what was actually checked, where, how, and what wasn't checked.
  Distinguish worker claims from checks you ran yourself, and link to files or
  logs instead of pasting walls of output.
- **Open questions & next step:** competing theories, dependencies, and the
  proposed test or decision.
- **State & budget:** active workers and remaining time/usage when it affects
  whether to continue.

Example of a compact handoff mid-investigation (illustrative, not a required
format):

```yaml
question: Why do retried imports create duplicate rows?
status: unresolved
hypotheses:
  - retry state is lost after restart
  - concurrent requests race before inserting
evidence:
  - source: current revision of imports.py
    observed: static reading makes both paths look plausible
    gap: neither bug has been reproduced yet
next_step: run one restart retry test and one concurrent retry test
```

## Watch these boundaries

- **Don't assume isolation or completion:** a join doesn't prove every worker
  exited, a fresh context isn't a sandbox, and a proposed reorganization hasn't
  taken effect until active edits are paused and ownership is confirmed.
- **Never loosen rules at a handoff:** primitives never add permissions or relax
  acceptance criteria. If the code or scope changes, re-check any earlier
  evidence that may now be stale. Stopping exploration never cancels required
  reviews or tests.
