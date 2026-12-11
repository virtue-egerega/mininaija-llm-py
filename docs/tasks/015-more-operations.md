# 015 — The remaining primitive operations

> **Milestone:** M2 · **Repo:** A · **Depends on:** 014 · **Size:** M (2 h)

## Goal
Every operation the Transformer will need, each with its forward value and its backward rule.

## Build
- Primitives: `pow` (by a plain number), `exp`, `log`, `relu`.
- Derived from primitives, so no new backward rule is needed:
  - negation, as × −1
  - subtraction, as + negation
  - division, as × pow(−1)
- `sum` over a list of Values.

## Done when (tests)
- [ ] Exercise 2 from task 012 (the squared expression) matches your paper answer.
- [ ] `relu` gives gradient 0 for negative inputs and 1 for positive inputs.
- [ ] `log` of a non-positive number fails loudly.
- [ ] `a / b` and `a - b` give correct values *and* gradients without their own backward rules.

## Check your understanding
1. Why can division and subtraction reuse existing rules? What does that say about how small the "real" engine is?
2. Softmax, LayerNorm and attention will all be built from these primitives. What does that mean for how many backward rules you'll write?
