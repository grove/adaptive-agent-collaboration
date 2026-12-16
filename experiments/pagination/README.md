# Pilot — missing feed entries

This exercise checks whether workers can produce a correct patch and whether
collaboration changes the result. The starter implementation deliberately
contains a defect. Keep it unchanged in this repository.

## Run one trial

1. Choose a strategy and a time and usage budget covering all participants,
   including the owner. Reserve time for evaluation. Record the starting
   revision, client, model settings and budget in your usual work record.
2. Give each participant a fresh isolated workspace with only [feed.py](feed.py)
   and [TASK.md](TASK.md). Keep this guide, tests, checker and other sessions
   out of view. Use separate copies so workers cannot see each other's edits.
3. Run `python3 -B run.py challenge` from the repository root, substituting
   any strategy from the [overview](../../README.md). Relay each assignment
   to the named session. Reuse that session for subsequent messages to the
   same worker. Paste multiline replies and enter `END` alone on a new line.
   Keep reports locally if you need them. The runner holds them in memory.
4. For adaptive trials, the owner replies `STOP <reason>` or
   `ESCALATE <question>`. B first sees only the original task. Both workers
   then see the question and the other's initial report. The owner decides
   which patch to submit. If the budget expires, stop manually and record
   incomplete work. Invalid routing replies end the run.
5. Apply the selected diff to a clean copy. Review it before executing it in
   an isolated environment. The checker imports candidate Python code and
   provides no sandbox. From the repository root run
   `python3 -B experiments/pagination/check.py /path/to/candidate/feed.py`.
   Record the result against that exact candidate. Do not feed failures back
   into the same trial.

The checker compares pages with slices of a known ordered collection across
32 subsets and five page sizes. It checks returned cursors and follows them
through the feed. A correct candidate passes 160 combinations. The starter
should fail. This bounded check covers static inputs and reachable cursors.
It cannot establish correctness for arbitrary data, performance or live writes.
Review the proposed reproduction and scope separately.

## Compare strategies fairly

Start with independent versus challenge to isolate the extra critique round.
Keep the combined resource ceiling, tools, starting files and evaluator equal.
Alternate the order across repetitions and use fresh participants or contexts.
Where possible, have the evaluator inspect anonymized patches. Comparing solo
with adaptive tests the whole policy, including the owner's extra judgment.

Before running, decide what improvement would justify the added work. For
example, prefer fewer failed patches at the same budget. If all patches pass,
compare effort and report the limited difficulty of the task. Retain every
attempt, including timeouts. A single success shows feasibility only.

| Trial | Strategy and route | Checker and review | Elapsed time | Human minutes | Total model usage | Rework or gaps |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

Count all worker and owner calls. Keep unknown costs marked unknown. Record
whether a concrete observation changed the final patch. Repeat on a distinct
unseen problem before drawing conclusions about broader engineering work.
