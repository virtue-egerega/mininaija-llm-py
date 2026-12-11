# Architecture Decision Records (ADRs)

An ADR records one significant decision: the context, what we chose, what we gave up, and what follows from it. ADRs are never edited after acceptance. A changed mind gets a **new** ADR that supersedes the old one, so the history of *why* is never lost.

Decisions not yet made live in [`../open-decisions.md`](../open-decisions.md). When one is settled, it becomes an ADR here.

| # | Title | Status |
|---|---|---|
| [0001](0001-single-repository.md) | Single repository | Superseded by 0010 |
| [0002](0002-pure-python-then-pytorch.md) | Build in pure Python first, then PyTorch | Accepted |
| [0003](0003-scalar-autograd-engine.md) | Scalar autograd engine for Stage A | Accepted |
| [0004](0004-character-level-tokenizer.md) | Character-level tokenizer for v0.1 | Accepted |
| [0005](0005-cpu-only.md) | CPU-only training | Accepted |
| [0006](0006-data-and-weights-outside-git.md) | Data and weights stay out of git | Accepted |
| [0007](0007-same-architecture-both-stages.md) | Identical architecture in both stages | Accepted |
| [0008](0008-initial-architecture.md) | Initial Transformer architecture choices | Accepted |
| [0009](0009-stdlib-unittest.md) | Standard-library `unittest` for tests | Accepted |
| [0010](0010-two-repositories.md) | Two repositories, one per stage | Accepted |
| [0011](0011-uv-for-environments.md) | `uv` for Python environments and dependencies | Accepted |

## Template

```markdown
# NNNN — Title

- **Status:** Proposed | Accepted | Superseded by NNNN
- **Date:** YYYY-MM-DD

## Context
What problem or force makes a decision necessary?

## Decision
What we chose.

## Consequences
What becomes easier, what becomes harder, what we must now do.

## Alternatives considered
What else we looked at, and why not.
```
