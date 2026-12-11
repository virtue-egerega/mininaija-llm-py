# MiniNaijaLM — PRD v0.1: Build a Language Model by Hand

| | |
|---|---|
| **Status** | Draft for discussion |
| **Date** | 2026-12-09 |
| **Supersedes** | MiniNaijaLM PRD v0.1 (original) |
| **Repository** | `miniNaija-llm` |
| **Hardware** | Dell i5-1335U, 40 GB RAM, Intel Iris Xe (treated as CPU-only) |

---

## 1. Summary

MiniNaijaLM v0.1 builds a small GPT-style language model **twice**:

- **Stage A — Pure Python.** Standard library only. Every number, every gradient, every weight update written by hand, including a small automatic-differentiation engine. The model is tiny and slow, on purpose: the point is to see every part.
- **Stage B — PyTorch.** The same architecture rebuilt in PyTorch, verified against Stage A, then trained on the real Nigerian English / Pidgin corpus at a useful size.

Stage A gives understanding. Stage B gives scale. Stage B is not allowed to start until Stage A trains successfully, so PyTorch never becomes a black box.

## 2. Why

The goal of v0.1 is **understanding, not output quality**. The developer must be able to explain, and has personally implemented, the full path from raw text to generated text.

MiniNaijaLM is not trying to compete with foundation models. It is an engineering and research foundation for understanding language models, building African-context datasets, and eventually finding commercially useful applications.

## 3. What we are building

We are building a **pipeline**. A *model* is what the pipeline produces.

```
raw text → [clean] → [tokenize] → [train] → weights → [inference] → generated text
```

| Component | What it is |
|---|---|
| **Data** | Licensed text, with provenance recorded |
| **Tokenizer** | Reversible map: text ↔ integer ids |
| **Model definition** | The Transformer architecture: the shape of the network. Creates the weights as small random numbers. |
| **Training algorithm** | Loss function + backpropagation + optimiser. Turns random weights into useful ones. |
| **Weights** | The learned numbers. The output of training. |
| **Inference** | Load the weights, predict the next token, sample, repeat |

**Model = architecture + trained weights.** A trained model is always distributed as a bundle of three things that must stay together:

1. **config**: which shape of model
2. **tokenizer**: which id means which character
3. **weights**: the learned numbers

## 4. Approach: two stages

### Stage A — Pure Python ("see every part")

- **Allowed:** the Python standard library (`math`, `random`, `json`, …).
- **Not allowed:** NumPy, PyTorch, or any other third-party package.
- **Autograd:** a *scalar* engine. Every number is an object that remembers how it was computed. Only the derivatives of a handful of primitive operations are written by hand (`+`, `×`, `exp`, `log`, `pow`, `relu`). The chain rule assembles the gradients of everything else: attention, LayerNorm, cross-entropy.
- **Why scalar:** the computation graph is fully visible. You can print the gradient of any single weight and trace exactly where it came from. It's the same idea PyTorch's autograd uses, minus the speed optimisations.
- **Cost:** pure Python handles one number at a time. Models stay at roughly 5–10 thousand weights, and training takes minutes to about an hour.

### Stage B — PyTorch ("now make it real")

- **Allowed:** PyTorch, NumPy, Matplotlib.
- The developer still writes the Transformer, the loss, the training loop and the sampling code. PyTorch provides tensors, autograd and optimisers, all of which already exist in hand-built form from Stage A.
- **Bridge test:** load the same weights into the Stage A and Stage B models. They must produce the same outputs and the same gradients. This proves both implementations are correct, and that "PyTorch" is the same thing you built.
- **Scale:** models of 1–10 million weights, trained on the real corpus.

### Shared by both stages

The data preparation and the tokenizer are written once, in pure Python, and used by both stages.

## 5. Learning outcomes (testable)

Each outcome is "done" when the developer can explain it without notes **and** has implemented it.

