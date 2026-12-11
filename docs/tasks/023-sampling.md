# 023 — Sampling text

> **Milestone:** M3 · **Repo:** A · **Depends on:** 022 · **Size:** S (1–2 h)

## Goal
Generate text from the trained bigram: your first "language model output".

## Build
- Pick a random id according to a list of probabilities, using a seeded generator.
- Generation loop: current id → probabilities → sample the next id → repeat → decode.
- Temperature: divide the logits by it before softmax. A temperature of 0 means "always take the most likely" (greedy).

## Done when (tests)
- [ ] Sampling 10,000 times from [0.7, 0.2, 0.1] gives frequencies within ±0.02 of those values.
- [ ] Temperature 0 is deterministic.
- [ ] The same seed gives the same text.
- [ ] Save samples at temperature 0.5, 1.0 and 1.5 to `docs/notes/023-bigram-samples.md`, with your observations.

## Check your understanding
1. Why does greedy decoding often get stuck repeating itself?
2. What does high temperature do to the probability distribution, mathematically?
