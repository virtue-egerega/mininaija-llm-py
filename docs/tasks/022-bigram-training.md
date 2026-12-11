# 022 — Train the bigram model

> **Milestone:** M3 · **Repo:** A · **Depends on:** 018, 020, 021 · **Size:** M (2 h)

## Goal
Train the bigram on the sample corpus, tracking training **and** validation loss.

## Build
- A training loop: batch → mean loss → reset grads → backward → SGD update.
- Every N steps, estimate the loss on training and validation data, averaged over several batches.
- Write the losses to a CSV file (step, train_loss, val_loss).

## Done when
- [ ] Both losses fall clearly below ln V.
- [ ] The final validation loss is recorded in `docs/experiments.md`. **This is the baseline the Transformer must beat (task 035).**
- [ ] The CSV can be opened and the curves look sensible.

## Check your understanding
1. If training loss keeps falling but validation loss rises, what's happening?
2. Why average the loss over several batches when evaluating?
