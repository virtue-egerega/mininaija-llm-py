# 0007 — Identical architecture in both stages

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
Stage B (PyTorch) must be trustworthy, and it must teach what PyTorch does. If Stage B differs from Stage A, we can't tell whether a difference in results is a bug or a design difference.

## Decision
Stage B starts as an exact replica of the Stage A architecture: same layers, same order, same activation, same initialisation scheme, same parameter layout. A **bridge test** loads identical weights into both and requires identical outputs and gradients, within floating-point tolerance.

## Consequences
- Parameter naming and layout must be agreed early, so weights can be copied between stages (task 042).
- Stage B improvements (GELU, weight tying, other schedules) happen **after** the bridge test passes, as recorded experiments.
- Stage A must use 64-bit floats (Python's default); Stage B must use float64 for the bridge test, then float32 for training.