| # | Outcome | Verified by |
|---|---|---|
| L1 | Why text must become integers, and the trade-offs of character vs subword tokens | Tokenizer + written explanation |
| L2 | What an embedding is, and why a token id carries no meaning on its own | Explain; inspect learned embeddings |
| L3 | What a derivative and a gradient are, and how the chain rule gives backpropagation | Autograd engine passes gradient checks |
| L4 | Why cross-entropy is the loss, and predicting the step-0 loss before training (≈ ln V) | Prediction matches measured loss |
| L5 | Self-attention: queries, keys, values, scaling by √d, softmax, causal mask, multiple heads | Work a 3-token example by hand on paper |
| L6 | Why residual connections, LayerNorm and the feed-forward network exist | Ablation: remove each and observe |
| L7 | What the optimiser does (SGD, then Adam) and what the learning rate controls | Implement both; compare curves |
| L8 | Training vs validation loss, overfitting, and why a held-out set matters | Overfit deliberately; read the curves |
| L9 | How generation works: temperature, top-k, greedy decoding | Generate at several settings |
| L10 | What PyTorch does for you, mapped one-to-one onto the Stage A code | Bridge test passes |

## 6. Scope

**In scope**
- Data collection, licensing records, cleaning, deduplication, train/validation split
- Character-level tokenizer
- Stage A: scalar autograd engine, Transformer, SGD and Adam, training loop, checkpoints, generation
- Stage B: PyTorch Transformer, bridge test, training on the real corpus, experiment comparison
- Learning notes and an experiment log

**Out of scope**
- Subword tokenisation (v0.3)
- Fine-tuning existing open-weight models (v0.4)
- APIs, web or mobile apps, hosting
- Speech, multimodal, distributed training
- GPU training

## 7. Functional requirements

### Shared

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Read raw text only from sources listed in a manifest with a licence and origin | Must |
| FR-02 | Normalise text, remove duplicates, filter low-quality lines, record what was dropped and why | Must |
| FR-03 | Produce a reproducible (seeded) train/validation split | Must |
| FR-04 | Character tokenizer: build vocabulary from **training data only**, encode, decode, save, load | Must |
| FR-05 | Encode → decode returns the original text | Must |

### Stage A — Pure Python

| ID | Requirement | Priority |
|---|---|---|
| FR-A1 | Scalar autograd engine supporting `+ − × ÷ pow exp log relu` and backward through the graph | Must |
| FR-A2 | Gradient check: hand-computed gradients match numerical estimates (finite differences) for every operation and for the full model | Must |
| FR-A3 | Bigram baseline model trained with the engine (the simplest possible language model) | Must |
| FR-A4 | Transformer: token + position embeddings, causal multi-head self-attention, LayerNorm, feed-forward network, residual connections, output layer | Must |
| FR-A5 | Cross-entropy loss over next-token predictions | Must |
| FR-A6 | Optimisers: SGD first, then Adam | Must |
| FR-A7 | Training loop that records training and validation loss | Must |
| FR-A8 | Save and reload weights (JSON) with the config and tokenizer | Must |
| FR-A9 | Generate text from a prompt with temperature and top-k | Must |
| FR-A10 | Print the attention weights for a given input | Should |

### Stage B — PyTorch

| ID | Requirement | Priority |
|---|---|---|
| FR-B1 | Same architecture as Stage A, written by the developer (no ready-made Transformer layers) | Must |
| FR-B2 | Bridge test: identical weights → identical outputs and gradients as Stage A, within numerical tolerance | Must |
| FR-B3 | Weights stored in fast binary files so large corpora don't need to fit in memory | Should |
| FR-B4 | Train on the real corpus; record metrics; save checkpoints that can resume training | Must |
| FR-B5 | Learning-rate warmup and decay; gradient clipping | Should |
| FR-B6 | Compare experiments across configurations (table + loss curves) | Should |
| FR-B7 | Simple command-line interface for generation | Should |

## 8. Technical requirements

| | Stage A | Stage B |
|---|---|---|
| Language | Python 3.12 | Python 3.12 |
| Dependencies | Standard library only | PyTorch (CPU), NumPy, Matplotlib |
| Target model size | ~5–10k weights | 1–10M weights |
| Context length | 8–16 characters | 64–256 characters |
| Training time per run | ≤ 1 hour | ≤ 2 hours |
| Checkpoint format | JSON | PyTorch checkpoint |

