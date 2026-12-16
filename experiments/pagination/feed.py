"""Small read-only feed. Rows are unique (timestamp, id) pairs."""


def page(rows, limit, after=None):
    """Return the next rows and a cursor, or None at the end."""
    remaining = sorted(rows)
    if after is not None:
        remaining = [row for row in remaining if row[0] > after[0]]
    batch = remaining[:limit]
    cursor = batch[-1] if len(remaining) > limit else None
    return batch, cursor
