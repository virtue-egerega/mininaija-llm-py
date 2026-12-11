# 009 — Character vocabulary

> **Milestone:** M1 · **Repo:** A · **Depends on:** 008 · **Size:** S (1 h)

## Goal
Build the vocabulary, the list of characters and their ids, from **training text only**.

## Build
- Collect the distinct characters in `train.txt`, in sorted order, so the same text always gives the same ids.
- Reserve id 0 for "unknown".
- Expose `vocab_size`.

## Done when (tests)
- [ ] The vocabulary from "banana" is {unknown, a, b, n}: size 4.
- [ ] The same text gives the same ids, every run.
- [ ] Your sample corpus's vocabulary size is printed. Write it down: you'll use it in task 020.

## Check your understanding
1. Why build the vocabulary from training text only, and not from validation too?
2. Roughly how many characters do you expect for Nigerian English + Pidgin? What surprised you in the real list?
