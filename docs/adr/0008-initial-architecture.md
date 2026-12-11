# 0008 — Initial Transformer architecture choices

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
"GPT-style decoder-only Transformer" leaves many smaller choices open. Stage A favours the simplest option that still teaches the real idea.

## Decision
| Choice | v0.1 setting | Why |
|---|---|---|
| Model type | Decoder-only, causal | Next-token prediction; GPT family |
| Positions | Learned positional embeddings | Simplest; one table lookup |
| Normalisation | LayerNorm, applied *before* each sub-layer (pre-LN) | Stable training without tuning (GPT-2 style) |
| Feed-forward activation | ReLU | Simplest derivative; GELU is a later experiment |
| Feed-forward width | 4 × embedding size | Standard ratio |
| Weight init | Small random normal values (std 0.02), seeded | GPT-2 convention; reproducible |
| Weight tying | **Not decided:** see open decision OD-01 | |
| Dropout | None in Stage A | Tiny model, tiny data; keeps the maths simple |

## Consequences
- Matches GPT-2 closely enough that later reading (papers, nanoGPT) maps directly.
- ReLU and no dropout are knowingly simpler than production models. Recorded as TD-004.
