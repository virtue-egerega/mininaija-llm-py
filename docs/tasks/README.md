# Tasks — MiniNaijaLM v0.1

Small, testable steps from an empty folder to a trained model. Each task:
- takes about 1–3 hours
- has tests or a check that proves it's done
- ends with questions you should be able to answer

Tasks say **what** to build and **how to prove it works**, never **how to code it**. Writing the code is the learning.

## How to work a task

1. **Read** the task. Look up any concept you can't yet explain.
2. **Predict** results before running anything (e.g. the step-0 loss). Being wrong is where the learning happens.
3. **Write the tests first** where you can, then the code.
4. **Run** `python -m unittest`. Every test passes, old ones included.
5. **Answer** the "check your understanding" questions, in your head or in `docs/notes/`.
6. **Update** this index, and `../open-decisions.md` or `../tech-debt.md` if the task touched them.
7. **Review:** ask for a code review before marking the task done, if you want one.

**Rules:**
- Repo A is standard-library only, forever (ADR 0002).
- Repo B never imports repo A. They exchange files only, following `docs/contracts.md` (ADR 0010).
- Tasks 054–058 were added when the work was split into two repos. They slot into M6/M7; follow the "Depends on" column, not the numbering.

**Status values:** Todo · In progress · Done · Blocked

## Milestone map

| Milestone | Tasks | Outcome |
|---|---|---|
| M0 Setup | 001–003 | Environment, licensing process, sample corpus |
| M1 Data + tokenizer | 004–011 | Clean data, character tokenizer |
| M2 Autograd | 012–018 | Hand-built backprop engine; a neuron learns |
| M3 Bigram | 019–023 | First language model, baseline loss, first samples |
| M4 Attention | 024–028 | Linear layers, embeddings, attention, by hand |
| M5 Transformer | 029–036 | Full model trained in pure Python; beats bigram; ablations |
| M6 Checkpoints + inference | 037–039, 054–055 | Save/reload/resume; generate from a prompt; file contracts; reference export |
| M7 PyTorch bridge + benchmark | 040–044, 056–058 | Repo B; same model in PyTorch, proven identical; A vs B performance compared |
| M8 Real corpus | 045–051 | Real data, training at scale, evaluation, experiments |
| M9 Wrap-up | 052–053 | Pipeline explained; limitations; v0.2 handoff |

## Index

