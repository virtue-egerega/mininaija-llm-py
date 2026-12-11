# 047 — Binary token files and fast batches

> **Milestone:** M8 · **Repo:** B · **Depends on:** 046 · **Size:** S (1–2 h)

## Goal
Tokenize the corpus once into binary files, and read random training windows from them without loading everything into memory (FR-B3).

## Build
- Encode train and val with repo B's tokenizer reader (task 056) to compact integer arrays on disk (16-bit ids are enough for characters).
- Use a memory-mapped reader to produce random (input, target) batches as tensors.

## Done when (tests)
- [ ] Decoding a window read from disk equals the same slice of the original text.
- [ ] Batches have the right shape; the target is the input shifted by one.

## Check your understanding
1. Why does this matter little at 1 MB, but a lot at 10 GB?
