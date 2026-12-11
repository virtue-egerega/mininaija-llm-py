# 037 — Save and reload a checkpoint

> **Milestone:** M6 · **Repo:** A · **Depends on:** 035 · **Size:** M (2 h) · **Decisions:** OD-08

## Goal
Save a trained model as a bundle (config + tokenizer + weights) and get the *exact* same model back.

## Build
- Decide OD-08: the parameter names and layout. Keep task 042 (copying weights into PyTorch) in mind.
- The checkpoint (JSON) holds:
  - config
  - tokenizer
  - every weight, by name
  - training step
  - seed
  - optimiser state (Adam's m and v)
- Write the file safely: write to a temporary file, then rename it, so a crash never leaves a half-written checkpoint.

## Done when (tests)
- [ ] Save → load → identical logits on a fixed input.
- [ ] **Resume test:** training 20 steps, saving, loading and training 20 more gives the same weights as 40 uninterrupted steps.
- [ ] Loading a checkpoint with a missing weight fails clearly.

## Check your understanding
1. Why does resuming need the optimiser state, not just the weights?
2. Why is "write then rename" safer than writing directly?
