# When does another agent help?

[Try AAC](examples/first-run.md) · [Read the core skill](skills/aac-collaborate/SKILL.md)

Give the agent a goal, constraints and a way to check the result. Leave the
team size open unless you have a reason to fix it.

> Use aac-collaborate. Make the cart and receipt show the same price. Round
> half a cent up. Preserve the stored amount and verify both displays.

## Follow the evidence

Suppose the cart shows 125 cents and the receipt shows 126 cents for 125.5 cents.
First trace the value each display receives. That observation changes who
should work on the fix.

| What you find | What to do next |
| --- | --- |
| Both displays use separate, simple formatting calls | Check the rounding rule and fix them directly. Two files alone don't justify two workers. |
| The receipt uses an unfamiliar billing library | If a quick check leaves doubt, ask a worker to verify its rounding behavior while you trace the cart. |
| Both paths use a shared formatter | Give one owner the shared code. Compare the inputs before changing it. |
| One worker suspects truncation upstream and another blames formatting | Capture the amount at the formatter boundary. If it already reads 125 cents, changing the formatter alone cannot recover the lost half cent. |

If two workers are already editing the same function, pause the overlap,
confirm who stopped and reconcile their changes. Keep a second worker only
if a separate job, such as reproducing the failure through the receipt API,
still helps.

## Let workers change the plan

Suppose two workers start tracing separate display paths. The cart worker
finds the shared formatter and suggests testing both inputs before either
worker edits it. The lead agrees and pauses the planned edits.

```mermaid
flowchart TD
    A["Compare inputs at the shared formatter"] --> B{"Where do values diverge?"}
    B -->|Before formatting| C["Trace the first loss of precision"]
    B -->|Same input| D["Compare rounding options at each call"]
    B -->|Still unclear| E["Reproduce with a smaller example"]
    E --> A
    C --> F["Assign one owner to the fix"]
    D --> F
    F --> G["Verify both displays and storage"]
```

Limit the investigation to the available budget. If the trace shows the cart
already receives 125 cents, one owner can fix the earlier conversion while
the other checks a boundary case. If that case is covered, release the second
worker. At the next handoff, check whether the split avoided duplicate edits
and whether both displays pass.

This combines [tracking hypotheses](skills/aac-collaborate/references/patterns.md#16-adaptive-hypothesis-portfolio)
with [changing ownership](skills/aac-collaborate/references/composition.md#reorganizing-mid-task).
If the same problem recurs, [test the lesson](skills/aac-collaborate/references/team-learning.md#capture-a-useful-lesson)
on another task before making early input checks a project convention.

## Know when you're done

Check that both displays show 126 cents, that a value just below the boundary
rounds down, and that storage retains the original amount. Run the project's
required checks and obtain any required review. If a check is blocked, say
which part remains unverified.

This example illustrates a decision. For a longer [walkthrough](examples/composed-investigation.md)
or [other scenarios](examples/native-subagents.md), see the examples.
To measure the effect on real tasks, [compare matched runs](experiments/comparison.md).
