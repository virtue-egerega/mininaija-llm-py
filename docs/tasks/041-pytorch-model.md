# 041 — The Transformer in PyTorch

> **Milestone:** M7 · **Repo:** B · **Depends on:** 040 · **Size:** M (3 h)

## Goal
Rebuild the Stage A architecture in PyTorch, exactly (ADR 0007).

## Rules
- **Allowed:** `nn.Module`, `nn.Parameter`, `nn.Linear`, `nn.Embedding`, `nn.LayerNorm` (with eps = 1e-5), tensor operations.
- **Not allowed** until after the bridge test: `nn.MultiheadAttention`, `nn.Transformer*`, `F.scaled_dot_product_attention`.
- Same layer order, same activation, same init scheme, same parameter names where possible.

## Done when (tests)
- [ ] The parameter count equals Stage A's for the same config.
- [ ] The causality test passes.
- [ ] Step-0 loss ≈ ln V.

## Check your understanding
1. In Stage A, attention looped over positions. How does PyTorch compute every position at once? (Matrices and a mask.)
2. What do batching and tensors buy you, compared with Values?
