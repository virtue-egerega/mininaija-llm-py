# 018 — A single neuron learns

> **Milestone:** M2 · **Repo:** A · **Depends on:** 017 · **Size:** M (2 h)

## Goal
Your first training loop. Learn w and b in `y = w·x + b` from examples generated with w = 2, b = 1.

## Build
- About 20 (x, y) examples.
- Loss: mean squared error.
- Loop: forward → loss → reset grads to 0 → backward → update each weight by `− learning_rate × grad` (plain gradient descent, SGD).
- Print the loss every N steps.

## Done when (tests)
- [ ] After training, w is within 0.01 of 2, and b within 0.01 of 1.
- [ ] The same seed gives identical results.
- [ ] Experiment: if you remove the grad reset, what happens? Note the behaviour in a test or comment.
- [ ] Experiment: try a learning rate 10× too big and 100× too small. Describe each in `docs/notes/018-learning-rate.md`.

## Check your understanding
1. Why do we *subtract* the gradient?
2. This loop — forward, loss, backward, update — is the same loop that trains GPT. What changes as models get bigger?
