# 0006 — Data and weights stay out of git

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
Raw corpora and trained weights are large, change often, and raw text may have licences that forbid redistribution. Git is good at text that people edit, and bad at large binaries.

## Decision
Git stores code, configs, docs, tests and the data **manifest** (`data/sources.json`). It does not store raw or processed data, tokenized files, checkpoints or run folders.

## Consequences
- Every dataset and model must be reproducible from: manifest + raw files + code + config + seed.
- The manifest is the single source of truth for what data exists and under what licence.
- Raw files must be backed up separately (they are not recoverable from git).
- Exception: a small sample corpus written by the developer for this project may be committed, if its licence is recorded as such.
- Later: weights may be published to a model hub (e.g. Hugging Face) as releases.

## Alternatives considered
- **Git LFS:** adds tooling for little benefit at this scale, and doesn't solve the licensing concern.
