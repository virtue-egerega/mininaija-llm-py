# 017 — Gradient-check every operation

> **Milestone:** M2 · **Repo:** A · **Depends on:** 016 · **Size:** S (1 h)

## Goal
Prove that every operation's backward rule is correct.

## Build
- One gradient-check test per operation, at several input values.
- One test on a bigger random expression mixing every operation.
- A reusable test helper: "check this function's gradients", for tasks 024–032.

## Done when
- [ ] Every operation passes with relative error < 1e-6.
- [ ] `relu` is tested away from 0 (the kink). Write a comment explaining why.
- [ ] Break one backward rule on purpose: the test fails. Then restore it.

## Check your understanding
1. Why is "break it on purpose and watch the test fail" worth doing?
2. Why is relu's gradient check unreliable at exactly 0?
