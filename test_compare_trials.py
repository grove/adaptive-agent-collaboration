import csv
import io
import unittest

from experiments.compare_trials import FIELDS, summarize


def trials(*rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=FIELDS)
    writer.writeheader()
    for i, changes in enumerate(rows):
        row = dict(task="shop", setup="v1", condition="solo", run=str(i),
                   outcome="accepted")
        writer.writerow({**row, **changes})
    stream.seek(0)
    return stream


class TrialSummaryTests(unittest.TestCase):
    def test_coverage_and_outcomes(self):
        data = trials(dict(seconds=0), dict(seconds=8, outcome="failed"),
                      dict(outcome="incomplete", notes="timeout, no measurement"))
        row, = summarize(data)
        self.assertEqual(row[3:8], [3, 1, 1, 1, 0.333333])
        self.assertEqual(row[8:12], [4, 2, "", 0])

    def test_separate_groups(self):
        data = trials({}, dict(task="other"), dict(setup="v2"), dict(condition="aac"))
        self.assertEqual(len(summarize(data)), 4)

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            summarize(trials({}, dict(run="0")))

    def test_bad_rows(self):
        for changes in [dict(seconds="nan"), dict(tokens="1.5"), dict(cost=-1),
                        dict(outcome="unknown"), dict(run=" "), dict(seconds="inf")]:
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, "line 2"):
                summarize(trials(changes))

    def test_invalid_files(self):
        malformed = trials({}).getvalue().replace("accepted", "accepted,extra")
        for data in [trials(), io.StringIO("task,run\n"), io.StringIO(malformed)]:
            with self.assertRaises(ValueError):
                summarize(data)
