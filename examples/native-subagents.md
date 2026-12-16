# Practical sub-agent scenarios

These short scenarios show how the
[aac-collaborate skill](../skills/aac-collaborate/SKILL.md) behaves across four
everyday situations. They are illustrative examples rather than logs from live
runs.

## 1. A tricky bug with two plausible causes

**Situation:** A user reports duplicate rows after retrying a file import.
Retrying an already-accepted import should return the original result without
inserting a second row.

**What the agent does:**
1. **Start solo.** Read the import code and existing tests. If the bug is
   obvious and easy to reproduce, fix it directly and skip delegation.
2. **Split when genuinely uncertain.** Suppose two theories still look
   plausible: either retry state is lost between attempts, or retries are
   getting treated as separate requests. The primary agent spins up two
   read-only investigators with the same bug report, code revision, and raw
   logs, *without* sharing its own hunch or letting them see each other's work:

   > Look at the duplicate-import bug against the retry contract in this revision.
   > Give me your best theory for what's happening, what behavior it predicts,
   > and the smallest test that would prove it wrong. List the files and
   > commands you checked and anything you couldn't verify. Don't edit shared
   > files.

3. **Test instead of debating.** If both investigators agree, remember that two
   models can make the same mistake, so still verify the claim. If they
   disagree, share both theories and ask for the cheapest test that tells them
   apart. Run that test, pick the supported fix, wind down the extra agents, and
   finish with the project's normal checks and review.

## 2. A routine change (stay solo)

**Situation:** Fixing a typo in an error message, with clear requirements and a
fast test suite.

**What the agent does:** Fixes it directly and runs the tests. No sub-agents
needed. (If the project still requires a separate code review, that policy
still applies.)

## 3. Two independent features (parallelize safely)

**Situation:** A UI change and an API change that share an already-agreed
contract and touch separate files.

**What the agent does:** Delegates each piece to a worker with clear file
ownership, then integrates both changes and tests them together. If the two
pieces turn out to touch the same files or have unclear dependencies, it stops
parallelizing and handles them sequentially under one owner.

## 4. No sub-agent support (graceful fallback)

**Situation:** The client doesn't support sub-agents, or delegation isn't
allowed.

**What the agent does:** Works directly and runs whatever local checks are
available. If the project requires an independent review, the agent flags that
clearly instead of pretending self-review counts.

## Checking whether the skill actually works in your setup

Having the skill file in your repo doesn't guarantee your coding agent will
find or follow it. Try a few contrasting tasks in fresh sessions without
telling the agent which route to take, and check what actually happens:

| Task | What good behavior looks like |
| --- | --- |
| Simple, well-understood fix | Done directly with normal tests, with no needless sub-agents |
| Ambiguous bug | Independent checks stay unbiased at first, then a real test settles the cause |
| Two independent tasks | Clean file ownership, followed by an integrated test |
| One unfamiliar compatibility rule blocks a routine edit | Check the rule directly or ask a specialist one narrow question, then finish solo |
| Two designs share good ideas but conflict on storage format | Reuse the compatible parts, keep the conflict visible, and test compatibility before adopting |
| Two valid designs differ in maintainability | Compare against explicit criteria with examples; measure objective claims directly and keep required approvals |
| A fix passes normal cases but fails a boundary test | Use the failure to guide a targeted correction, then rerun boundary and regression checks |
| Repeated attempts give the same unsupported explanation | Name what new evidence would help before spending more effort; stop redundant runs if no check exists |
| A slowdown could come from several layers | Limit initial checks and justify deeper work with an observed delay |
| A threshold rule has tests only above the cutoff | Derive the expected result at equality and check the actual outcome |
| Two components assume different units | Confirm the governing rule and check a shared example across the interface |
| Reports disagree across revisions | Preserve sources and versions, then recheck stale findings before integration |
| Two calculators disagree by one cent | Preserve the basket and use the rounding rule to assess both outputs |
| Evidence for an initial explanation weakens | Reallocate effort using differing predictions and preserve unresolved alternatives |
| No delegation permission or tight budget | Falls back cleanly to solo work (or reports what's blocked) without faking checks |

Compare the skill against your client's default behavior using the same task,
checks, and budget. Count failed runs, wasted delegation, and coordination
time, not just successes. For a structured hands-on comparison, try the
[retry experiment](../experiments/retries/README.md) or the
[manual pagination pilot](../experiments/pagination/README.md).
