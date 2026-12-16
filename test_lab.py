import unittest

from experiments.pagination.check import check
from experiments.pagination.feed import page
from run import run


class LabTests(unittest.TestCase):
    def trial(self, strategy, decision="ESCALATE verify cursor"):
        def answer(worker, prompt):
            if worker == "owner":
                return decision
            return worker + (" initial" if prompt.startswith("#") else " critique")

        return run(strategy, answer)

    def test_routes(self):
        for strategy, workers in [
            ("solo", "A"), ("independent", "ABowner"),
            ("challenge", "ABABowner"),
            ("adaptive", "AownerBABowner"),
        ]:
            with self.subTest(strategy=strategy):
                self.assertEqual("".join(r["worker"] for r in self.trial(strategy)), workers)

    def test_stop(self):
        self.assertEqual(len(self.trial("adaptive", "STOP sufficient evidence")), 2)

    def test_invalid_decision(self):
        for reply in ("", "YES", "STOP", "ESCALATE"):
            with self.assertRaises(ValueError):
                self.trial("adaptive", reply)

    def test_initial_proposals_are_separate(self):
        a, b, review_a, review_b, final = self.trial("challenge")
        self.assertEqual(a["assignment"], b["assignment"])
        self.assertIn("B initial", review_a["assignment"])
        self.assertIn("A initial", review_b["assignment"])
        self.assertNotIn("A critique", review_b["assignment"])
        self.assertIn("A critique", final["assignment"])

    def test_fixture_exposes_missing_row(self):
        with self.assertRaisesRegex(AssertionError, "actual="):
            check(page)

    def test_reference_passes(self):
        def correct(rows, limit, after):
            eligible = sorted(row for row in rows if after is None or row > after)
            return eligible[:limit], eligible[limit - 1] if len(eligible) > limit else None

        self.assertEqual(check(correct), 160)
