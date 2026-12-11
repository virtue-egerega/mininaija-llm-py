# 051 — Experiments on the real corpus

> **Milestone:** M8 · **Repo:** B · **Depends on:** 050 · **Size:** L (several sessions)

## Goal
Answer real questions with controlled experiments. Each one changes one thing.

## Suggested questions
1. Model size: how does validation loss change from ~1M to ~5M weights?
2. Context length: 64 vs 128 vs 256 characters.
3. Learning rate: three values.
4. ReLU vs GELU (TD-004).
5. Weight tying (OD-01).
6. Dropout on vs off.

## Done when
- [ ] At least 4 experiments are logged in `docs/experiments.md`, each with a question, setup, result and conclusion.
- [ ] The best model is identified, with its fixed-prompt samples.
