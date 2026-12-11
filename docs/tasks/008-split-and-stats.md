# 008 — Train/validation split and stats

> **Milestone:** M1 · **Repo:** A · **Depends on:** 007 · **Size:** M (2 h)

## Goal
One command that runs the whole data stage:

    manifest → normalise → filter → dedup → tag → split → files on disk

## Build
- Language tag per line: trust the manifest for `pcm` and `en-NG`; for `mixed`, use a simple keyword heuristic (see TD-005).
- A seeded shuffle, then a cut into train/validation (e.g. 90/10).
- Write to `shared-data/processed/` (repo B reads these files; the format becomes a contract in task 054):
  - `train.txt` and `val.txt` (one passage per line)
  - `train.jsonl` and `val.jsonl` (text + source + language)
  - `stats.json`: per source, lines kept and dropped by reason; per split, lines, characters and languages
- A command-line entry point, e.g. `python -m mininaija.data.prepare`.

## Done when (tests + manual check)
- [ ] The same seed gives byte-identical output files twice.
- [ ] A different seed gives a different split.
- [ ] Train and validation share no line.
- [ ] `stats.json` counts add up: raw = kept + every dropped reason.
- [ ] You've read `stats.json` for the sample corpus, and it matches what you planted.

## Check your understanding
1. What is validation data *for*? What goes wrong if you tune on it too much?
2. Why fix the seed?
