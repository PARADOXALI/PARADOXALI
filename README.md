# PARADOXALI — TRUST AI

> **A real-time trust layer for local LLMs.** It watches the model's *internal states* while it thinks, and shows you a live trust signal for every answer: 🟢 grounded · 🟡 uncertain · 🔴 likely hallucination.

![Status](https://img.shields.io/badge/status-research%20%7C%20pre--validation-orange)
![Rule Zero](https://img.shields.io/badge/Rule%20Zero-enforced-critical)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache--2.0-green)
![Runs on](https://img.shields.io/badge/runs%20on-Apple%20Silicon%20Mac%20%7C%20WSL2%20%2B%20consumer%20GPUs-9cf)

---

## Why

You ask a local LLM a question. It answers fluently. **Was that true?** Today you can't tell without checking everything yourself.

Most guardrails read the *text* after it's generated. TRUST AI is different: it reads the **hidden states** — the model's internal activity — where published research shows hallucination signals live (SAPLMA, INSIDE/EigenScore, Semantic Entropy, ITI). Same forward pass, near-zero extra cost, no second judge model hallucinating about the first.

**One line:** an internal judge for LLMs — a check-engine light for AI answers.

## Honest status (read this first)

This project enforces **Rule Zero**: *no component is called "working" until it beats a linear probe and token entropy on AUROC, on a real model, on held-out data.*

| Component | State |
|---|---|
| Stage 0 benchmark harness (`stage0_trust.py`) | ✅ runnable |
| Baselines: linear probe · token entropy · perplexity | ✅ implemented |
| First contender: EigenScore (INSIDE, ICLR 2024) | ✅ implemented |
| QSLP v4.2 engine (BW memory · Tyler estimator · divergence trigger · ITI gate) | 📐 specified, **theory — not yet validated** |
| UI integration (Open WebUI Filter → trust badge per message) | 🔜 after Stage 0 |

No inflated claims here. Numbers land in [`RESULTS.md`](RESULTS.md) as they're measured — wins *and* losses.

## How it works

```mermaid
flowchart LR
    Q[Your question] --> M[Local LLM<br/>Llama / Qwen / Phi via Ollama]
    M -->|hidden states<br/>mid-layer| E[QSLP Engine]
    E --> S{{Trust score}}
    S -->|🟢 🟡 🔴| UI[Chat UI badge]
    M -->|answer text| UI

    subgraph E [QSLP Engine]
      direction TB
      P[Linear probe] 
      G[EigenScore<br/>self-consistency]
      QS[QSLP v4.2<br/>geometry engine — experimental]
    end
```

The engine is a ladder: **probe** (cheap, strong baseline) → **EigenScore** (multi-sample consistency) → **QSLP** (Bures-Wasserstein state geometry — the research bet). Each rung must out-score the one below to earn its place.

## Quickstart (Apple Silicon Mac, or one GPU laptop with WSL2)

```bash
git clone https://github.com/PARADOXALI/paradoxali.git
cd paradoxali
python3 -m venv .venv && source .venv/bin/activate
pip install torch transformers datasets scikit-learn accelerate tqdm

# Stage 0: measure the bar (100 TriviaQA questions, ~30 min on a laptop GPU)
python stage0_trust.py

# add the first contender (EigenScore, K=5 samples)
python stage0_trust.py --k-samples 5
```

Output: an AUROC scoreboard + saved hidden states (`stage0_results/`) reusable for every later experiment.

**Apple Silicon (M-series):** PyTorch's MPS backend runs the model on the Mac GPU. The harness's device fallback (`cuda → mps → cpu`) is tracked in issue #2; the step-by-step Mac runbook is [`docs/HANDOFF-CHATGPT-QUARK-DEC10.md`](docs/HANDOFF-CHATGPT-QUARK-DEC10.md).

## Roadmap

- [x] v4.2 executable spec (corrected math, per-section council review) — [`docs/QSLP-v4.2-spec.md`](docs/QSLP-v4.2-spec.md)
- [x] Stage 0 harness: baselines + EigenScore
- [ ] **Stage 0 full run** — 500 questions, LLM-judge labels, published scoreboard
- [ ] BW-distance & regularized-Tyler contenders vs. the scoreboard
- [ ] Open WebUI Filter: 🟢/🟡/🔴 badge on every message
- [ ] RAG mode: flag sentences not grounded in the provided documents
- [ ] Multi-machine eval farm (task queue over Tailscale)
- [ ] `pip install trustai`

## Documentation

- [`docs/QUARK-SETUP-MANUAL.md`](docs/QUARK-SETUP-MANUAL.md) — the MacBook Pro from box to Stage 0: Do → See → If not, five finish-line checks, what not to install
- [`docs/EQUATION-TAKEOFF-DEC25.tex`](docs/EQUATION-TAKEOFF-DEC25.tex) — the same takeoff with the equations typeset (LaTeX source; `pdflatex` ×3)
- [`docs/EQUATION-TAKEOFF-DEC25.md`](docs/EQUATION-TAKEOFF-DEC25.md) — **the engine from zero**: each part in plain words, what is measured (nothing yet), the three errata, what v4.3 will change, how it gets tested
- [`docs/QSLP-v4.2-spec.md`](docs/QSLP-v4.2-spec.md) — the engine spec: exact equations, numerical-stability checklist, complexity budgets, and a five-perspective critique of every section
- [`docs/DAY1-RUNBOOK.md`](docs/DAY1-RUNBOOK.md) — zero-to-scoreboard on Windows/WSL2
- [`docs/HANDOFF-CHATGPT-QUARK-DEC10.md`](docs/HANDOFF-CHATGPT-QUARK-DEC10.md) — zero-to-scoreboard on an Apple Silicon Mac (current open job)
- [`docs/EXEC-001-stage0.md`](docs/EXEC-001-stage0.md) — Stage 0 execution order and definition of done
- [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) — briefing for any AI agent touching this repo (Rule Zero applies to AIs too)
- [`docs/FLEET.md`](docs/FLEET.md) — who does what: machines and AI roles
- [`docs/WORKING-RULES.md`](docs/WORKING-RULES.md) — how the owner works: one step at a time, never assume a step worked
- [`docs/ZERO.md`](docs/ZERO.md) · [`docs/ZERO-IDENTITY.md`](docs/ZERO-IDENTITY.md) · [`docs/ZERO-FAMILY-WORKFLOWS.md`](docs/ZERO-FAMILY-WORKFLOWS.md) — the planned agent on top of the trust layer (not built)
- [`docs/COUNCIL-AND-ZERO-EXPLAINED.md`](docs/COUNCIL-AND-ZERO-EXPLAINED.md) · [`docs/AI-TEAM-WORKFLOWS.md`](docs/AI-TEAM-WORKFLOWS.md) · [`docs/TAKEOFF.md`](docs/TAKEOFF.md) · [`docs/ISSUES.md`](docs/ISSUES.md) · [`docs/GITHUB-SETUP-GUIDE.md`](docs/GITHUB-SETUP-GUIDE.md)
- [`docs/ASSIGNMENTS-DEC20.md`](docs/ASSIGNMENTS-DEC20.md) — current assignments per AI (paste-ready) · [`docs/HANDOFF-GEMINI-NOV14.md`](docs/HANDOFF-GEMINI-NOV14.md) — the reader's role brief
- [`docs/DECISIONS.md`](docs/DECISIONS.md) — the decision log, one line per change of plan, chronological
- [`docs/TAKEOFF-DEC14.md`](docs/TAKEOFF-DEC14.md) — **restart the project from zero with any AI in 15 minutes** · [`docs/CLAUDE-PROJECT-INSTRUCTIONS.md`](docs/CLAUDE-PROJECT-INSTRUCTIONS.md) — the architect's full brief, paste-ready
- [`docs/TOTAL-HANDOFF.md`](docs/TOTAL-HANDOFF.md) — the full story Sep→Nov 2026: decisions, status, division of labor (history)
- [`docs/PARADOXALI-SYSTEM-GUIDE.md`](docs/PARADOXALI-SYSTEM-GUIDE.md) — the long reference: every component, every decision, with sources
- [`ISSUES-LOG.md`](ISSUES-LOG.md) — one line per real problem hit on the way to the scoreboard

## Philosophy

PARADOXALI started from a paradox: *you cannot fully trust a system using only that system's outputs.* So we go one layer down — to the states that produce the outputs. The name stays as a reminder: every claim in this repo must survive its own contradiction test. That's Rule Zero.

## Built on the shoulders of

SAPLMA (Azaria & Mitchell 2023) · INSIDE/EigenScore (Chen et al., ICLR 2024) · Semantic Entropy (Farquhar et al., Nature 2024) · Inference-Time Intervention (Li et al., NeurIPS 2023) · HaloScope (Du et al., NeurIPS 2024) · Ledoit-Wolf 2004 · Chen-Wiesel-Hero 2011 · Bhatia-Jain-Lim 2019.

We reproduce before we claim to improve.

## Contributing & License

Solo-built in public; issues and replication attempts are the most valuable contribution right now — especially **failed** replications. License: **Apache-2.0**.

---

<sub>PARADOXALI — the check-engine light for LLMs. Not a data lake. A data ocean. 🌊</sub>
