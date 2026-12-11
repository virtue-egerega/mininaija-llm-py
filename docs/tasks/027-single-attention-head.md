# 027 — One causal attention head

> **Milestone:** M4 · **Repo:** A · **Depends on:** 024, 026 · **Size:** M (2–3 h)

## Goal
A single attention head: a sequence of n vectors in, n context-aware vectors out.

## Build
- Three linear layers (no bias) produce a query, key and value from each input vector.
- For each position t:
  - score it against keys 0..t only (causal)
  - scale by 1/√(head size)
  - apply softmax
  - take the weighted sum of the values
- Option to return the attention weights, for inspection (FR-A10).

## Done when (tests)
- [ ] With q, k, v set to the task 026 numbers, the output matches your paper answer.
- [ ] Every row of attention weights sums to 1.
- [ ] **Causality test:** changing token 3 doesn't change the outputs at positions 1 and 2.
- [ ] The gradient check passes on a tiny example.

## Check your understanding
1. The causality test is one of the most important tests in the project. What would the model learn if it failed?
2. Note how much work one head of 3 tokens takes in pure Python. What does that tell you about T?
