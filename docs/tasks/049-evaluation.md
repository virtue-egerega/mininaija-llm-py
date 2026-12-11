# 049 — Evaluation beyond a single loss number

> **Milestone:** M8 · **Repo:** B · **Depends on:** 048 · **Size:** M (2–3 h)

## Goal
The evaluation checks from PRD §10, automated for every run.

## Build
- Validation loss reported separately for `pcm` and `en-NG` (using the language tags from task 008).
- A fixed prompt set, `eval/prompts.txt`, in git and never changed casually. Every run samples it and saves the outputs.
- A bigram baseline in PyTorch on the real corpus. Every run's report shows "beats baseline: yes/no".
- Perplexity (e to the power of the loss), alongside the loss.

## Done when
- [ ] One command evaluates a run folder and writes a report.

## Check your understanding
1. What does a perplexity of 5 mean intuitively?
2. Why must the prompt set stay fixed across versions?
