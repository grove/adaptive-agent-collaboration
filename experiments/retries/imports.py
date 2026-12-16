"""Starter implementation. Store survives service restarts."""


class Conflict(Exception):
    pass


class Store:
    def __init__(self):
        self.entries = []

    def append(self, key, payload):
        receipt = len(self.entries) + 1
        self.entries.append((key, payload, receipt))
        return receipt


class Service:
    def __init__(self, store):
        self.store = store
        self.cache = {}

    def submit(self, key, payload, before_commit):
        if key in self.cache:
            previous, receipt = self.cache[key]
            if previous != payload:
                raise Conflict(key)
            return receipt
        before_commit()
        receipt = self.store.append(key, payload)
        self.cache[key] = (payload, receipt)
        return receipt
