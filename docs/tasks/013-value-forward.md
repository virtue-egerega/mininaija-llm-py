# 013 — `Value`: a number that remembers where it came from

> **Milestone:** M2 · **Repo:** A · **Depends on:** 001 · **Size:** S (1 h)

## Goal
A `Value` class wrapping one number. Combining Values with `+` or `×` produces a new Value that records its inputs and the operation that made it.

## Build
- Fields: the number (`data`), its gradient (`grad`, starting at 0), its parent Values, and an operation label (for printing).
- Support `a + b` and `a * b`, where each side is a Value or a plain number.
- Mixing in plain numbers: make `2 * a` and `a + 1` both work.
- A readable printed form.

## Done when (tests in `tests/test_value.py`)
- [ ] `Value(2) * Value(-3) + Value(10)` has `data == 4`.
- [ ] The result's parents are the two Values that produced it.
- [ ] `2 * a`, `a * 2`, `a + 1` and `1 + a` all work.

## Check your understanding
1. Why does a Value need to remember its parents? What's that structure called?
