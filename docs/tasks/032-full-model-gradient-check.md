# 032 — Gradient-check the whole model

> **Milestone:** M5 · **Repo:** A · **Depends on:** 031 · **Size:** S (1 h)

## Goal
Prove backpropagation through the whole Transformer is correct before training it.

## Build
- A tiny config: e.g. V = 5, C = 4, H = 2, N = 1, T = 3.
- Gradient-check a random sample of parameters from every kind of layer.

## Done when
- [ ] Every sampled parameter passes with relative error < 1e-6 (PRD §10).

## Check your understanding
1. Why check before training rather than after "it doesn't learn"?
