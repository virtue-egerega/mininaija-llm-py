# 001 — Environment and repository skeleton (repo A)

> **Milestone:** M0 · **Repo:** A · **Depends on:** — · **Size:** S (1 h) · **Decisions:** OD-03, OD-05, OD-11

## Goal
A working Python environment for repo A, an empty project matching PRD §12, the shared-data folder, and a test runner that runs and passes. Repo B is created later, in task 040.

## Why
Every later task assumes you can run code and tests with one command. Setting up the boundaries now (as folders) is cheaper than untangling them later.

## Build
- Decide and record as ADRs:
  - OD-11: repository names and where the docs live
  - OD-05: `venv` or `uv`
  - OD-03: time budget
- Rename or move this folder per OD-11; remove the empty `miniNaija-backend` folder if it's no longer needed.
- Create the environment with Python 3.12 inside WSL.
- Create the repo A layout from PRD §12, with empty packages.
- Create `shared-data/` beside the repos (not inside either). Decide how each repo finds it: e.g. a config value or an environment variable, never a hard-coded absolute path.
- Initialise git; add a `.gitignore` that follows ADR 0006.
- Add a `README.md`: what the repo is, how to run the tests, and where the shared data lives.
- Add one trivial test that imports the package.

## Done when
- [ ] `python -m unittest` runs from the repo root and reports 1 test passing.
- [ ] `git status` doesn't show `runs/`, the environment folder, or anything from `shared-data/`.
- [ ] OD-03, OD-05 and OD-11 are resolved as ADRs.

## Check your understanding
1. Why is `src/` layout safer than putting the package at the repo root?
2. Why does `shared-data/` live *outside* both repositories?
