# 011 — Tokenizer interface, save and load

> **Milestone:** M1 · **Repo:** A · **Depends on:** 010 · **Size:** S (1 h)

## Goal
A tokenizer that can be saved to a file and loaded back. Its methods form an *interface* that a future BPE tokenizer (v0.3) can also implement.

## Build
- Define the interface: `train`, `encode`, `decode`, `vocab_size`, `save`, `load`.
- Save to JSON in `shared-data/tokenizers/<type>/`, including a `type` field (e.g. `"char"`) so the loader knows which class to rebuild, and a `format_version` (ADR 0010).
- Make the character tokenizer implement the interface.

## Done when (tests)
- [ ] Save → load → identical `encode` output on the whole training text.
- [ ] Loading a file with an unknown `type` fails with a clear error.
- [ ] Nothing outside `tokenizer/` depends on it being character-level.

## Check your understanding
1. Why must a trained model always be shipped *with* its tokenizer?
2. What would break if someone rebuilt the vocabulary from slightly different training text and used it with your saved weights?
