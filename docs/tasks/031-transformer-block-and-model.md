# 031 — Transformer block and the full model

> **Milestone:** M5 · **Repo:** A · **Depends on:** 025, 028, 029, 030 · **Size:** M (2–3 h) · **Decisions:** OD-01, OD-07

## Goal
Assemble the complete GPT-style model.

## Build
- Block (pre-LN, with residuals):
  - x = x + attention(LayerNorm(x))
  - x = x + feed_forward(LayerNorm(x))
- Model: embeddings → N blocks → final LayerNorm → linear layer to V logits per position.
- A config object holding V, C, H, N and T.
- **Before writing it:** derive the parameter-count formula on paper.
- Measure the time for one forward + backward pass at a few candidate configs. Use the measurements to decide OD-07 (Stage A sizes) within the 1-hour budget.
- Decide OD-01 (weight tying), or record it as a later experiment.

## Done when (tests)
- [ ] The parameter count matches your formula exactly.
- [ ] The output is n × V logits.
- [ ] The causality test passes on the whole model.
- [ ] Step-0 loss ≈ ln V (not exact this time: random init).
- [ ] OD-07 is resolved as an ADR, with your timing table.

## Check your understanding
1. What does the residual "x = x + …" let gradients do?
2. Walk one character through the whole model and name every step.
