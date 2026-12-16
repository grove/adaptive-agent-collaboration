# Experiment: duplicate imports (native sub-agents)

This experiment tests whether letting coding agents adapt their own team
structure helps on a small, deterministic concurrency bug. It turns the
[worked investigation](../../examples/composed-investigation.md) into a runnable
task with an automated checker.

*(Need a simpler control task or a client without native sub-agents? Try the
[pagination pilot](../pagination/README.md). Neither experiment has published
results yet.)*

## What's in this folder

- [TASK.md](TASK.md): the prompt you give to the agent
- [imports.py](imports.py): the buggy starter code (leave unchanged in this repo)
- [check.py](check.py): automated evaluator covering restarts, retries,
  conflicts, interleaved callbacks, and exceptions

## Conditions to compare

| Condition | Instructions given beyond `TASK.md` |
| --- | --- |
| **Solo** | Work directly without sub-agents. |
| **Native** | Use your coding agent's normal sub-agent behavior. |
| **Fixed** | Two read-only workers investigate restarts and overlapping requests separately. The parent integrates and verifies one patch. |
| **Minimal** | Start solo. Delegate only when it helps. Reconsider assignments as evidence changes. Verify the result. |
| **AAC** | Apply [skills/aac-collaborate/SKILL.md](../../skills/aac-collaborate/SKILL.md) with the same permissions as Native. |

**Optional narrower test (reorganization only):** Start both **Fixed** and
**AAC** with the exact same two read-only assignments, and allow **AAC** to
revise them mid-run. Label these runs separately from free-choice trials.

## How to run a trial

1. **Lock your setup.** Pick a condition, start a fresh session, and keep the
   client, model, tools, total budget, and required checks identical across
   conditions. Note the git commit before starting.
2. **Isolate the workspace.** Give the agent a clean directory containing
   **only** [TASK.md](TASK.md) and [imports.py](imports.py). Keep this guide,
   `check.py`, and the worked example out of its context. Give **Minimal** only
   the extra instructions in its row, with the same permissions as Native.
   For **AAC**, supply the reviewed skill directory including optional
   references outside the task workspace. Record which references were read
   when observable. Label any core-only runs separately. Disable automatic
   loading of AAC in all other conditions.
3. **Collect the result.** Save one final patch, reproduction, and tests. If a
   run times out or gets stuck, record it as incomplete instead of dropping it.
4. **Evaluate on a clean copy.** Review the diff first: `check.py` imports and
   executes candidate Python code without a sandbox. Apply the patch to a clean
   copy of `imports.py` and run from the repository root (Python 3.11+):

   ```sh
   python3 -B experiments/retries/check.py /path/to/candidate/imports.py
   ```

   Keep checker results hidden until the trial ends, and review the explanation
   and regression tests separately. (`check.py` tests a scripted set of
   scenarios, not every possible schedule.)

## What to record

Before checking pass/fail, jot down a brief note for any mid-run shift:

- What did someone notice?
- Who proposed a change, who approved it, and who did the work?
- What stopped or changed hands, and what did that coordination cost?

For example, a worker might notice that both the restart bug and the race
condition come from the same commit check. Did merging ownership avoid
duplicate work? Did keeping a separate regression-test worker catch something
the implementer missed? Sometimes a good initial split does just as well; note
that too.

Across repeated runs, compare:
- Pass rate on `check.py` and human review
- Wall-clock time, total token/model usage (mark unknown costs as unknown), and
  human minutes
- Rework, missed edge cases, and coordination overhead

Alternate condition order, blind the reviewer where practical, and skip any
condition your client doesn't support (noting why). Repeat on unseen tasks
before drawing broad conclusions.
