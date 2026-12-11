# 0011 — `uv` for Python environments and dependencies

- **Status:** Accepted
- **Date:** 2026-12-11
- **Resolves:** OD-05

## Context
Both repositories need a reproducible Python environment.
- Repo A has no dependencies at all (ADR 0002).
- Repo B needs PyTorch from the CPU-only package index (ADR 0005), plus NumPy and Matplotlib.

The choice was between the standard library's `python -m venv` with `pip`, and `uv`, which is already installed in WSL.

## Decision
Use `uv` in both repositories:
- `uv init --package` creates the project.
- `pyproject.toml` declares dependencies.
- `uv.lock` pins exact versions, and is committed.
- `uv sync` creates `.venv/` and installs the project into it.
- `uv run …` runs commands inside the environment.
- Python is pinned to 3.12 via `.python-version`.

## Consequences
- **Reproducible:** `uv.lock` records the exact version of every package, so a fresh clone plus `uv sync` rebuilds the same environment.
- **Repo B:** the CPU-only PyTorch index is declared once in `pyproject.toml` instead of being remembered as a pip flag.
- **Repo A stays pure:** `uv` is a tool *around* the project, not a dependency *of* it. The code imports only the standard library, and `dependencies = []` in `pyproject.toml` is the visible check.
- **Fast:** installs and syncs take seconds.
- **Not the standard-library route:** anyone reproducing the project needs `uv` installed. This is documented in each README.
- **Rename before creating:** `.venv/` stores absolute paths, so a folder must be renamed *before* the environment is created. If it's renamed after, delete `.venv/` and run `uv sync` again.

## Alternatives considered
- **`python -m venv` + `pip`:** standard library and universally known, but there's no lock file by default, and the PyTorch CPU index must be passed by hand on every install.
