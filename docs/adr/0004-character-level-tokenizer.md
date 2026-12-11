# 0004 — Character-level tokenizer for v0.1

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
The model needs text as integers. Options: characters, words, or subwords (BPE).

## Decision
Character-level tokens for v0.1. The vocabulary is built from **training data only**; characters never seen in training map to a reserved "unknown" id.

## Consequences
- Tiny vocabulary (~50–100): fits the small Stage A model, and nothing is ever out of vocabulary in practice.
- Sequences are long, so the context window covers little text.
- The model must learn spelling before it can learn words.
- Everything else must depend only on a tokenizer *interface* (encode, decode, vocab size, save, load), so BPE can drop in at v0.3.

## Alternatives considered
- **Word-level:** huge vocabulary, and Pidgin spelling variation (e.g. "wetin" / "wetyn") creates many rare words.
- **BPE:** that's the v0.3 goal, written by hand then. Too much at once for v0.1.
