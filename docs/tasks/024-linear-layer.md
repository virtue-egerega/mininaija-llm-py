# 024 — Linear layer

> **Milestone:** M4 · **Repo:** A · **Depends on:** 017 · **Size:** S (1–2 h)

## Goal
The basic neural-network building block: `output = W·x + b`, built from Values.

## Build
- Weights: an (out × in) grid of Values, initialised from a seeded normal distribution (std 0.02). Bias optional, starting at 0.
- Forward: a list of `in` Values → a list of `out` Values.
- `parameters()` returns every Value the layer owns. Optimisers will use it.
- Agree the parameter naming now, with OD-08 in mind.

## Done when (tests)
- [ ] With weights set by hand, the output matches a hand calculation.
- [ ] The parameter count is out × in (+ out with bias).
- [ ] The gradient check passes, using the helper from task 017.

## Check your understanding
1. How many multiplications does one forward pass need? Why does that make pure Python slow?
2. Why initialise weights randomly instead of all zeros? (Think about two neurons with identical weights.)
