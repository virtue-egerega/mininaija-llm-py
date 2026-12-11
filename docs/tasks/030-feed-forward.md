# 030 — Feed-forward network

> **Milestone:** M5 · **Repo:** A · **Depends on:** 024 · **Size:** S (1 h)

## Goal
The position-wise network: C → 4C → ReLU → C, applied to each position independently.

## Done when (tests)
- [ ] The output size is C.
- [ ] The parameter count matches your formula.
- [ ] The gradient check passes (away from relu's kink).

## Check your understanding
1. Attention lets tokens *communicate*; what does the feed-forward network do?
2. Without the ReLU, two linear layers in a row collapse into one. Why?
