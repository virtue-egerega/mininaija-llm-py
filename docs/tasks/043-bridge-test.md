# 043 — The bridge test

> **Milestone:** M7 · **Repo:** B · **Depends on:** 042, 055, 056 · **Size:** M (2 h)

## Goal
Prove the PyTorch model computes **exactly** what you built by hand (FR-B2), without importing repo A's code (ADR 0010).

## Build
- Load the checkpoint and the reference-output file that repo A exported in task 055.
- In PyTorch, with float64:
  1. Run the same fixed input; compare the logits and the loss with the reference.
  2. Run backward; compare **every** parameter's gradient with the reference.
  3. Take one optimiser step; compare the new weights with the reference.

## Done when (tests)
- [ ] Logits and loss match within 1e-9.
- [ ] Every gradient matches within a relative error of 1e-7.
- [ ] The weights after one step match.

## Check your understanding
1. If the logits match but the gradients don't, where would you look?
2. Why use float64 for this test, and float32 for real training?
