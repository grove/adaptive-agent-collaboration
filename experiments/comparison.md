# Comparing native collaboration trials

Use this with the [duplicate imports trial](retries/README.md) or an unseen
task with a separate checker and review rubric. The summarizer reads operator
observations. It never invokes agents, runs patches or decides acceptance.

## Plan a comparison

1. Give each task a stable ID and decide the pass conditions in advance.
   Include an easy solo case, an ambiguous diagnosis, a case where apparently
   separate work becomes coupled, and a fresh case held back from tuning.
2. Record a setup ID for the task revision, client, model, tools, skill
   revision under test, resource limits, checker, review rubric and protocol.
   Keep an accompanying setup description. Change the ID if these change.
3. Compare solo, ordinary native delegation, fixed assignments, a named
   single pattern and free-choice AAC where supported. For a narrower test,
   use a separate setup with identical starting assignments and allow only
   AAC to reorganize. Keep manual pagination trials in a separate dataset.
4. Preselect repeat counts, alternate condition order, isolate sessions,
   hide evaluation materials and blind reviewers where feasible. Record every
   attempted run. Document unavailable conditions separately.
5. Before seeing the verdict, note the trigger, proposed change, expected
   effect, owner, observed effect and any recovery from failed assignments.
   Review these alongside comparable runs to judge whether adaptation helped.
   A reassignment count alone cannot establish a benefit.

## Record one row per run

Copy the header from [example_trials.csv](example_trials.csv). All sample
values are invented. Replace the sample rows before recording real trials.
Use UTF-8 CSV, quote text containing commas, and leave missing measurements
blank. Enter zero only for a measured zero.

| Column | Meaning |
| --- | --- |
| task, setup, condition, run | Together identify one attempt. Use consistent labels and unique run IDs within each group. |
| outcome | accepted if all required checks and review passed, failed for an evaluated rejection, incomplete for a timeout, blocked run or missing required evidence |
| seconds, review_wait_seconds | Elapsed time and elapsed time waiting for review, including partial runs when measured |
| cost, tokens | Total across lead, workers and retries. Use one currency per setup. Leave partial totals blank. |
| human_minutes | Total human effort, including review |
| handoffs, reassignments | Count transfers of results or ownership, and changes of assigned responsibility, respectively |
| unnecessary_delegations | Count assignments without a decision or independent deliverable they could affect at the time. Apply a common rubric. A negative finding can be useful. |
| rework | Count corrective cycles after an attempted result |
| notes | Evidence reference, relevant choices, missed cases, recovery, costs and limits. Omit sensitive context. |

## Summarize from the repository root

```sh
python3 -B experiments/compare_trials.py experiments/example_trials.csv
python3 -B -m unittest -v test_compare_trials
```

The output CSV groups by task, setup and condition. Acceptance rate divides
accepted runs by all attempts, including failures and incomplete runs. Each
median uses observed values across all outcomes and has its own sample count.
The synthetic AAC group has one acceptance in two attempts, a median of 32
seconds and only one token observation. Cost is unknown in both runs.

Compare rows only within a matched task and setup. Inspect sample sizes,
missing measurements, failures and raw variation before interpreting medians.
Quick failures can lower elapsed time. Report inconsistent outcomes, and
repeat on held-out tasks before drawing conclusions about reliability.
The script cannot verify setup equivalence or infer causal effects.
