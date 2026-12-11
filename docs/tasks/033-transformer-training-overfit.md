# 033 — Transformer training loop and the overfit test

> **Milestone:** M5 · **Repo:** A · **Depends on:** 021, 032 · **Size:** M (2 h)

## Goal
Train the Transformer with SGD, and prove it *can* learn by memorising one batch.

## Build
- Reuse the training loop from task 022, swapping in the Transformer.
- The overfit test: train repeatedly on one fixed small batch.

## Done when
- [ ] On the single batch, the loss falls below 0.1.
- [ ] Training on real batches makes the validation loss fall below the step-0 value.

## Check your understanding
1. If a model can't overfit one batch, what does that tell you? List the likely causes.
2. Why is overfitting a *good* sign here, but a bad sign normally?
