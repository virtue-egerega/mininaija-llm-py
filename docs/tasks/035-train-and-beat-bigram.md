# 035 — Train on the sample corpus and beat the bigram

> **Milestone:** M5 · **Repo:** A · **Depends on:** 034 · **Size:** M (1 h + training time)

## Goal
The first real result of Stage A.

## Build
- Train with your OD-07 config and Adam, on the same data split as the bigram.
- Record the run in `docs/experiments.md`: config, seed, time, losses, samples.

## Done when
- [ ] The Transformer's validation loss is below the bigram baseline from task 022.
- [ ] Samples are saved and compared with the bigram's samples.

## Check your understanding
1. *Why* can the Transformer beat the bigram? What information does it use that the bigram can't?
2. What limits the Stage A model's quality the most: data, size or context?
