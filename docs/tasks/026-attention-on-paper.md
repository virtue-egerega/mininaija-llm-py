# 026 — Self-attention by hand, on paper

> **Milestone:** M4 · **Repo:** A · **Depends on:** 019 · **Size:** M (2 h) · **No code**

## Goal
Compute causal self-attention for 3 tokens by hand, so the code in task 027 has a known answer.

## Exercise (write it up in `docs/notes/026-attention.md`)
Use 3 tokens with 2-dimensional queries, keys and values. Choose small integers, e.g.:
- q = [1,0], [0,1], [1,1]
- k = [1,0], [1,1], [0,1]
- v = [1,2], [3,4], [5,6]

1. Compute the score matrix q·kᵀ (3 × 3) and divide by √2.
2. Apply the causal mask: set entries above the diagonal to −∞.
3. Apply softmax to each row.
4. Multiply by v to get the 3 output vectors.
5. Explain in words what token 3 "looked at".

## Done when
- [ ] All the numbers are written down. Keep them: task 027 tests the code against them.

## Check your understanding
1. Why does row 1 of the attention weights always equal [1, 0, 0]?
2. What would change if we didn't divide by √d? Try it with larger numbers.
3. What do the query, the key and the value each *represent*?
