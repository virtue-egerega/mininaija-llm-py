# 029 — LayerNorm

> **Milestone:** M5 · **Repo:** A · **Depends on:** 017 · **Size:** S (1–2 h)

## Goal
Normalise each vector to mean 0 and variance 1, then let the model rescale it with a learned gain and bias.

## Build
- Per vector:
  1. compute the mean and variance
  2. compute `(x − mean) / sqrt(variance + eps)`
  3. multiply by gain (starts at 1) and add bias (starts at 0)
- eps = 1e-5. Match it in Stage B (ADR 0007).

## Done when (tests)
- [ ] With gain 1 and bias 0, the output mean ≈ 0 and variance ≈ 1.
- [ ] A constant input vector doesn't crash (this is what eps is for).
- [ ] The gradient check passes.

## Check your understanding
1. Why do activations need normalising in a deep network?
2. LayerNorm's gradient is complicated, but you never derived it. Why didn't you need to?
