# 038 — Generate from a prompt (command line)

> **Milestone:** M6 · **Repo:** A · **Depends on:** 023, 037 · **Size:** S (1–2 h)

## Goal
A simple inference interface (FR-A9, PRD FR-10). For example:

    python -m mininaija.handmade.generate --checkpoint … --prompt "How far" --temperature 0.8 --top-k 5

## Build
- Load the bundle; encode the prompt; generate N new characters; print them.
- Top-k: keep only the k most likely tokens before sampling.
- Prompts longer than T: keep the last T characters.
- An empty prompt starts from a newline.
- Inference must **not** import training code (PRD §12).

## Done when (tests)
- [ ] The same seed and prompt give the same output.
- [ ] Top-k = 1 equals greedy decoding.
- [ ] A prompt containing an unseen character still works.
- [ ] A prompt longer than T works.

## Check your understanding
1. Why can't the model use more than T characters of the prompt?
2. Top-k vs temperature: what does each control?
