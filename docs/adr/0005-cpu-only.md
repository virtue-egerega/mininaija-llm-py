# 0005 — CPU-only training

- **Status:** Accepted
- **Date:** 2026-12-09

## Context
The laptop has an Intel i5-1335U and Iris Xe integrated graphics. PyTorch's GPU support targets NVIDIA (CUDA), Apple (MPS) and Intel's discrete/data-centre GPUs. Iris Xe support under WSL is unreliable at best.

## Decision
All training in v0.1 runs on the CPU. Stage B installs the CPU-only PyTorch build.

## Consequences
- Model sizes and training-time budgets are set for CPU (PRD §8).
- The CPU-only PyTorch build is a much smaller install than the CUDA build.
- Stage B code should still pick its device from config, so moving to a cloud GPU later is a config change, not a rewrite.

## Alternatives considered
- **Intel GPU acceleration:** not worth the setup risk for v0.1; revisit if CPU training becomes the bottleneck.
- **Cloud GPU:** unnecessary at v0.1 sizes; revisit at v0.4 (fine-tuning).
