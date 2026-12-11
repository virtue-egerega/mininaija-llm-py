# 048 — The training loop at scale

> **Milestone:** M8 · **Repo:** B · **Depends on:** 043, 047 · **Size:** M (3 h)

## Goal
A training loop fit for longer runs (FR-B4, FR-B5).

## Build
- Learning-rate warmup, then cosine decay to a minimum.
- Gradient clipping.
- Evaluation every N steps, averaged over fixed validation batches.
- Checkpoints: the latest and the best, written safely; resume from the latest.
- Report tokens per second.
- Dropout, now as a config option (TD-004).

## Done when (tests)
- [ ] The learning-rate schedule matches hand-computed values at a few steps.
- [ ] The resume test from task 037 passes for the PyTorch loop.
- [ ] Interrupting a run with Ctrl-C leaves a loadable checkpoint.

## Check your understanding
1. Why warm up the learning rate at the start?
2. What does gradient clipping protect against?
