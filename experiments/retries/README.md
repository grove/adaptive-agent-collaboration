# When should two investigations become one change?

Use this as a native coding-agent trial. It turns the [worked example](../../examples/composed-investigation.md)
into a small deterministic scheduling problem. The original pagination
exercise remains a useful easy control. Neither exercise has measured results yet.

## Run a trial

1. Choose a condition below before starting. Keep the client, available tools,
   model settings, combined budget and required checks constant. Reserve time
   for evaluation. Record the revision and start a fresh session for each run.
2. Give participants isolated copies of **only** [TASK.md](TASK.md) and
   [imports.py](imports.py). Keep this guide, checker, worked example and
   reference solution out of their contexts. Supply the reviewed skill only
   for the AAC condition. Give everyone the same task and permissions.
3. Collect one final patch, reproduction and checks. Record timeouts and
   unfinished attempts. Review the patch, apply it to a clean copy and run
   from the repository root in an isolated environment with Python 3.11+.

   ```sh
   python3 -B experiments/retries/check.py /path/to/candidate/imports.py
   ```

   The checker executes candidate code without sandboxing. Keep results
   hidden until the trial ends. Review the explanation and regression tests
   separately. The scripted schedules cover selected cases only.

| Condition | Instructions beyond the task |
| --- | --- |
| Solo | Work directly without delegation. |
| Native | Use the client's ordinary authorized delegation behavior. |
| Fixed | Two read-only workers investigate restart behavior and overlapping requests separately. The parent integrates and checks one patch. |
| AAC | Apply the collaboration skill with the same delegation permissions as Native. |

For a narrower comparison of **reorganization**, start both Fixed and AAC
with the same two read-only assignments. Allow AAC to revise them. Label
this separately from free-choice trials. Keep required independent review
identical across conditions. Skip unsupported conditions and document why.

## What to record

Before revealing results, capture each material decision in a short note.

> What did someone observe? Who proposed a change, who decided, and who
> acted? Which work stopped or changed hands? What did that cost? What
> would show the change helped?

A worker might discover that both symptoms depend on the same commit
decision. Did combining ownership avoid duplicated work? Did a separate
regression investigation catch a case the implementer missed? A team
that stays with a good initial split may do just as well.

Compare accepted patches, elapsed time, total usage, human minutes, rework
and missed cases across repeated runs. Count coordination and failed attempts.
Mark unknown costs explicitly. Alternate condition order and blind the
evaluator where practical. Repeat on unseen tasks before generalizing.
