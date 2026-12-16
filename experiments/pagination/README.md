# Pilot: missing feed entries (manual runner)

This small exercise lets you compare collaboration strategies on a cursor
pagination bug, even if your coding client doesn't support native sub-agents.
A small Python runner (`run.py`) tells you what to paste into each worker
session and in what order.

## What's in this folder

- [TASK.md](TASK.md): the bug report given to workers
- [feed.py](feed.py): the buggy starter code (leave unchanged in this repo)
- [check.py](check.py): automated checker that tests 160 combinations of
  datasets and page sizes (32 subsets × 5 page sizes)

## How to run a trial

1. **Pick a strategy and budget.** Choose one of `solo`, `independent`,
   `challenge`, or `adaptive` (see the [strategy table](../../README.md#2-manual-pilot-missing-feed-entries)).
   Set a combined time/usage budget across all participants, including the
   owner, and note your commit, client, and model settings.
2. **Give each worker a clean workspace.** Create separate directories
   containing **only** [feed.py](feed.py) and [TASK.md](TASK.md). Keep this
   guide, `check.py`, tests, and other workers' sessions out of view so
   participants can't peek at each other's edits.
3. **Start the runner** from the repository root (Python 3.11+):

   ```sh
   python3 -B run.py challenge
   ```

   *(Replace `challenge` with `solo`, `independent`, or `adaptive`.)*

   Paste each prompt into the named session, reusing that session if the runner
   addresses the same worker again. Paste replies back into the terminal and
   finish each reply with `END` on its own line. Save reports locally if you
   want a log, since `run.py` only holds them in memory.
4. **How `adaptive` routing works:** After reading Worker A's report, the owner
   replies either `STOP <reason>` or `ESCALATE <question>`. Any other format
   ends the run. On `ESCALATE`, Worker B first sees only `TASK.md` (no
   spoilers), then both A and B see the question and each other's initial
   reports before the owner picks the final patch. If your budget runs out,
   stop manually and record the run as incomplete.
5. **Check the winning patch.** Review the diff before running it: `check.py`
   imports and executes candidate Python code without a sandbox. Apply the
   selected diff to a clean copy of `feed.py` and run:

   ```sh
   python3 -B experiments/pagination/check.py /path/to/candidate/feed.py
   ```

   Record the result as-is without feeding checker output back into the trial.
   A working fix passes all 160 combinations (the starter code fails). Because
   `check.py` only exercises static inputs and reachable cursors, review the
   explanation, reproduction, and diff scope separately.

## Making comparisons fair

- **Start with `independent` vs. `challenge`** to isolate whether a critique
  round actually catches bugs. Compare `solo` vs. `adaptive` to test the full
  decision policy, including the owner's judgment.
- **Keep conditions equal:** same total budget, tools, starter files, and
  checker. Alternate strategy order across runs, use fresh sessions, and blind
  the reviewer when you can.
- **Decide what counts as a win up front** (e.g., fewer failing patches at the
  same budget). If every strategy passes easily, compare total effort and note
  that the task may be too easy to separate them. Keep timeouts and failed runs
  in your results.

| Trial | Strategy & route | Checker & review | Elapsed time | Human mins | Total usage | Rework / gaps |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

Count every worker and owner call, mark unknown costs as unknown, and note
whether a concrete test or observation changed the final patch. Repeat on a
different, unseen bug before generalizing.
