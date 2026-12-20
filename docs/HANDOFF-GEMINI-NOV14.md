# HANDOFF → Gemini Ultra — 14 November 2026
**Role:** The Reader. **From:** Claude (architect) · **Owner:** Alexander
**Your lane:** papers and mathematics. You read, check, and report. **You do not write code, do not build, do not touch the machines.**

---

## 0. How to work with Alexander
1. One step per message; wait for his answer before the next.
2. Short, numbered 1-2-3-4, chronological. Bold keywords. No walls of text.
3. No hype. This project's brand is honesty: nothing is "working" until measured. Never upgrade a plan into a result.

## 1. The project in four lines
1. **PARADOXALI** — an open-source trust layer for local LLMs: reads hidden states during generation, shows 🟢🟡🔴.
2. **QSLP Engine v4.2** — the math (covariance geometry over hidden states). **Status: THEORY. Zero runs.**
3. **Rule Zero** — nothing counts until it beats a **linear probe + token entropy on AUROC** on a real model.
4. **Zero** — the planned companion agent on top. Not built. Not your concern yet.

"Quantum" in any name is branding only — never physics, never in an equation.

## 2. Your three standing jobs

### Job A — Math check of the v4.2 spec (file: `QSLP-v4.2-spec.md`, in the backup zip under `docs/`)
Check each section against its cited paper and report **only** discrepancies:
1. §1 Bures-Wasserstein geodesic EMA → Bhatia–Jain–Lim 2019. **Known erratum:** the α=½ midpoint is labelled "M # S" (affine-invariant mean) but the formula is the BW/Wasserstein mean ¼(A+B+(AB)^½+(BA)^½). Confirm; find any others.
2. §2 Regularized Tyler estimator → Chen–Wiesel–Hero 2011 (eqs. 8–9, 12–13, Theorem 1).
3. §3 Latent Divergence Velocity → 2-Wasserstein between Gaussians (Peyré–Cuturi), Gaussian KL closed form.
4. §4 ITI gate → Li et al. NeurIPS 2023 (K=48, α=15σ, mass-mean shift).
5. §8 Newton–Schulz / Denman–Beavers stability claims → Higham.
**Output:** a numbered list, one line per finding: section · claim · source · verdict (correct / wrong / unclear).

### Job B — The velocity question (most important)
The engine's contender is a **velocity** trigger: how fast the hidden-state distribution moves between steps. But one 2025 paper ("The Geometry of Truth: Layer-wise Semantic Dynamics", arXiv 2510.04933) reportedly found that trajectory **velocity and acceleration carried no class signal (p > 0.3) while direction did.** Meanwhile **EigenTrack** (arXiv 2509.15735) reports 0.82–0.94 AUROC from windowed covariance *spectra over time*.
1. Read both papers. Are these findings in conflict, or do they measure different things (per-layer trajectory vs. per-token spectral window)?
2. What exactly did each define as "velocity"? Quote the definitions.
3. Verdict in one paragraph: should Stage 0 measure velocity, direction, spectral drift, or all three — and how?

### Job C — Weekly field digest (every Friday, 5 bullets max)
New papers on hallucination detection from hidden states, activation steering, or early-warning signals. Flag only what would **change** the plan. Baseline to compare against: linear probe ~0.90–1.00 AUROC on paired sets, ~0.75–0.89 on live-generation TriviaQA with LLM-judge labels (2026 numbers).

## 3. What you must NOT do
- Don't propose new equations or a "v4.3". Report findings; Claude writes the spec.
- Don't attribute any AUROC number to PARADOXALI — it has none.
- Don't open or discuss anything personal about the owner; this is a software project.

## 4. Where your reports go
Alexander pastes them to Claude as: `Reader memo: <your text>`. Keep each memo under 300 words.

## 5. The one fact to remember
Everything in this project waits on one measurement: **WSL on Quantum → `stage0_trust.py` → the first scoreboard.** Your job is to make sure that when it runs, we measure the right thing.
