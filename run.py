"""Coordinate a manual trial using separate agent sessions or human workers."""

import argparse
import json
from pathlib import Path

TASK = Path(__file__).parent / "experiments/pagination/TASK.md"
STRATEGIES = ("solo", "independent", "challenge", "adaptive")


def run(strategy, ask):
    """ask receives (worker, assignment) and returns a nonempty report."""
    if strategy not in STRATEGIES:
        raise ValueError(strategy)
    history = []

    def request(worker, instruction):
        report = ask(worker, instruction).strip()
        if not report:
            raise ValueError("empty report")
        history.append(dict(worker=worker, assignment=instruction, report=report))
        return report

    first = request("A", TASK.read_text(encoding="utf-8"))
    if strategy == "solo":
        return history
    if strategy == "adaptive":
        decision = request(
            "owner",
            "Read A's report below. If a material question remains that a second "
            "investigator could resolve, reply ESCALATE followed by the question. "
            "Otherwise reply STOP followed by the reason.\n" + first,
        )
        action, *reason = decision.split(maxsplit=1)
        if action not in ("STOP", "ESCALATE") or not reason:
            raise ValueError("expected STOP or ESCALATE with a reason")
        if action == "STOP":
            return history

    # Withhold the escalation rationale until B has formed a proposal.
    second = request("B", TASK.read_text(encoding="utf-8"))
    reports = {"A": first, "B": second}
    if strategy == "adaptive":
        reports["open question"] = reason[0]
    if strategy in ("challenge", "adaptive"):
        for worker, peer in (("A", "B"), ("B", "A")):
            reports[worker + " review"] = request(
                worker,
                "Check the other proposal against the contract. Report a concrete "
                "counterexample or a test that distinguishes the proposals. "
                "If neither is warranted, explain why.\n" + reports[peer]
                + ("\nOpen question: " + reason[0] if strategy == "adaptive" else ""),
            )
    request(
        "owner",
        "Use the task contract and these reports to select or revise a patch. "
        "Run a distinguishing check if needed. Return one final proposed diff, "
        "observations and remaining gaps.\n" + json.dumps(reports),
    )
    return history


def manual(worker, assignment):
    print(f"\n--- {worker} ---\n{assignment}\n")
    print("Paste the report below. End with a line containing only END.")
    lines = []
    while (line := input()) != "END":
        lines.append(line)
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("strategy", choices=STRATEGIES)
    args = parser.parse_args()
    run(args.strategy, manual)
    print("Evaluate A's patch for solo or STOP, otherwise the owner's final patch.")
