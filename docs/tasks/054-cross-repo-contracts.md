# 054 — Cross-repo file contracts

> **Milestone:** M6 · **Repo:** A (docs) · **Depends on:** 011, 037, 039 · **Size:** M (2 h) · **No code**

## Goal
`docs/contracts.md`: the exact format of every file passed between the repos (ADR 0010). It's written before repo B exists, so B is built against the contract, not against A's code.

## Must define, for each contract
- path inside `shared-data/` or the run folder
- encoding, plus every field, with its type and meaning
- a `format_version`, and what happens on mismatch
- an example

Contracts to define:
1. Processed corpus: `train.txt`, `val.txt`, `*.jsonl`, `stats.json` (from task 008)
2. `tokenizer.json` (from task 011)
3. Checkpoint: config, parameter names, shapes and value layout (from task 037, OD-08)
4. Reference outputs: fixed input ids, logits, loss, gradient of every parameter, weights after one optimiser step (task 055)
5. Metrics CSV: identical columns in both repos, including time per step and tokens per second (task 057)

## Done when
- [ ] Every contract has a field list and an example.
- [ ] Repo A's existing outputs (tasks 008, 011, 037, 039) conform. Adjust the code, or the contract, where they don't.

## Check your understanding
1. Why version a file format? What happens without it, six months from now?
2. Which contract would a future API (v1.0) consume?
