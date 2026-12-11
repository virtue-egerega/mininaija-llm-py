# 025 — Token and position embeddings

> **Milestone:** M4 · **Repo:** A · **Depends on:** 024 · **Size:** S (1 h)

## Goal
Turn ids into vectors that can carry meaning, and tell the model *where* each token is.

## Build
- Token embedding table: V rows × C columns of Values. An id looks up its row.
- Position embedding table: T rows × C columns. Position t looks up row t.
- The input to the Transformer at position t = token vector + position vector.

## Done when (tests)
- [ ] The output for a sequence of length n is n vectors of size C.
- [ ] After a backward pass, only the token rows that were *used* have non-zero gradients.
- [ ] A position beyond T raises a clear error.

## Check your understanding
1. An embedding lookup is the same as multiplying a one-hot vector by a matrix. Show why.
2. Without position embeddings, would "dog bite man" and "man bite dog" look different to attention? (Task 036 tests this.)
