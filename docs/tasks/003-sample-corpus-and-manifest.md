# 003 — Sample corpus and manifest

> **Milestone:** M0 · **Repo:** A · **Depends on:** 002 · **Size:** S (1–2 h)

## Goal
A small Nigerian English / Pidgin text file (about 10–50 KB), registered in `data/sources.json`.

## Why
Stage A needs real-looking text to train on, and must not wait for the real corpus (that's M8). Pure Python can't use much more than this anyway.

## Build
- Write or collect the sample text, according to OD-04: one passage per line, UTF-8.
- Mix Pidgin and Nigerian English. Vary the topics: market, family, weather, greetings, work, football.
- Include a few deliberate problems for the cleaning tasks to catch:
  - a duplicated line
  - a line with "smart quotes" (’ “ ”)
  - a line that is only a URL
  - a line that is too short
- Save it in `shared-data/raw/` and register it in repo A's `data/sources.json`.

## Done when
- [ ] The file is 10–50 KB and opens as valid UTF-8.
- [ ] The manifest has a complete entry for it, licence included.
- [ ] You can list the deliberate problems you planted. Keep the list; tasks 005–007 must catch them.

## Check your understanding
1. Why plant bad lines on purpose?
2. Why one passage per line rather than free-flowing paragraphs?
