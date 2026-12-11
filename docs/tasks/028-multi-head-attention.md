# 028 — Multi-head attention

> **Milestone:** M4 · **Repo:** A · **Depends on:** 027 · **Size:** S (1–2 h)

## Goal
H heads running in parallel, each of size C/H, concatenated, then mixed by an output projection.

## Build
- H single heads; C must divide evenly by H (raise an error otherwise).
- Concatenate the head outputs → a C-dimensional vector per position → output linear layer.

## Done when (tests)
- [ ] The output has n vectors of size C.
- [ ] A C that isn't divisible by H raises a clear error.
- [ ] The causality test still passes.
- [ ] The gradient check passes.
- [ ] The parameter count matches your formula (write the formula first).

## Check your understanding
1. Why can several small heads be better than one big head of the same total size?
