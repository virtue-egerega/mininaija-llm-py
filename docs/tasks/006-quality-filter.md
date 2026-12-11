# 006 — Quality filter

> **Milestone:** M1 · **Repo:** A · **Depends on:** 005 · **Size:** S (1 h)

## Goal
A function that decides whether a normalised line is usable and, if not, returns the *reason*.

## Build
- Reject lines that are:
  - too short (choose a minimum and justify it)
  - containing URLs
  - mostly non-letters (number tables, symbol rows)
- Return a reason code (e.g. `too_short`, `contains_url`, `low_letter_ratio`), or "ok".

## Done when (tests)
- [ ] Every bad line you planted in task 003 is rejected, with the expected reason.
- [ ] Normal Pidgin and English sentences pass.
- [ ] A short but meaningful line, like "How far?", is handled the way you decided. The test documents the decision.

## Check your understanding
1. Why return a *reason* instead of just True/False?
2. What good text might your filter wrongly throw away?
