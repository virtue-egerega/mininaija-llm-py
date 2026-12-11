# 036 — Ablations: remove a part, see what breaks

> **Milestone:** M5 · **Repo:** A · **Depends on:** 035 · **Size:** M (2–3 h + training)

## Goal
Learn *why* each component exists by removing it (learning outcome L6).

## Experiments (same seed and budget each time)
1. No position embeddings.
2. No residual connections.
3. No LayerNorm.
4. **No causal mask.** Watch training loss vs generation quality closely.
5. One head instead of several (same C).

## Done when
- [ ] Each result is in `docs/experiments.md`, with a one-paragraph explanation.

## Check your understanding
1. Without the causal mask, training loss can look *great*. Why is the model useless anyway?
2. Which removal hurt the most? Does that match what you expected?
