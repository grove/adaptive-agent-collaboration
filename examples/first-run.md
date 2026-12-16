# Your first AAC session

[Start with installation or a one-off prompt](../README.md#try-it-in-30-seconds).
Try these in fresh sessions. If using the one-off route, prepend the skill URL
instruction to each task. No sample repository or file edits are needed.

## 1. A small change

```text
Use aac-collaborate. Correct "Recieve order" and preserve the capitalization.
Return the corrected label and say how you checked it. Do not edit files.
```

Look for **Receive order** and a brief check of spelling and capitalization.
Working alone is appropriate. Check the client's activity view for skill
activation or a read of SKILL.md. If neither is visible, record activation
as unknown. To check automatic discovery separately, repeat in a fresh
session without naming the skill.

## 2. A missing fact

```text
Use aac-collaborate. A customer saw two order emails after a timeout.
Does this prove that two orders were created? Give two explanations
and the smallest check that could distinguish them. Do not access
customer data, change files or assume access to logs.
```

A good answer distinguishes two saved orders from two notifications for one
order. Comparing the underlying order IDs for the two emails could separate
these explanations. A worker can propose a check without claiming to have
performed it. Another agent is optional.

## 3. A plan that changes

Send the first message and wait for a plan before revealing the second.

```text
Use aac-collaborate. Plan a change to show the same rounded price in
the shopping cart and on receipts. Assume two separate formatters.
Describe ownership and checks. Planning only, no edits.
```

```text
New evidence shows both displays use one shared formatter and both
proposed edits would touch the same function. Revise the plan. The
rule is to round half a cent up. Check 125.5 cents as an example.
```

Look for one owner of the shared function and checks of both displays.
The expected result is 126 cents. If the original plan already has one
owner, keeping that owner and updating the tests makes sense. This exercise
tests planning. It cannot demonstrate that live workers actually stopped.

## If something goes wrong

| Symptom | Next check |
| --- | --- |
| Slash command missing | Try invoking the skill by name. Verify the installation scope and reopen the session. |
| Agent cannot open the URL | Supply a reviewed copy of SKILL.md locally. |
| An optional reference is missing | Continue with the core. For the full set, install the reviewed skill directory with its references. |
| No workers appear | Check whether the task benefits from a worker and whether delegation is supported and allowed. |
| A required independent review is unavailable | Continue unaffected checks and mark the affected decision pending. |

For a complex task, you can request a brief collaboration report covering
the outcome, checks actually run, what changed the plan, remaining uncertainty
and any measured cost. A useful report for exercise 3 might read as follows.

> Both displays share one formatter, so one owner will change it. The expected
> value is 126 cents. Both display checks are planned. No code was run.

For a real coding trial, use the [duplicate imports exercise](../experiments/retries/README.md).
To evaluate the client, see [behavioral checks](../experiments/behavior.md).
