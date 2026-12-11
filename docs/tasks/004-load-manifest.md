# 004 — Load and validate the manifest

> **Milestone:** M1 · **Repo:** A · **Depends on:** 003 · **Size:** S (1 h)

## Goal
A function that reads `data/sources.json`, validates every entry, and returns the list of sources. Raw text can then only be reached through it.

## Build
- Read the manifest; turn each entry into a simple record (e.g. a dataclass).
- Reject with a clear error:
  - a missing licence
  - an unknown language code
  - a duplicate id
  - a listed file that doesn't exist
- Provide a way to read a source's lines, skipping blank lines.

## Done when (tests in `tests/test_manifest.py`)
- [ ] A valid manifest loads, and the count of sources is correct.
- [ ] Each invalid case above raises an error whose message names the source id.
- [ ] Reading the sample source returns its non-blank lines.

## Check your understanding
1. Why is "the code refuses unlisted files" stronger than "we promise to document sources"?