| # | Task | Repo | Depends on | Status |
|---|---|---|---|---|
| 001 | [Environment and repository skeleton (repo A)](001-environment-and-skeleton.md) | A | — | Todo |
| 002 | [Data licensing process and manifest schema](002-data-licensing-process.md) | A | — | Todo |
| 003 | [Sample corpus and manifest](003-sample-corpus-and-manifest.md) | A | 002 | Todo |
| 004 | [Load and validate the manifest](004-load-manifest.md) | A | 003 | Todo |
| 005 | [Text normalisation](005-normalise-text.md) | A | 004 | Todo |
| 006 | [Quality filter](006-quality-filter.md) | A | 005 | Todo |
| 007 | [Deduplication](007-deduplication.md) | A | 006 | Todo |
| 008 | [Train/validation split and stats](008-split-and-stats.md) | A | 007 | Todo |
| 009 | [Character vocabulary](009-char-vocabulary.md) | A | 008 | Todo |
| 010 | [Encode and decode](010-encode-decode.md) | A | 009 | Todo |
| 011 | [Tokenizer interface, save and load](011-tokenizer-interface-save-load.md) | A | 010 | Todo |
| 012 | [Derivatives and the chain rule, on paper](012-derivatives-on-paper.md) | A | — | Todo |
| 013 | [`Value`: a number that remembers](013-value-forward.md) | A | 001 | Todo |
| 014 | [The backward pass](014-backward-pass.md) | A | 012, 013 | Todo |
| 015 | [The remaining primitive operations](015-more-operations.md) | A | 014 | Todo |
| 016 | [Numerical gradient checker](016-numerical-gradient-checker.md) | A | 015 | Todo |
| 017 | [Gradient-check every operation](017-gradient-check-all-ops.md) | A | 016 | Todo |
| 018 | [A single neuron learns](018-single-neuron-learns.md) | A | 017 | Todo |
| 019 | [Softmax and cross-entropy](019-softmax-cross-entropy.md) | A | 017 | Todo |
| 020 | [The bigram model](020-bigram-model.md) | A | 011, 019 | Todo |
| 021 | [From token stream to training examples](021-training-pairs.md) | A | 011 | Todo |
| 022 | [Train the bigram model](022-bigram-training.md) | A | 018, 020, 021 | Todo |
| 023 | [Sampling text](023-sampling.md) | A | 022 | Todo |
| 024 | [Linear layer](024-linear-layer.md) | A | 017 | Todo |
| 025 | [Token and position embeddings](025-embeddings.md) | A | 024 | Todo |
| 026 | [Self-attention by hand, on paper](026-attention-on-paper.md) | A | 019 | Todo |
| 027 | [One causal attention head](027-single-attention-head.md) | A | 024, 026 | Todo |
| 028 | [Multi-head attention](028-multi-head-attention.md) | A | 027 | Todo |
| 029 | [LayerNorm](029-layernorm.md) | A | 017 | Todo |
| 030 | [Feed-forward network](030-feed-forward.md) | A | 024 | Todo |
| 031 | [Transformer block and the full model](031-transformer-block-and-model.md) | A | 025, 028–030 | Todo |
| 032 | [Gradient-check the whole model](032-full-model-gradient-check.md) | A | 031 | Todo |
| 033 | [Training loop and the overfit test](033-transformer-training-overfit.md) | A | 021, 032 | Todo |
| 034 | [Adam optimiser](034-adam-optimiser.md) | A | 033 | Todo |
| 035 | [Train and beat the bigram](035-train-and-beat-bigram.md) | A | 034 | Todo |
| 036 | [Ablations](036-ablations.md) | A | 035 | Todo |
| 037 | [Save and reload a checkpoint](037-checkpoint-save-load.md) | A | 035 | Todo |
| 038 | [Generate from a prompt (CLI)](038-generation-cli.md) | A | 023, 037 | Todo |
| 039 | [Run folders and reproducibility](039-runs-and-reproducibility.md) | A | 037 | Todo |
| 040 | [Create repo B and its PyTorch environment](040-pytorch-environment.md) | B | 039, 054 | Todo |
| 041 | [The Transformer in PyTorch](041-pytorch-model.md) | B | 040 | Todo |
| 042 | [Load a repo A checkpoint into PyTorch](042-weight-transfer.md) | B | 041, 054 | Todo |
| 043 | [The bridge test](043-bridge-test.md) | B | 042, 055, 056 | Todo |
| 044 | [Concept map: what PyTorch does for you](044-concept-map.md) | B | 043 | Todo |
| 045 | [Data Spec for the real corpus](045-data-spec.md) | A | 002 | Todo |
| 046 | [Collect and prepare the real corpus](046-collect-and-prepare-corpus.md) | A | 008, 045 | Todo |
| 047 | [Binary token files and fast batches](047-binary-token-files.md) | B | 046 | Todo |
| 048 | [The training loop at scale](048-scaled-training-loop.md) | B | 043, 047 | Todo |
| 049 | [Evaluation beyond a single loss number](049-evaluation.md) | B | 048 | Todo |
| 050 | [Compare experiments](050-experiment-comparison.md) | B | 049 | Todo |
| 051 | [Experiments on the real corpus](051-real-corpus-experiments.md) | B | 050 | Todo |
| 052 | [Explain the whole pipeline](052-pipeline-explainer.md) | A (docs) | 051 | Todo |
| 053 | [Limitations and the v0.2 handoff](053-limitations-and-handoff.md) | A (docs) | 052 | Todo |
| 054 | [Cross-repo file contracts](054-cross-repo-contracts.md) | A (docs) | 011, 037, 039 | Todo |
| 055 | [Export reference outputs from repo A](055-reference-output-export.md) | A | 037, 054 | Todo |
| 056 | [Tokenizer reader in repo B + contract test](056-tokenizer-contract-reader.md) | B | 040, 054 | Todo |
| 057 | [Benchmark protocol](057-benchmark-protocol.md) | A (docs) | 054 | Todo |
| 058 | [Benchmark repo A vs repo B](058-benchmark-a-vs-b.md) | both | 043, 057 | Todo |

## Parallel tracks

You don't have to go strictly in order:
- **012** (derivatives on paper) and **026** (attention on paper) can be done at any time. They're good for days away from the laptop.
- **045** (Data Spec) should start early. Finding licensed data takes calendar time, not coding time.
- **M1** (data and tokenizer) and **M2** (autograd) are independent until task 020.