**Initial architecture** (identical across stages so the bridge test is possible):
- decoder-only Transformer
- character-level tokens
- learned positional embeddings
- pre-LayerNorm blocks
- ReLU in the feed-forward layer (simplest derivative; GELU is a Stage B experiment)

## 9. Data requirements

- **Every source** is recorded in a manifest: id, file, language (`pcm` / `en-NG` / `mixed`), licence, origin URL, date collected.
- **Licences are checked before collection, not after.** Some well-known African-language corpora have been withdrawn over copyright, so being "on the internet" or "used in a paper" is not proof of permission.
- **Personal data:** avoid social-media text that identifies individuals.
- **Stage A data:** a small sample, roughly 10–50 KB. Text written by the developer is acceptable.
- **Stage B data target:** at least 1 MB of cleaned text (to be confirmed in the Data Spec).
- The corpus is experimental and must never be presented as representative of Nigerian language use.

A separate **Data Spec** will define candidate sources, the licence review process, and the cleaning rules.

## 10. Evaluation and sanity checks

Loss going down is not enough: a broken model can still show a falling loss.

| Check | Expectation |
|---|---|
| Step-0 loss | ≈ ln(vocab size), e.g. ≈ 4.38 for 80 characters |
| Gradient check | Analytic vs numerical gradient: relative error < 1e-6 |
| Overfit one batch | Loss approaches 0 on a single small batch |
| Baseline | Transformer validation loss < bigram validation loss |
| Per-language loss | Validation loss reported separately for `pcm` and `en-NG` |
| Fixed prompts | The same prompt set is sampled every run and saved, for comparison across versions |
| Bridge test | Stage A and Stage B agree (FR-B2) |

## 11. Reproducibility and records

- Every run writes its own folder containing:
  - the full config
  - the random seed
  - the tokenizer
  - the training and validation loss history
  - checkpoints
  - generated samples
- An experiment log in `docs/` records each run's question, setup, result and conclusion.
- Datasets and weights are **not** stored in git. Git stores the code and configs that produce them.

## 12. Repository structure

Two repositories, one per stage, so the implementations can be compared fairly (ADR 0010). They share **files, never code**: every file passed between them follows a written contract in `docs/contracts.md`. Names and the docs' home are open decision OD-11.

```
miniNiaja/
├── miniNaija-handmade/         Repo A: Stage A, standard library only
│   ├── docs/                   programme docs: PRD, ADRs, tasks, contracts (see OD-11)
│   ├── data/sources.json       manifest: origin + licence per raw file
│   ├── mininaija_handmade/     matching django setup
│   │   ├── data/               cleaning, dedup, split → writes the shared corpus
│   │   ├── tokenizer/          text ↔ ids → writes tokenizer.json
│   │   ├── engine/             scalar autograd (Value)
│   │   ├── model/              Transformer built from Values
│   │   ├── training/           loss, optimisers, loop, checkpoints, reference export
│   │   └── inference/          load bundle, generate
│   ├── configs/  runs/  tests/
│
├── miniNaija-torch/            Repo B: Stage B, PyTorch
│   ├── src/mininaija_torch/
│   │   ├── contracts/          readers for the shared files (tokenizer, checkpoint, reference)
│   │   ├── model/              Transformer in PyTorch
│   │   ├── training/
│   │   └── inference/
│   ├── configs/  runs/  tests/ (contract tests, bridge test)
│
└── shared-data/                not a repo, not in git
    ├── raw/                    as collected (backed up, OD-09)
    ├── processed/              corpus written by repo A
    └── tokenizers/char/        tokenizer.json written by repo A
```

**Dependency rules:**
- Neither repository imports the other. They meet only at contract files.
- Within each repo: `model` depends on nothing else; inference depends on the model and tokenizer, **never** on training.
- Repo B never processes raw text. It consumes the corpus and tokenizer exactly as repo A wrote them.
- Both repos write metrics in the same format, so a single benchmark report can compare them.

## 13. Milestones

