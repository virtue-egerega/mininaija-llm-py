# 005 — Text normalisation

> **Milestone:** M1 · **Repo:** A · **Depends on:** 004 · **Size:** S (1–2 h)

## Goal
A function `normalise(text) -> text` that maps different spellings of the *same characters* onto one form.

## Why
With character-level tokens, `’` and `'` are different tokens. The model would split its tiny capacity learning two versions of every contraction. Normalisation removes differences that carry no meaning.

## Build
- Unicode NFC normalisation (look up what NFC vs NFD means).
- Map typographic quotes, dashes and the ellipsis character to plain forms.
- Remove invisible characters (zero-width spaces, byte-order mark) and control characters.
- Collapse runs of whitespace to one space; trim the ends.
- **Keep** accented letters and tone marks (e.g. in Yoruba or Igbo words). They are real data.

## Done when (tests)
- [ ] `don’t` → `don't`; `“Abeg”` → `"Abeg"`.
- [ ] Multiple spaces and tabs collapse; leading and trailing space is gone.
- [ ] A word with a tone mark survives unchanged.
- [ ] The NFD and NFC forms of the same accented word normalise to identical strings.
- [ ] Normalising twice gives the same result as once (idempotent).

## Check your understanding
1. Why not lowercase everything? What would the model gain and lose?
2. What does "idempotent" mean, and why is it a good property here?
