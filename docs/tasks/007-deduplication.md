# 007 — Deduplication

> **Milestone:** M1 · **Repo:** A · **Depends on:** 006 · **Size:** S (1 h)

## Goal
Remove repeated passages across the whole corpus, not only within one file.

## Why
- Duplicates get memorised.
- If a duplicate lands in both train and validation, validation loss lies: the model is "tested" on text it has already seen.

## Build
- A dedup key that ignores case, punctuation and spacing differences.
- Keep the first occurrence; count the dropped ones per source.

## Done when (tests)
- [ ] An exact duplicate is removed.
- [ ] "Abeg, come." and "abeg come" count as duplicates.
- [ ] Duplicates across two different sources are caught.
- [ ] The order of the kept lines is preserved.

## Check your understanding
1. Why must dedup happen *before* the train/validation split?
2. What kind of near-duplicate would this miss? (See TD-006.)
