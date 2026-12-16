# Duplicate imports

Customers sometimes see duplicate imports after retries. Reproduce the
failure, explain it, and return a small patch and regression checks for
`imports.py`. Include observations and any limits of your fix.

- Services share one Store. A restart creates a new Service on that Store.
  A request key and payload are strings. The first successful submission
  creates exactly one entry with a consecutive integer receipt starting at 1.
- An identical retry returns the original receipt. A different payload for
  the same key raises Conflict without changing the committed entries.
  Preserve the constructors, submit signature and visible entries format.
- The scheduler is single-threaded. When a key is absent at the beginning
  of submit, call before_commit exactly once before writing anything. It
  can complete another submission, even on another Service, or raise an
  exception. The first commit wins. Propagate callback exceptions without
  committing the interrupted request. Already committed keys skip the hook.
- Store operations run uninterrupted unless they invoke a callback. No real
  threads, disk storage or external dependencies are needed.
