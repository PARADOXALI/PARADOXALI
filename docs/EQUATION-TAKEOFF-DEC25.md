# EQUATION TAKEOFF — the QSLP engine from zero
**Date:** 25 December 2026 · **Written by:** Claude (architect) · **Owner:** Alexander (@PARADOXALI)
**Purpose:** everything anyone — human or AI — needs to pick up the math of PARADOXALI with no other context: what the equation is, what each part does in plain words, what is measured (nothing yet), what is wrong with it (three errata), what v4.3 will change, and how it gets tested. The full formulas live in [`QSLP-v4.2-spec.md`](QSLP-v4.2-spec.md); this file is the map.
**Status line, always first:** **THEORY. Zero runs.** v4.2 is the current and final-before-data version. "Quantum" is branding only — it appears in no equation.

---

## 0. The equation in one breath

QSLP watches a language model's **hidden states** while it writes, and raises a flag when the geometry of those states says *"this answer is drifting away from what the model actually knows."* Four parts, in order:

| # | Part | One line | Formula (core) |
|---|---|---|---|
| 1 | **Memory** | a running "shape" of recent hidden states, updated along the curved geometry of covariance matrices | `M_{t+1} = ((1−α)I + αT) M_t ((1−α)I + αT)`, `T = M^{−½}(M^{½} S M^{½})^{½} M^{−½}` |
| 2 | **Estimator** | a robust way to compute that shape so a few wild tokens can't hijack it | regularized Tyler: `C_{k+1} ∝ (1−ρ)(p/n) Σ s_i s_iᵀ / (s_iᵀ C_k^{−1} s_i) + ρI`, trace-normalized |
| 3 | **Trigger** | fire when the state distribution moves *fast* between steps | `W₂²(N_{t−1}, N_t) = ‖μ_{t−1} − μ_t‖² + tr(M_{t−1} + M_t − 2(M_{t−1}^{½} M_t M_{t−1}^{½})^{½})`, fire at `μ_V + 3σ_V` (or a conformal quantile) |
| 4 | **Gate** | when fired, nudge the model along a learned "truthful" direction | ITI: `z_h ← z_h + α·σ_h·θ_h` on top-K heads, `θ` = mass-mean shift, K≈48, α≈15σ |

**The law above the equation — Rule Zero:** none of this is "working" until it beats two dumb baselines — a **linear probe** on mid-layer last-token hidden states and **token entropy** — on **AUROC**, on a real model, on held-out data. Until then every line here is theory.

---

## 1. Each part in plain words

### 1 — Memory (Bures-Wasserstein geodesic EMA) — spec §1
- **What it stores:** a covariance matrix `M` = the *shape* of the cloud of recent hidden states (which directions they spread in, how much).
- **Why curved:** covariance matrices live on a curved surface (the SPD manifold). Averaging them in a straight line passes through shapes that aren't valid covariances. The BW geodesic step stays on the surface — the memory is always a real covariance.
- **Inputs → outputs:** batch covariance `S` (after shrinkage) + old memory `M_t` → new memory `M_{t+1}`. Also keep a plain EMA of the mean `μ_t`.
- **Known weakness (council):** every step needs a matrix square root; a near-singular `S` turns the root into noise. **Shrinkage first is not optional.**
- **At risk:** the Nov 2026 field review marked §1–§2 as "test once, cut if it loses" — a plain probe may make the memory unnecessary.

### 2 — Estimator (regularized Tyler) — spec §2
- **What it does:** computes the shape from *directions* of the samples (each sample normalized to the unit sphere), so outliers with huge norms don't dominate.
- **Why:** hidden-state activations are heavy-tailed. Plain covariance over-weights the outliers.
- **Guarantee:** for any `0<ρ<1` the fixed-point iteration converges to a unique answer (Chen–Wiesel–Hero 2011, Thm 1). The shrinkage `ρ̂` has a closed-form plug-in (their Eq. 13).
- **Known weakness:** assumes elliptical data. If activations are multi-modal, Tyler gives a wrong "center" shape — quietly.

