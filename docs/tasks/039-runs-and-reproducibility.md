# 039 — Run folders and reproducibility

> **Milestone:** M6 · **Repo:** A · **Depends on:** 037 · **Size:** S (1–2 h)

## Goal
Every training run is self-describing and repeatable.

## Build
- Configs live in files under `configs/`. Training takes a config path.
- Each run writes `runs/<date-time>_<name>/` containing:
  - the config used
  - the metrics CSV
  - checkpoints
  - samples
- Turn `docs/experiments.md` into a proper template: question → setup → result → conclusion.

## Done when (tests)
- [ ] Two runs with the same config and seed produce identical metrics files.
- [ ] A run folder alone is enough to reload the model and see how it was trained.

## Check your understanding
1. What exactly would you need to send someone so they can reproduce your result?
