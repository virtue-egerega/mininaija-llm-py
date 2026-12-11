# 002 — Data licensing process and manifest schema

> **Milestone:** M0 · **Repo:** A · **Depends on:** — · **Size:** S (1–2 h) · **Decisions:** OD-04, OD-09

## Goal
A written process for accepting any text into the corpus, and the exact shape of `data/sources.json`.

## Why
The PRD makes provenance traceable a requirement. Doing it after collecting data never works: you forget where things came from. The manifest is how the code *enforces* it: no manifest entry, no data.

## Build
- Write `docs/data-licensing.md` covering:
  - which licences are acceptable, e.g. public domain, CC0, CC BY, CC BY-SA, explicit written permission
  - which licences are *not* acceptable, and why NC/ND licences need thought
  - a checklist to complete before downloading anything
  - a personal-data rule (no text that identifies private individuals)
  - what "mixed" language means
- Define the manifest fields: `id`, `file`, `language` (`pcm` / `en-NG` / `mixed`), `licence`, `url`, `description`, `collected` (date).
- Decide OD-04 (self-written sample vs licensed source) and OD-09 (raw data backup location).

## Done when
- [ ] `docs/data-licensing.md` exists, with the checklist.
- [ ] The manifest schema is documented with one example entry.
- [ ] OD-04 and OD-09 are resolved.

## Check your understanding
1. A dataset is on GitHub and was used in a published paper. Does that mean you may use it? What do you check?
2. What's the practical difference between CC BY and CC BY-SA for a model trained on the text?
