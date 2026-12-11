# 0001 — Single repository

- **Status:** Superseded by [0010](0010-two-repositories.md)
- **Date:** 2026-12-09

## Context
The project has several parts: data preparation, tokenizer, model, training, inference, evaluation. Training and inference both depend on the same model definition and tokenizer. There is one developer, and everything is changing together while learning.

## Decision
One repository, `miniNaija-llm`, holding all stages (pure Python and PyTorch), docs and tests.

## Consequences
- One copy of the model definition and tokenizer, shared by training and inference.
- Folder boundaries and dependency rules (PRD §12) must do the job separate repos would do. In particular, inference must never import training code.
- A future API (v1.0) gets **its own** repository: it has its own life cycle (deployments, users, uptime), and it consumes a released bundle (config + tokenizer + weights).

## Alternatives considered
- **Separate repos for training and inference:** duplicated model code that would drift apart; premature for one developer.
- **Repo per stage (pure Python / PyTorch):** the bridge test needs both side by side.
