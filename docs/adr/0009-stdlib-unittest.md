# 0009 — Standard-library `unittest` for tests

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
Every task has acceptance tests. Stage A is restricted to the standard library (ADR 0002).

## Decision
Write tests with Python's built-in `unittest`, in `tests/`, run with:

    python -m unittest

## Consequences
- Zero dependencies for Stage A, tests included.
- `pytest` can run `unittest` tests unchanged, so adopting it later costs nothing.
- Test file names start with `test_`, e.g. `tests/test_tokenizer.py`.

## Alternatives considered
- **pytest:** nicer output and fixtures, but it's a third-party dependency for a stage defined as standard library only.
