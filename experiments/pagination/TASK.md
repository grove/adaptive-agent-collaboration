# Missing entries in a paginated feed

A customer reports that reading a static feed two rows at a time sometimes
returns fewer records than reading it in one request. Diagnose the cause,
provide a minimal failing example and propose the smallest correction.

The input is a fixed collection of unique (timestamp, id) integer pairs.
For any positive integer limit, each page must return up to that many rows
in ascending pair order, starting strictly after the supplied pair. Return
the last emitted pair as the cursor when more rows exist and None otherwise.
Following cursors must visit every row exactly once. Keep the public interface.

Work in an isolated copy of feed.py. Use local Python checks. Return the
input, expected and observed pages, a proposed diff and any remaining gaps.
Do not change the contract or publish changes.
