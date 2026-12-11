# 058 — Benchmark repo A vs repo B

> **Milestone:** M7 · **Repo:** both · **Depends on:** 043, 057 · **Size:** M (2–3 h + run time)

## Goal
Run the benchmark protocol and write up the comparison.

## Build
- Run each benchmark config in both repos.
- One report (`docs/benchmark-results.md`, plus a chart) with:
  - loss curves for A and B overlaid, which should coincide
  - time per step for each config, for A vs B
  - how time per step grows with model size in each repo

## Done when
- [ ] The report is written, with the numbers and your explanation.
- [ ] You've compared the results with your predictions from task 057.

## Check your understanding
1. Where does PyTorch's speed come from? Name at least three sources (e.g. vectorised C++ kernels, multiple threads, no Python object per number).
2. How does the cost of each implementation grow as the embedding size C doubles? Does the measurement match the theory?
