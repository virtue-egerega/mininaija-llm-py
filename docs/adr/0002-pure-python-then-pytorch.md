# 0002 — Build in pure Python first, then PyTorch

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
The primary goal of v0.1 is understanding (PRD §2). PyTorch does the most conceptually important work, backpropagation through autograd, automatically. Starting there risks leaving it a black box. But pure Python is too slow to train a model on a meaningful amount of text.

## Decision
- **Stage A:** pure Python, standard library only. Everything is written by hand, including automatic differentiation.
- **Stage B:** rebuild the same architecture in PyTorch, verify it against Stage A (the bridge test), then train at scale.

## Consequences
- Stage A models are tiny (~5–10k weights) and the output will be poor. That's accepted; Stage A is judged on correctness and understanding.
- Total effort is higher than going straight to PyTorch.
- Every PyTorch feature used in Stage B maps onto something already built by hand (learning outcome L10).
- NumPy is not used in Stage A. It would hide the arithmetic we want to see.

## Alternatives considered
- **PyTorch only:** fastest, but backprop stays magic.
- **NumPy with hand-written backward passes:** deep and faster than pure Python, but more matrix calculus up front and less visibility than a scalar engine.
- **Pure Python only:** can't reach a model size where Nigerian text results mean anything.
