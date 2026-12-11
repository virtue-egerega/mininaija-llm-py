# Open Decisions

Decisions we know we must make but haven't yet. Each one has a deadline: the task that can't proceed without it. When a decision is made, record it as an ADR in [`adr/`](adr/README.md) and mark it **Resolved → ADR NNNN** here.

| ID | Question | Needed by | Status |
|---|---|---|---|
| OD-01 | Weight tying in v0.1? | Task 031 | Open |
| OD-02 | Stage B corpus size target | Task 045 | Open |
| OD-03 | Time budget and milestone dates | Task 001 | Open |
| OD-04 | Stage A sample corpus: self-written or licensed source? | Task 003 | Open |
| OD-05 | Python environment tool: `venv` or `uv` | Task 001 | **Resolved → [ADR 0011](adr/0011-uv-for-environments.md)** |
| OD-06 | Licence for the project's own code and docs | Before publishing anything | Open |
| OD-07 | Stage A model configuration (exact sizes) | Task 031 | Open |
| OD-08 | Checkpoint format and parameter naming | Task 037 | Open |
| OD-09 | Where raw data is backed up | Task 003 | Open |
| OD-10 | Hosting for the repositories (GitHub private, other, none) | Any time | Open |
| OD-11 | Repository names, and where programme docs live | Task 001 | Open |

---

### OD-01 — Weight tying in v0.1?
**Question:** Should the output layer reuse the token-embedding matrix?

**For:**
- Fewer parameters.
- Usually better results.
- Teaches how gradients **accumulate** when one weight is used twice, a key autograd idea.

**Against:**
- One more thing to reason about in Stage A.
- Changes the parameter count.

**Leaning:** include it, but only after the untied version works, as a recorded experiment.

### OD-02 — Stage B corpus size target
**Question:** How much cleaned, licensed text is the minimum for Stage B?

**Context:**
- 1 MB of text ≈ 1 million characters ≈ roughly 200,000 words.
- Small classic char-level experiments use about this much.
- Licensed Nigerian Pidgin text may be hard to find at this size.

**Depends on:** the Data Spec (task 045).

### OD-03 — Time budget
**Question:** How many hours per week, and a target date per milestone?

**Why it matters:** it decides when to time-box Stage A instead of polishing it.

### OD-04 — Stage A sample corpus
**Question:** Write our own Nigerian English / Pidgin sample text (licence: our own work), or start from a licensed public source?

**Leaning:** self-written. That way the licence is clear and work isn't blocked on data collection.

### OD-05 — Python environment tool  ✅ Resolved: `uv` (ADR 0011)
**Options:**
- `python -m venv`: standard library, consistent with Stage A purity.
- `uv`: already installed, faster, and handles the PyTorch CPU-wheel source neatly in Stage B.

### OD-06 — Project licence
**Question:** Open source (MIT / Apache-2.0) or private?

Does not block learning; does block publishing.

### OD-07 — Stage A model configuration
**Question:** Exact vocabulary cap, embedding size, heads, layers and context length.

**Starting point:** about 16 embedding dimensions, 2 heads, 1–2 layers, a context of 8–16 characters.

**Decided by:** measuring the time per training step in task 031, then picking a config that trains within the 1-hour budget.

### OD-08 — Checkpoint format and parameter naming
**Question:** How weights are named and laid out in the Stage A JSON checkpoint.

Must also suit copying the weights into PyTorch (task 042), so it's decided with ADR 0007 in mind.

### OD-09 — Raw data backup
Raw data is not in git (ADR 0006). Where is the backup copy kept?

### OD-10 — Repository hosting
Local only, or a private remote? Affects backup and future collaboration only.

### OD-11 — Repository names and the home of programme docs
**Context:** ADR 0010 splits the work into two repos. Programme-level docs (PRD, ADRs, open decisions, tech debt, tasks, contracts) apply to both, so they need a single home.

**Options for the docs:**
- **Repo A (proposed):** it's where the work starts, and it owns the data pipeline.
- **A small third `miniNaija-docs` repo:** neutral home, but one more repo.
- **The parent folder `miniNiaja/`:** not versioned unless it becomes a repo itself.

**Names:**
- Proposed: `miniNaija-handmade` (A) and `miniNaija-torch` (B).
- The current `miniNaija-llm` folder holding these docs would be renamed to repo A's name.
- The empty `miniNaija-backend` folder can be removed.
