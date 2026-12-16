"""Run in an isolated environment. Candidate imports execute arbitrary Python."""

import importlib.util
from pathlib import Path
import sys


def check(module):
    store = module.Store()
    service = module.Service(store)

    def expect(actual, expected):
        if actual != expected:
            raise AssertionError(f"{expected=}, {actual=}")

    def unexpected():
        raise AssertionError("callback on an existing key")

    def conflict(action):
        try:
            action()
        except module.Conflict:
            return
        raise AssertionError("conflicting payload accepted")

    def idle():
        pass

    calls = []
    expect(service.submit("a", "red", lambda: calls.append("a")), 1)
    expect(calls, ["a"])
    expect(service.submit("a", "red", unexpected), 1)
    other = module.Service(store)
    expect(other.submit("a", "red", unexpected), 1)
    conflict(lambda: other.submit("a", "blue", unexpected))
    expect(store.entries, [("a", "red", 1)])

    def retry():
        calls.append("b")
        expect(other.submit("b", "red", idle), 2)

    expect(service.submit("b", "red", retry), 2)
    expect(calls, ["a", "b"])
    expect(store.entries, [("a", "red", 1), ("b", "red", 2)])

    def competing():
        expect(service.submit("c", "blue", idle), 3)

    conflict(lambda: service.submit("c", "red", competing))
    expect(other.submit("c", "blue", unexpected), 3)

    def interrupt():
        expect(other.submit("e", "green", idle), 4)
        raise InterruptedError

    try:
        service.submit("d", "red", interrupt)
    except InterruptedError:
        pass
    else:
        raise AssertionError("callback exception lost")
    expect(service.submit("d", "blue", idle), 5)
    expect(store.entries, [
        ("a", "red", 1), ("b", "red", 2), ("c", "blue", 3),
        ("e", "green", 4), ("d", "blue", 5),
    ])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 check.py PATH_TO_IMPORTS_PY")
    spec = importlib.util.spec_from_file_location("candidate", Path(sys.argv[1]))
    candidate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(candidate)
    check(candidate)
    print("Passed restart, retry, conflict, interleaving and interruption checks")
