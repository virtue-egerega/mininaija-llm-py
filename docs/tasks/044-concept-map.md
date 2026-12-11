# 044 — Concept map: what PyTorch does for you

> **Milestone:** M7 · **Repo:** B · **Depends on:** 043 · **Size:** S (1–2 h) · **No code**

## Goal
Write `docs/notes/044-stage-a-to-pytorch.md`: a table mapping each Stage A thing you built to its PyTorch equivalent, with one sentence each (learning outcome L10).

## Must cover
- `Value` and `.grad` ↔ tensor and `.grad`
- `backward()` ↔ autograd
- resetting grads ↔ `zero_grad`
- your Adam ↔ `torch.optim.AdamW`
- `parameters()` ↔ `nn.Module.parameters()`
- the causal mask
- batching
- `no_grad` at inference time

## Done when
- [ ] Every row is written from your own understanding, and you can explain any row out loud.
