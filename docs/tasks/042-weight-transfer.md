# 042 — Load a repo A checkpoint into the PyTorch model

> **Milestone:** M7 · **Repo:** B · **Depends on:** 041, 054 · **Size:** S (1–2 h)

## Goal
Read a checkpoint file written by repo A (according to the checkpoint contract) into the PyTorch model.

## Build
- A checkpoint reader in `contracts/`, following `docs/contracts.md`. Check `format_version`.
- Map each contract parameter name to its PyTorch counterpart.
- Mind the layouts: PyTorch's `nn.Linear` stores weights as (out × in). Check what the contract says.
- Fail loudly on any missing, extra or wrongly shaped parameter.

## Done when (tests)
- [ ] Every parameter maps one-to-one; none is left over.
- [ ] A wrong shape, or an unsupported `format_version`, is caught with a clear error.

## Check your understanding
1. Why does parameter naming (OD-08, decided in task 037) suddenly matter so much here?
