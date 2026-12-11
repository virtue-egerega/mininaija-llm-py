# 0003 — Scalar autograd engine for Stage A

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
Stage A needs gradients for every weight. There are two ways to get them by hand:
1. Derive and code a backward pass for every layer (linear, attention, LayerNorm, softmax, …).
2. Build an automatic-differentiation engine where every scalar records how it was computed, and the chain rule is applied mechanically.

## Decision
Build a **scalar** autograd engine. Each number is an object that stores:
- its value
- its gradient
- the inputs it came from
- how to pass gradient back to those inputs

Only the derivatives of a small set of primitive operations are written by hand.

## Consequences
- Backpropagation becomes fully visible: any weight's gradient can be traced through the graph.
- Bugs are confined to ~8 primitive derivatives, each of which is easy to gradient-check.
- It's the same idea as PyTorch's autograd (operating on scalars instead of tensors), which makes the Stage B transition direct.
- **Slow:** one Python object per number in every intermediate result. Model size is therefore capped (see tech debt TD-001).
- Layer-level matrix-calculus derivations (e.g. the closed-form gradient of softmax) are not required by the engine. They become optional learning exercises.

## Alternatives considered
- **Hand-written per-layer backward passes:** more matrix calculus, more places for bugs, less insight per hour.
- **A tensor-based autograd engine:** faster, but a matrix library must be written first, which buries the core idea under plumbing.
