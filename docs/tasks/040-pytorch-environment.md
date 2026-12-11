# 040 — Create repo B and its PyTorch environment

> **Milestone:** M7 · **Repo:** B · **Depends on:** 039, 054 · **Size:** S (1–2 h)

## Goal
A second, independent repository for Stage B, with PyTorch (CPU build) installed.

## Build
- Create repo B beside repo A (name from OD-11), with the layout from PRD §12.
- Its own environment: PyTorch (CPU-only build, ADR 0005), NumPy, Matplotlib.
- Configure the path to `shared-data/` the same way repo A does.
- A README with the installed versions.
- Repo B must not import repo A in any way: not as a package, not by path tricks.

## Done when
- [ ] Repo B's `python -m unittest` passes, with a one-line PyTorch smoke test.
- [ ] Repo A's tests still pass in an environment *without* PyTorch.
- [ ] A search of repo B for the repo A package name finds nothing.

## Check your understanding
1. PyTorch tensor + autograd vs your Value engine: predict three things that will feel familiar.
2. What would be lost from the performance comparison if B imported A's code?