### 3 — Trigger (latent divergence velocity + mean drift) — spec §3 — **the contender**
- **What it does:** measures how far the state distribution moved from step `t−1` to `t`, as a full 2-Wasserstein distance between Gaussians (mean term + covariance term). A sudden jump = flag.
- **Why the mean term (v4.2 change):** the v4.1 covariance-only version was blind to a cloud that moves without changing shape. A hallucination can do exactly that.
- **Threshold:** 3σ over a 50-step window, or — better — a **split-conformal quantile** with a finite-sample false-alarm guarantee (§7.2). Cheap alternative: the closed-form Gaussian KL rate.
- **Known weakness:** 3σ assumes stationary, roughly Gaussian velocities; bursty generation breaks that.
- **The open question the field raised (Nov–Dec 2026):** one 2025 paper found trajectory *velocity* carried no class signal while *direction* did; Aug 2026 work found **temporal curvature** (direction consistency) and **variance slope** (trend of the covariance trace) separate right from wrong. So Stage 0/1 must measure velocity **and** direction, curvature, variance slope — and let the data decide. Velocity is the contender, not the winner.

### 4 — Gate (ITI-style intervention) — spec §4
- **What it does:** once the trigger fires, add a small push along a learned "truthful" direction to the top-K attention heads, every generated token.
- **Where the direction comes from:** mean of truthful activations minus mean of false activations (mass-mean shift), per head; heads ranked by a per-head logistic probe.
- **Known cost (documented in the ITI paper):** truthfulness trades against helpfulness; too much α makes the model evasive. Tune against a helpfulness metric, not truthfulness alone.
- **Order of business:** the gate is **Phase 2**. Nothing steers until detection is measured.

### 5 — Scale rules — spec §5
Mid layers only (middle third; `int(L/2)` for EigenScore) · Oja streaming PCA for a top-k subspace instead of the full `d×d` · the **K×K Gram trick** for multi-sample scores (`O(K²d + K³)` instead of `O(d³)`) · Ledoit-Wolf whenever a full covariance is needed. Rule of thumb: nothing `O(d³)` per token; pay it only at trigger checkpoints.

### 6 — Numerical stability — spec §8
float64 for all covariance math (on Apple Silicon this runs on CPU — fine for Stage 0) · symmetrize after every op · eigenvalue clipping · normalize before Newton-Schulz · condition-number monitor (κ small → coupled Newton-Schulz; κ ≳ 50 → coupled Denman-Beavers; worse → Log-Euclidean) · never an explicit inverse (Cholesky, `slogdet`) · shrinkage before any square root.

### 7 — Optional modules with verdicts — spec §7
INCLUDE: Semantic Entropy Probes (cheap single-pass score, strong OOD) · split-conformal abstention · MMD two-sample test (nonparametric trigger) · **EigenScore/INSIDE** (the multi-sample companion; `E = (1/K) logdet(Σ + αI)`, K≈10, α=0.001, middle layer) · Lookback Lens (RAG only). OPTIONAL: HaloScope, NL-ITI/TruthX. EXCLUDE for now: SAE features.

---

## 2. What is measured vs. what is theory (25 Dec 2026)

| Thing | Status |
|---|---|
| Linear probe baseline (5-fold logistic regression on mid-layer last-token states) | implemented in `stage0_trust.py`, **not yet run** |
| Token entropy + NLL baselines | implemented, not yet run |
| EigenScore contender (`--k-samples N`) | implemented, not yet run |
| §1 BW memory · §2 Tyler · §3 W₂ velocity · §4 ITI gate | **specified only — no code has run them on a real model** |
| Any AUROC number attributed to PARADOXALI | **none exists** |

The field's numbers (for scale, not for us): linear probe ≈ 0.90–1.00 AUROC on paired true/false sets, ≈ 0.75–0.89 on live-generation TriviaQA with LLM-judge labels; EigenScore 0.76–0.83 on LLaMA-7B QA sets; EigenTrack 0.82–0.94; observer probes 0.879–0.894 across six generators (Oct 2026). All benchmark- and model-specific. Re-measure everything.

