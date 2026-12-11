# 019 — Softmax and cross-entropy

> **Milestone:** M3 · **Repo:** A · **Depends on:** 017 · **Size:** M (2 h)

## Goal
Turn a list of scores (logits) into probabilities, and measure how wrong a prediction was.

## Build
- `softmax(logits)`: exponentiate, then divide by the sum. First subtract the largest logit, for numerical stability.
- `cross_entropy(logits, target_id)`: −log(probability of the target).
- Both are built only from engine operations (no new backward rules).

## Done when (tests)
- [ ] Softmax outputs are all positive and sum to 1.
- [ ] Logits of [1000, 1001] don't overflow.
- [ ] With all-equal logits over V classes, cross-entropy = ln V exactly.
- [ ] Gradient check passes for cross-entropy.
- [ ] **Discovery test:** the gradient of the loss with respect to the logits equals `softmax − one_hot(target)`. Assert it, then explain in a comment why that's so neat.

## Check your understanding
1. Why does subtracting the max not change the softmax result?
2. With 1% probability on the right answer, what's the loss? And with 90%?
3. What does the `softmax − one_hot` gradient *mean* intuitively?
