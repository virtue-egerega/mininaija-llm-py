# 014 — The backward pass

> **Milestone:** M2 · **Repo:** A · **Depends on:** 012, 013 · **Size:** M (2 h)

## Goal
Calling `loss.backward()` fills in `.grad` for every Value that contributed to `loss`.

## Build
- Each operation stores a small rule for passing gradient from its output back to its inputs:
  - for `+`: pass it through unchanged
  - for `×`: multiply it by the *other* input
- `backward()`:
  1. sort the graph so every node comes after all its inputs (topological order)
  2. set the output's grad to 1
  3. apply each node's rule in reverse order
- Gradients **accumulate** (`+=`), never overwrite.

## Done when (tests)
- [ ] Exercise 1 from task 012: the engine's gradients match your paper answers exactly.
- [ ] With `b = a + a`, `a.grad == 2` after backward.
- [ ] With `c = a * a` and a = 3, `a.grad == 6`.
- [ ] Calling backward twice without resetting doubles the grads. Write a test that documents this; it's why we reset grads before each step.

## Check your understanding
1. What goes wrong if gradients overwrite instead of accumulate? Use `a + a` to explain.
2. Why must nodes be processed in topological order?
