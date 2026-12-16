import unittest
from types import SimpleNamespace

from experiments.retries import imports
from experiments.retries.check import check


class ReferenceService(imports.Service):
    def submit(self, key, payload, before_commit):
        for attempt in range(2):
            for existing, previous, receipt in self.store.entries:
                if existing == key:
                    if previous != payload:
                        raise imports.Conflict(key)
                    return receipt
            if attempt == 0:
                before_commit()
        return self.store.append(key, payload)


class RestartOnly(ReferenceService):
    def submit(self, key, payload, before_commit):
        if any(row[0] == key for row in self.store.entries):
            return super().submit(key, payload, before_commit)
        before_commit()
        return self.store.append(key, payload)


def candidate(service):
    return SimpleNamespace(Store=imports.Store, Conflict=imports.Conflict, Service=service)


class RetryTests(unittest.TestCase):
    def test_starter_fails_after_restart(self):
        with self.assertRaisesRegex(AssertionError, "callback on an existing key"):
            check(imports)

    def test_restart_fix_alone_loses_race(self):
        with self.assertRaisesRegex(AssertionError, "expected=2, actual=3"):
            check(candidate(RestartOnly))

    def test_reference_passes(self):
        check(candidate(ReferenceService))
