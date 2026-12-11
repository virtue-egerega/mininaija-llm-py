# 021 — From token stream to training examples

> **Milestone:** M3 · **Repo:** A · **Depends on:** 011 · **Size:** S (1 h)

## Goal
Turn the encoded training text into (input, target) pairs, sampled randomly in batches.

## Build
- Encode `train.txt` and `val.txt` into lists of ids.
- For a context length T and position i:
  - input = ids[i : i+T]
  - target = ids[i+1 : i+T+1]

  The target is the input shifted by one.
- Random batches of positions, from a seeded generator.
- The bigram model uses T = 1; the Transformer reuses this with a larger T.

## Done when (tests)
- [ ] For "hello" with T = 3, the pair at position 0 is ("hel", "ell"), as ids.
- [ ] Positions never run past the end of the data.
- [ ] The same seed gives the same batches.
- [ ] Data shorter than T + 1 raises a clear error.

## Check your understanding
1. A window of T characters gives T training examples, not 1. Explain.
2. Why sample random windows rather than walk through the text in order?
