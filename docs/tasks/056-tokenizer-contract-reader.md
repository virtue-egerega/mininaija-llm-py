# 056 — Tokenizer reader in repo B, with a contract test

> **Milestone:** M7 · **Repo:** B · **Depends on:** 040, 054 · **Size:** S (1 h)

## Goal
Repo B reads `tokenizer.json` with its own small loader (TD-009), and proves it encodes exactly like repo A.

## Build
- Loader for the tokenizer contract: encode, decode, vocab size, `format_version` check.
- A contract test: repo A exports a small "encoded sample" (text + its ids). Repo B's loader must produce identical ids, and decode them back.

## Done when (tests)
- [ ] Identical ids on the exported sample, including an unseen character.
- [ ] Round trip: decode(encode(text)) == text on the whole of `train.txt`.

## Check your understanding
1. If the two tokenizers disagreed on a single character's id, how would that show up in the bridge test and the benchmark?