---

## 3. The three known errata (fix in v4.3, not before)

1. **§1 label.** The α=½ midpoint is labelled "M # S" (the affine-invariant geometric mean). The formula written is the **Bures-Wasserstein mean** `¼(A+B+(AB)^½+(BA)^½)`. The math is right; the name is wrong. Relabel.
2. **Mid-layer index.** The harness and the spec disagree by one on which layer is "the middle" (`int(L/2)` vs. the block numbering). Pick one as canonical, fix the other, say so in both.
3. **Ollama exposes no hidden states.** The spec assumes the detector reads the generator's internals. Through Ollama that is impossible. Two routes: run the model through `transformers`/vLLM (Stage 0 does), **or** an **observer model** that reads the *text* with its own hidden states — validated by two Oct 2026 papers. Decision pending (council item B).

---

## 4. What v4.3 will be — and when

**When:** after scoreboard #1 exists. Not before. A spec rewritten without data is theory on theory; Rule Zero forbids it. (A *draft* on a branch, marked unvalidated, is allowed if the owner asks.)

**What it will contain:**
1. The three errata fixed.
2. **Observer-first architecture:** Zero ships as an observer ("after" mode); self-probe ("live" mode) is Phase 2. The trigger math stays the same — it just runs on the observer's states when the generator's are unavailable.
3. **Trigger family, not a single trigger:** velocity `V_t`, **direction consistency** (cosine between consecutive displacement vectors), **temporal curvature**, **variance slope** (trend of `tr M_t`). Stage 1 measures all four; the spec keeps the ones that earn their place.
4. **A new metric: lead time** — how many tokens *before* the first wrong token the flag fires. AUROC answers "whether"; lead time answers "how early". This is the one thing probes don't give and geometry might.
5. **Calibration as the promise:** 🟢 means "no warning signs; ≥95% on the calibration set" — never "true". Conformal thresholds (§7.2) move from footnote to front page.
6. **Every scoreboard reports catches and false alarms**, with the label source in its title.

---

## 5. How it gets tested — the chronology

1. **Stage 0 (now, on Quark — MacBook Pro M4 Pro):** `stage0_trust.py --k-samples 5` → Qwen2.5-1.5B-Instruct, 100 TriviaQA questions, greedy generation, mid-layer last-token hidden states saved, alias-match labels → AUROC for **probe · entropy · NLL · EigenScore**. Output: the first scoreboard. Issues #1, #2.
2. **Architect review** of scoreboard #1: are the baselines sane? Does the saved-state file allow offline experiments? Nothing else is judged yet.
3. **Stage 1 (Quark, then Quantum/CUDA):** 500 questions, LLM-judge labels (Singularity runs the judge), the four trigger signals + lead time, computed offline from saved states. QSLP's chosen score vs. the probe and entropy — on held-out data.
4. **Verdict:** beats both → the engine is real, v4.3 becomes the spec, the light gets wired. Loses → the engine is cut to whatever survived (possibly just "a probe + conformal + lead time"), and **the light still ships on the probe** — the product never depended on the equation winning.

---

## 6. The decision tree after scoreboard #1

- **Probe ≥ everything** (most likely, per the field): §1–§2 memory is cut; keep the probe, conformal thresholds, lead-time measurement, observer architecture. The equation's survivor is the **trigger idea** measured as lead time, not the covariance memory.
- **EigenScore > probe:** multi-sample consistency earns a place; Gram-trick path becomes core; still test the trigger family in Stage 1.
- **A trigger signal gives lead time the probe can't:** that is the one outcome where the geometry justifies itself — the light turns *before* the wrong token, not after.

Honest prior: the field says the probe wins "whether". The open bet is "how early". That bet is what v4.3 is for.

---

## 7. Lineage

