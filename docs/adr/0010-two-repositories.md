# 0010 — Two repositories, one per stage

- **Status:** Accepted
- **Date:** 2026-12-11
- **Supersedes:** [0001](0001-single-repository.md)

## Context
We want to **compare the two implementations' performance**: the hand-built pure-Python model (Stage A) and the PyTorch model (Stage B). That covers:
- speed: time per step, tokens per second
- memory
- results: loss for the same steps, same data, same seed

A fair comparison needs the two implementations to be truly independent. Neither should share code with the other or reach into its internals, so any difference comes from the implementation itself. ADR 0001 put both stages in one repository, which makes accidental coupling easy (e.g. Stage B quietly importing a Stage A helper).

## Decision
Two repositories, side by side:

```
miniNiaja/
├── <repo A>      Stage A: pure Python, standard library only
├── <repo B>      Stage B: PyTorch
└── shared-data/  (not a repo, not in git) processed corpus + tokenizer files used by both
```

Repository names and the home of the programme docs are open decision OD-11. Proposed names: `miniNaija-handmade` and `miniNaija-torch`.

**1. Repo A owns the data pipeline and the tokenizer.** They're pure Python and are needed first (M1). Repo B never reprocesses raw text.

**2. The repos talk only through files, never through imports.** Each file format is a written **contract** in `docs/contracts.md`:

| Contract | Produced by | Consumed by | Used for |
|---|---|---|---|
| Processed corpus (`train.txt`, `val.txt`, `*.jsonl`, `stats.json`) | A | B | Identical data in both |
| `tokenizer.json` | A | B | Identical token ids in both |
| Checkpoint (weights + config) | A | B | Weight transfer (task 042) |
| Reference outputs (logits, loss, gradients for a fixed input) | A | B | Bridge test, with no import of A's code |
| Metrics CSV (same columns in both repos) | A, B | Benchmark | Performance comparison |
| Benchmark results | A, B | Benchmark report | Side-by-side comparison |

**3. The bridge test (ADR 0007) runs in repo B against a reference file exported by repo A.** The same weights must produce the same outputs and gradients, verified by file instead of by import.

**4. Repo B reads `tokenizer.json` with its own small loader.** A contract test proves it produces exactly the same ids as repo A. This duplicates ~20 lines; accepted as TD-009.

## Consequences
- Neither repo can depend on the other's code. Independence is enforced by the boundary, not by discipline.
- File formats must be defined and versioned before they're consumed; that's more design up front. In exchange, the same contracts are what a future API, another framework (e.g. a NumPy or JAX version), or a model hub upload would use, so they scale.
- Benchmarks are fair by construction: same data files, same tokenizer, same config, same seed, same metrics format.
- Changing a contract requires updating both repos. A contract carries a `format_version` field, so mismatches fail loudly.
- Two environments, two test suites, two READMEs.
- Programme-level documents (PRD, ADRs, open decisions, tech debt, tasks) need one home. The current proposal is repo A, which is where the work starts; see OD-11.

## Alternatives considered
- **One repository (ADR 0001):** simpler, but it invites coupling and weakens the comparison.
- **Repo B installs repo A as a package:** no duplicated tokenizer code, but B then depends on A's internals, which is exactly the coupling we want to avoid.
- **A third repository for the data pipeline and tokenizer:** cleanest separation, but a third repo to maintain for one developer. Revisit if a third implementation appears, or at v0.2 when the dataset becomes the focus.
