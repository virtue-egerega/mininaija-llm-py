# Tech Debt Register

Known shortcuts we've accepted on purpose. Each item says why we accepted it and the trigger for paying it back.

Debt is fine when it's **written down**; the dangerous kind is the one nobody remembers taking on. Add an item whenever you think "this is good enough for now".

| ID | Debt | Why accepted | Repay when | Status |
|---|---|---|---|---|
| TD-001 | Scalar autograd is very slow (one Python object per number) | Visibility is the point of Stage A (ADR 0003) | Never in Stage A: Stage B replaces it | Accepted |
| TD-002 | Stage A checkpoints are JSON: large and slow for many weights | Human-readable; you can open and inspect your weights | Stage B uses binary checkpoints | Accepted |
| TD-003 | Character-level tokens: long sequences, little context per window | Simplest tokenizer (ADR 0004) | v0.3 (BPE) | Accepted |
| TD-004 | ReLU instead of GELU; no dropout in Stage A | Simplest maths (ADR 0008) | Stage B experiments, after the bridge test | Accepted |
| TD-005 | Language tagging of "mixed" sources is a keyword heuristic, not a classifier | Good enough for corpus statistics | v0.2 (dataset improvement) or v0.5 (evaluation) | Accepted |
| TD-006 | Deduplication is exact / near-exact only, not fuzzy (e.g. MinHash) | Small corpus; exact covers most cases | When corpus > ~10 MB, or duplicates are found in samples | Accepted |
| TD-007 | No continuous integration: tests run by hand | One developer, local work | When the repo gets a remote (OD-10) | Accepted |
| TD-008 | Single-process CPU training; no performance tuning | Correctness first | Stage B, when training time exceeds the budget | Accepted |
| TD-009 | Repo B has its own tokenizer loader, duplicating repo A's decode/encode (~20 lines) | Keeps the repos independent (ADR 0010); a contract test guards against drift | If a third implementation appears, or the tokenizer becomes BPE (v0.3): consider a shared package | Accepted |

## Template

```markdown
| TD-NNN | What the shortcut is | Why we took it | The trigger to fix it | Accepted / Repaid in task NNN |
```