- **v4.0 (Sep 2026):** the original equations — BW memory, Tyler, velocity trigger, ITI gate, written before any council review.
- **v4.1:** council pass per section — math corrected, citations attached, numerical-stability rules added.
- **v4.2 (current):** exact closed forms (Ledoit-Wolf, Tyler ρ̂, coupled square-root iterations), **mean term added to the trigger** (full W₂²), Gaussian KL, conformal + MMD options, exact ITI constants, Section 7 module verdicts, Section 8 stability checklist, Section 9 complexity budget, Stage 0 recipe. Changelog in spec §10.
- **"Zero Equation" (Nov 2026):** the owner's name for the canonical v4.2 sheet — the one used to teach ChatGPT. Same equation, one name. His five December 2026 documents (ERP-QSLP thesis summary, Mathematical Law v0.1, Relational Compression Theory v0.1, Thesis Manual) are inputs for the v4.3 pass, kept in the private vault.
- **v4.3 (future):** §4 above.

---

## 8. Glossary — stupid-simple

- **Hidden state:** the model's internal vector for a token at one layer (≈1,500–4,000 numbers). The thing we read.
- **Mid layer, last token:** the layer in the middle of the stack, the vector for the newest token. Where truth/uncertainty signal concentrates.
- **Covariance (M, S):** a square table describing how the hidden states spread — the cloud's *shape*.
- **SPD / manifold:** covariances must be symmetric positive-definite; the set of them is a curved space, so averaging needs geodesics, not straight lines.
- **Bures-Wasserstein distance:** the natural distance between two covariance shapes; **W₂** adds the distance between the two cloud centers.
- **Tyler estimator:** a covariance that looks only at directions, immune to a few huge outliers.
- **Shrinkage (Ledoit-Wolf):** blending a noisy covariance toward the identity so it is well-conditioned; mandatory before any square root.
- **Trigger / velocity:** how fast the cloud moved between two steps; a jump = flag.
- **Direction, curvature, variance slope:** which way the cloud moves, whether it keeps moving the same way, and whether its spread is growing — the signals the field says matter.
- **Lead time:** tokens between the flag and the first wrong token. Early = useful.
- **Linear probe:** a logistic regression on the hidden state that predicts right/wrong. The bar. Embarrassingly strong.
- **Token entropy / NLL:** how unsure the model's next-token distribution is. The other bar.
- **AUROC:** 0.5 = coin flip, 1.0 = perfect ranking of right vs wrong. The only currency.
- **EigenScore:** log-determinant of the covariance of K sampled answers' embeddings — low consistency = likely hallucination.
- **ITI gate:** a learned push toward "truthful" on a few attention heads at inference time. Phase 2.
- **Observer model:** a second, small model that reads the *text* and uses its own hidden states to judge it. Works with Ollama and closed APIs.
- **Conformal threshold:** a cutoff chosen so the false-alarm rate is guaranteed on exchangeable data. Replaces "3 sigma".
- **MPS:** Apple's GPU backend for PyTorch. Runs Stage 0 on Quark; no float64 on GPU (covariance math goes to CPU).

---

## 9. Hand this to any AI — the one-paragraph brief

> PARADOXALI's engine (QSLP v4.2) reads a local LLM's mid-layer hidden states and flags answers whose state geometry drifts: a Bures-Wasserstein running covariance (memory), a regularized Tyler estimate (robust shape), a 2-Wasserstein velocity trigger with a conformal threshold (alarm), and an ITI-style gate (steer). Status is THEORY — zero runs. Rule Zero: it counts only if it beats a linear probe and token entropy on AUROC on a real model. Stage 0 (on a MacBook, `stage0_trust.py`) measures the baselines and EigenScore first. Three errata are known and will be fixed in v4.3 after the first scoreboard, together with an observer-first architecture, a trigger family (velocity, direction, curvature, variance slope) and a new metric, lead time. Never attribute an AUROC number to PARADOXALI before a run exists; never put "quantum" in an equation.

🌊