| # | Milestone | Done when |
|---|---|---|
| M0 | Setup and documents | Environment works; PRD, Data Spec and learning plan agreed |
| M1 | Data + tokenizer | Sample corpus cleaned and split; tokenizer round-trips |
| M2 | Autograd engine | All primitive operations pass gradient checks; a tiny neuron learns |
| M3 | Bigram baseline | Trained in pure Python; step-0 loss ≈ ln V; produces samples |
| M4 | Single-head attention | Works on a toy example; attention weights printed and understood |
| M5 | Full Transformer (Stage A) | Multi-head blocks train; beats the bigram baseline; overfit test passes |
| M6 | Checkpoints + generation (Stage A) | Save → reload → identical outputs; generation from a prompt |
| M7 | PyTorch port + bridge test | Stage B matches Stage A exactly |
| M8 | Real corpus training | Stage B trained on the real corpus; experiments compared |
| M9 | Write-up | Pipeline explained end to end; limitations documented |

## 14. Success criteria

v0.1 is complete when:
1. The Stage A Transformer trains in pure Python and beats the bigram baseline.
2. All gradient checks pass.
3. The bridge test passes.
4. The Stage B model trains on the real corpus, with recorded training and validation loss.
5. Saved checkpoints reload, and text is generated from a supplied prompt.
6. Learning outcomes L1–L10 are met.
7. Experiments and limitations are documented.

Coherent or commercially useful text is **not** a requirement.

## 15. Risks

| Risk | Mitigation |
|---|---|
| Pure Python is too slow to train | Keep Stage A tiny; it exists for understanding, not results |
| Gradient bugs that look like "the model isn't learning" | Gradient checks are mandatory before any training |
| Not enough licensed Pidgin text | Data Spec early; start with the sample corpus; treat data as a v0.2 focus |
| Stage A drags on | Milestones are time-boxed; review progress after each one |
| Copying reference code instead of understanding it | References may be read, but code is written from understanding, then compared |

## 16. Open questions

> Tracked in detail in [`open-decisions.md`](open-decisions.md). Delivery is broken into tasks in [`tasks/`](tasks/README.md); accepted shortcuts are in [`tech-debt.md`](tech-debt.md).

1. Weight tying (sharing the input embedding and output layer): include in v0.1 or keep as an experiment?
2. Stage B dataset size target: is 1 MB realistic for licensed Pidgin text?
3. Time budget: how many hours per week, and target dates per milestone?
4. Stage A training data: write our own sample, or use a licensed source from the start?

## 17. Decision log

> Each decision has a full record in [`adr/`](adr/README.md).

| # | Decision | Reason |
|---|---|---|
| D1 | Two repositories, one per stage, connected only by file contracts (ADR 0010, supersedes 0001) | Fair, independent performance comparison |
| D2 | Build in pure Python first, then PyTorch | See every part first; PyTorch then becomes "what I built, made fast" |
| D3 | Stage A uses a scalar autograd engine | Makes the computation graph and chain rule fully visible |
| D4 | Character-level tokens in v0.1 | Simplest possible; subwords are v0.3 |
| D5 | CPU-only | PyTorch can't realistically use Iris Xe |
| D6 | Data and weights stay out of git | Size; licences may forbid redistribution |
| D7 | Same architecture in both stages | Enables the bridge test |

## 18. Roadmap

| Version | Focus |
|---|---|
| **0.1** | **Tiny Transformer by hand (pure Python), then PyTorch** |
| 0.2 | Improved Nigerian English / Pidgin dataset |
| 0.3 | Subword tokenisation (BPE, written by hand) and optimisation |
| 0.4 | Fine-tuning an existing open-weight model |
| 0.5 | African language evaluation and benchmarking |
| 0.6 | Speech AI experiments |
| 1.0 | Possible domain-specific product / API (its own repository) |

**Note on the fork at 0.4:** versions 0.1–0.3 train our own model from scratch. Version 0.4 adapts someone else's much larger model. Our from-scratch weights won't carry forward to that path. What does carry forward:
- the dataset and its licence records
- the evaluation set and fixed prompts
- the experiment discipline
- the understanding

Those are the real long-term assets of v0.1.
