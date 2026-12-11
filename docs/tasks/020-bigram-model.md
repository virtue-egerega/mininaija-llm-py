# 020 — The bigram model

> **Milestone:** M3 · **Repo:** A · **Depends on:** 011, 019 · **Size:** S (1–2 h)

## Goal
The simplest possible language model: predict the next character from **only** the current one. It's a V × V table of learnable logits.

## Build
- A table of V × V Values; row i holds the logits for "what follows character i".
- Initialise every value to 0.
- Forward: the current id selects a row; cross-entropy against the next id.
- **Before running it,** use your vocabulary size from task 009 to predict the step-0 loss on paper. Write the number down.

## Done when (tests)
- [ ] The measured step-0 loss equals ln V (exactly, with zero init).
- [ ] The number of parameters is V².

## Check your understanding
1. Why is the starting loss exactly ln V when every logit is 0?
2. What can a bigram model *never* learn, however long it trains? Give a Pidgin example.
