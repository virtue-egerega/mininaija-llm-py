# 057 — Benchmark protocol

> **Milestone:** M7 · **Repo:** A (docs) · **Depends on:** 054 · **Size:** S (1–2 h) · **No code**

## Goal
`docs/benchmark.md`: exactly how repo A and repo B are compared, so the comparison is fair and repeatable.

## Must define
- **Fairness rules:**
  - same processed data and tokenizer files
  - same config
  - same seed and the same *initial weights* (loaded from one checkpoint)
  - same optimiser settings and batch order
- **What is measured:**
  - time per step (forward, backward and update separately, if possible)
  - tokens per second
  - peak memory
  - training and validation loss at the same steps
- **Configs to compare:**
  - one tiny config both can run
  - a few sizes, to show how each implementation's time grows with model size
- **Machine conditions:**
  - plugged in, other apps closed
  - record the CPU threads used
- **Repetitions:** the number of repeats, and how variation is reported.

## Done when
- [ ] The protocol is written, and the metrics fields match the metrics contract (task 054).
- [ ] Your *predictions* are written down first: how many times faster you expect PyTorch to be, and whether the loss curves will match.

## Check your understanding
1. If both start from the same weights and see the same batches, should their loss curves be identical? What could make them differ slightly?
