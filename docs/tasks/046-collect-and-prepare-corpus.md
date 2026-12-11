# 046 — Collect and prepare the real corpus

> **Milestone:** M8 · **Repo:** A · **Depends on:** 008, 045 · **Size:** M

## Goal
The real corpus, run through the same data pipeline as the sample.

## Build
- Download the approved sources into `shared-data/raw/`; add manifest entries in repo A; back up the raw files (OD-09).
- Run the data stage; read `stats.json`.
- Spot-check 50 random lines from each split by eye.
- If you find a cleaning problem, add a test for it first, then fix it.

## Done when
- [ ] The processed corpus meets the OD-02 size target.
- [ ] The spot-check notes are in `docs/notes/046-corpus-review.md`.
- [ ] New debts (e.g. fuzzy duplicates found) are added to `tech-debt.md`.
