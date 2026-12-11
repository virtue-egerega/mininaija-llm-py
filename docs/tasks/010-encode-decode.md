# 010 — Encode and decode

> **Milestone:** M1 · **Repo:** A · **Depends on:** 009 · **Size:** S (1 h)

## Goal
`encode(text) -> list of ids` and `decode(ids) -> text`.

## Build
- Encode: each character → its id; unseen characters → 0 (unknown).
- Decode: each id → its character; id 0 → a visible placeholder (e.g. `�`).
- Report the unknown-character rate on `val.txt`.

## Done when (tests)
- [ ] `decode(encode(s)) == s` for every line of `train.txt` (round trip).
- [ ] A string with an unseen character encodes it as 0, and decodes it to the placeholder.
- [ ] The unknown rate on validation is reported (it should be near zero).

## Check your understanding
1. "id 5 = H" — does the number 5 *mean* anything to the model? Where does meaning come from?
2. Why is a round-trip test such a strong test for a tokenizer?
