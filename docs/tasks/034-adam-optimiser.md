# 034 — Adam optimiser

> **Milestone:** M5 · **Repo:** A · **Depends on:** 033 · **Size:** M (2 h)

## Goal
Implement Adam and compare it with SGD.

## Build
- Per-parameter running averages: of the gradient (m) and of the squared gradient (v).
- Bias correction.
- Update: lr × m̂ / (√v̂ + eps).
- Optional: weight decay (AdamW).

## Done when (tests)
- [ ] **First-step test:** after one step, each parameter moves by ≈ lr × sign(grad). Explain why in a comment.
- [ ] On the same config and seed, Adam reaches a lower loss than SGD in the same number of steps. Record both curves.

## Check your understanding
1. What problem with SGD does Adam solve?
2. Why is bias correction needed in the first few steps?
