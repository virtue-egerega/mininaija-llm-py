# 016 — Numerical gradient checker

> **Milestone:** M2 · **Repo:** A · **Depends on:** 015 · **Size:** S (1 h)

## Goal
A tool that estimates gradients *without* calculus, so you can verify the engine's gradients.

## Build
- For any function of some input numbers, estimate each partial derivative by nudging one input up and down by a tiny h and measuring the change:

      (f(x + h) − f(x − h)) / 2h     (the central difference)

- Compare it with the engine's gradient using **relative error**: the difference divided by the larger of the two magnitudes (guard against dividing by zero).

## Done when (tests)
- [ ] For `f(x) = x²` at x = 3, the estimate is within 1e-6 of 6.
- [ ] The checker reports the worst relative error across all inputs.

## Check your understanding
1. Why the *central* difference instead of `(f(x+h) − f(x)) / h`?
2. Why not make h as small as possible, like 1e-15? (Hint: floating-point rounding.)
3. If numerical gradients are this easy, why not train with them? Count the forward passes needed for a model with 10,000 weights.
