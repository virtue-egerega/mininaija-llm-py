# 055 — Export reference outputs from repo A

> **Milestone:** M6 · **Repo:** A · **Depends on:** 037, 054 · **Size:** S (1–2 h)

## Goal
Repo A writes a reference file that repo B's bridge test checks against: the "answer key" computed by your hand-built engine.

## Build
- A command that takes a checkpoint and a fixed input, then:
  1. runs forward and backward once
  2. writes the logits, the loss and every parameter's gradient
  3. applies one optimiser step and writes the new weights
- Follow the reference-output contract (task 054).

## Done when (tests)
- [ ] Running it twice produces identical files.
- [ ] Reloading the file gives back exactly the logits and loss the model produces.

## Check your understanding
1. Why is a *file* a better bridge between the repos than an import?
