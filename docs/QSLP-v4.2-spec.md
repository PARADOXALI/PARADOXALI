# QSLP Engine v4.2 — Executable Specification

**Project:** PARADOXALI
**Status:** THEORY — unvalidated until Stage 0 passes.
**Supersedes:** v4.1
**Project rule:** "quantum" is branding/metaphor only. It never appears inside an equation.

---

## RULE ZERO (preserved — do not delete)

**This whole spec is theory until it beats two dumb baselines on a real model.** The two baselines are a **linear probe** on mid-layer last-token hidden states, and **token predictive entropy** (plus perplexity). If QSLP does not beat both on **AUROC** in the Stage 0 test on a real model, QSLP is not real yet. No exceptions. No "but the math is elegant." **Beat the baseline or keep it labeled THEORY.**

---

## SECTION 1 — MEMORY (Bures-Wasserstein geodesic EMA)

**What it stores:** a running covariance matrix **M** of hidden states that updates smoothly along the geometry of covariance matrices, not in a straight line.

### The exact math

Between two SPD matrices, the **BW transport map** from M to S is:

- **T = M^(−1/2) (M^(1/2) S M^(1/2))^(1/2) M^(−1/2)**

The geodesic EMA step (α = step size, 0<α<1):

- **M_{t+1} = ((1−α)I + αT) M_t ((1−α)I + αT)**

Closed form (expand the product):

- **M_{t+1} = (1−α)²M + α²S + α(1−α)[(MS)^(1/2) + (SM)^(1/2)]**

The two-matrix midpoint (α=½) is the **matrix geometric mean / BW barycenter of two points**, M # S. This is the exact structure behind the update (Bhatia, Jain, Lim, *On the Bures-Wasserstein distance between positive definite matrices*, 2019).

### Numbered steps

1. **Shrink first.** Compute S from the batch, then apply **Ledoit-Wolf shrinkage** (Section 8) so S is well-conditioned before any square root.
2. **Check condition number κ.** Small κ (well-conditioned) → use **coupled Newton-Schulz** (Section 8) for all square roots. κ ≳ 50 → switch to **Denman-Beavers**. Both shaky → fall back to **Log-Euclidean** (exp/log via eigendecomposition).
3. **Track the mean too.** Keep a plain EMA of the mean vector μ_t alongside M_t. BW covariance distance ignores the mean; v4.2 does not (see Section 3).
4. Update M via the closed form above. Symmetrize and clip eigenvalues after (Section 8).

### COUNCIL EXPLANATION

- **Contrarian:** Every step needs a matrix square root. If S is near-singular the square root amplifies noise and M drifts to garbage. Shrinkage is not optional — skip it and this section silently corrupts.
- **First Principles:** Covariance matrices live on a curved manifold, not a flat vector space. Averaging them in a straight line (naive EMA) passes through non-physical shapes; the BW geodesic stays on the manifold, so the "memory" stays a valid covariance.
- **Outsider:** It remembers the *shape* of the model's recent thoughts and updates that shape gently instead of jerking to the newest one. Like a rolling average, but for a stretched blob instead of a single number.
- **Expansionist:** Extend the two-point mean to a running **barycenter of K matrices** via the Agueh-Carlier fixed point if you want windowed memory (Bhatia et al. 2019, §8; Álvarez-Esteban et al. 2016 fixed point, converges typically in ≤5 iterations).
- **Executor:** Monday: implement `bw_step(M, S, alpha)` in float64, unit-test that M stays SPD for 1000 random steps.

---

## SECTION 2 — ROBUST ESTIMATOR (regularized Tyler)

**Why:** hidden-state activations have heavy tails and outliers. Plain covariance over-weights them. Tyler's M-estimator is distribution-free for elliptical data; the regularized version works even when samples n < dimensions p.

### The exact math

(Chen, Wiesel, Hero, *Robust Shrinkage Estimation of High-dimensional Covariance Matrices*, IEEE Trans. Signal Processing 2011, arXiv:1009.5331)

Normalize each centered sample to the unit sphere: **s_i = x_i / ‖x_i‖₂**.

Fixed-point iteration (their Eq. 8–9), ρ = shrinkage coefficient:

- **C̃_{k+1} = (1−ρ)·(p/n)·Σ_i (s_i s_iᵀ)/(s_iᵀ C_k^(−1) s_i) + ρI**
- **C_{k+1} = C̃_{k+1} / (tr(C̃_{k+1})/p)**  ← trace normalization every iteration (mandatory for convergence)

Closed-form plug-in shrinkage (their Eq. 13):

- **ρ̂ = [ p² + (1 − 2/p)·tr(M̂²) ] / [ (p² − np − 2n) + (n + 1 + 2(n−1)/p)·tr(M̂²) ]**

where **M̂** is any consistent covariance estimate (trace-normalized Ledoit-Wolf, or the normalized sample covariance R̂ = (p/n)Σ s_i s_iᵀ). Clip ρ̂ to (0,1). The oracle version (their Eq. 12) uses the true tr(Σ²); ρ̂ is its data-dependent plug-in.

**Existence/uniqueness:** For any 0<ρ<1, the iteration converges to a **unique limit for any positive-definite start, for all n and p** (their Theorem 1, via concave Perron-Frobenius). Refinements: **Sun-Babu-Palomar 2014** (existence/uniqueness for regularized Tyler), **Ollila-Tyler 2014** (regularized M-estimators of scatter), **Pascal-Chitour-Quek 2014** (generalized robust shrinkage).

### Numbered steps

1. Center and normalize samples to unit norm.
2. Compute M̂ (trace-normalized Ledoit-Wolf) once, plug into the ρ̂ formula.
3. Iterate Eq. 8–9 with trace normalization each step until ‖C_{k+1}−C_k‖_F < 1e−6 (usually a few dozen iterations).

### COUNCIL EXPLANATION

- **Contrarian:** Tyler assumes elliptical symmetry. LLM activations may not be elliptical; if they're multi-modal, Tyler quietly gives a wrong "center" shape.
- **First Principles:** Normalizing each sample to the unit sphere throws away magnitude (the heavy-tailed part) and keeps only direction — exactly the robust information about shape.
- **Outsider:** It measures the spread of the data while refusing to let a few weird outliers dominate. It looks at *which way* points point, not *how far*.
- **Expansionist:** Swap Tyler's weight for a Huber weight for a tunable middle ground between plain covariance and full Tyler robustness (Ollila-Tyler 2014).
- **Executor:** Monday: implement the fixed-point loop; assert tr(C)=p after each iteration to catch normalization bugs.

---

## SECTION 3 — TRIGGER (Latent Divergence Velocity + mean drift)

**What it does:** fires an alarm when the model's internal state distribution shifts fast — a candidate hallucination onset.

### The exact math

Covariance-only velocity:

- **V_t = d_BW(M_t, M_{t−1}) / Δt**
- **d_BW²(A,B) = tr A + tr B − 2·tr((A^(1/2) B A^(1/2))^(1/2))**

Fire when **V_t > μ_V + k·σ_V** with **k = 3**, statistics over a sliding window **W = 50**.

**v4.2 upgrade — track the mean.** Pure BW covariance distance drops the mean term. Use the **full 2-Wasserstein between Gaussians**:

- **W₂²(N₀,N₁) = ‖μ₀ − μ₁‖² + tr(Σ₀ + Σ₁ − 2(Σ₀^(1/2)Σ₁Σ₀^(1/2))^(1/2))**

The first term catches a shift in *where* the state cloud sits; the covariance term catches a shift in its *shape*. A hallucination can move the mean without changing spread — the covariance-only spec would miss it.

**Cheap alternative — Gaussian KL rate** (exact closed form):

- **KL(N₀‖N₁) = ½[ tr(Σ₁^(−1)Σ₀) + (μ₁−μ₀)ᵀΣ₁^(−1)(μ₁−μ₀) − d + ln(det Σ₁ / det Σ₀) ]**

Use ln-det via `slogdet` and solve linear systems via Cholesky, never explicit inverse.

### Numbered steps

1. Each step, compute W₂² between (μ_{t−1},M_{t−1}) and (μ_t,M_t).
2. Maintain rolling mean μ_V and std σ_V over the last 50 values.
3. Fire if the current value exceeds μ_V + 3σ_V.
4. **Optional calibrated upgrade:** replace the z-score with a **split-conformal threshold** (Section 7.2) for a finite-sample false-alarm guarantee.

### COUNCIL EXPLANATION

- **Contrarian:** A 3-sigma rule assumes roughly stationary, roughly Gaussian velocities. Bursty generation makes σ_V unstable → false alarms or misses.
- **First Principles:** Hallucination onset should look like a sudden regime change in the latent distribution; a distance *rate* is the natural detector of a regime change.
- **Outsider:** It watches how fast the model's "mood" is changing. Small steady changes = fine. A sudden jump = raise a flag.
- **Expansionist:** Swap the z-score for an **MMD kernel two-sample test** (Section 7.3) for a nonparametric drift alarm with a calibrated threshold.
- **Executor:** Monday: log W₂² per token on 20 real generations, eyeball whether spikes line up with wrong answers before trusting any threshold.

---

## SECTION 4 — GATE (ITI-style directional intervention)

**What it does:** once triggered, nudge activations along a learned "truthful" direction to steer away from the hallucination.

### The exact math

(Li et al., *Inference-Time Intervention*, NeurIPS 2023, arXiv:2306.03341)

Per-head additive shift on top-K probe-selected heads:

- **z_h ← z_h − β⟨z_h, u_h⟩u_h** (ablation form), or the ITI additive form **z_h ← z_h + α·σ_h·θ_h**

**Direction θ_h:** ITI compared the **probe-weight direction** vs the **mass-mean shift** (mean of truthful activations minus mean of false activations). **Mass-mean shift worked best and is used for all main experiments.**

**Head selection:** train one **logistic-regression probe per attention head** on last-token head activations; rank by validation accuracy; keep the top heads. Per the paper: K = 48 and α = 15 chosen by validation. For LLaMA-7B, K = 48 heads is ≈4.7% of the 1024 candidate heads; hold that ~4.7% proportion for other models.

**Strength:** **α = 15**, in units of the standard deviation σ along the direction. Applied **autoregressively at every generated token**.

**Reported result:** ITI improved truthfulness of Alpaca from 32.5% to 65.1% on TruthfulQA. The paper explicitly documents a **truthfulness↔helpfulness tradeoff** controlled by α.

**Option B — subspace gate:** **h ← U[Γ ⊙ (Uᵀh)] + (I − UUᵀ)h**, where U spans a chosen subspace and Γ scales components inside it while leaving the orthogonal complement untouched.

### Numbered steps

1. Build a labeled true/false activation set (a few hundred examples is enough — ITI is data-efficient).
2. Train a logistic-regression probe per head; pick top-K by validation accuracy.
3. For each kept head compute the mass-mean shift vector and σ.
4. At inference, when the trigger fires, add α·σ·(unit direction) to each kept head, every token.

### COUNCIL EXPLANATION

- **Contrarian:** Steering trades truthfulness for helpfulness. Crank α and the model gets "truthful" by becoming evasive or refusing. This is documented in the ITI paper, not hypothetical.
- **First Principles:** If truth is linearly represented in a few heads, moving along that line at inference biases the output toward truth without retraining weights.
- **Outsider:** It gently pushes the model's internal knobs toward the "tell the truth" setting while it writes each word.
- **Expansionist:** Newer editors improve on ITI: **NL-ITI** (non-linear MLP probe, better probing/generalization) and **TruthX** (autoencoder + contrastive truthful subspace; reports ~20% average TruthfulQA improvement across 13 LLMs). Evaluate as drop-in replacements for the direction finder.
- **Executor:** Monday: implement mass-mean shift on one head, sweep α ∈ {5,10,15,20}, watch the helpfulness drop-off on 20 prompts.

---

## SECTION 5 — SCALE RULES

**Goal:** make everything run on modest hardware.

1. **Mid layers only.** Operate on ~blocks 13–18 of 32 (the middle third). Truth/uncertainty signal concentrates there; EigenScore uses the exact middle layer, **int(L/2) = layer 17 for a 32-layer model (LLaMA-7B)**.
2. **Oja streaming covariance.** Instead of storing full covariance, keep a **top-k subspace Q (d×k)** and update: **Q ← Q + η(xxᵀQ)**, then **QR-orthonormalize** Q (Oja 1982; convergence analyses Allen-Zhu-Li 2017, Huang et al. 2021). Cost per step **O(dk)**, memory **O(dk)**. Learning rate η is the streaming-PCA knob — fixed small η, or the eigen-gap-dependent schedule.
3. **K×K Gram trick (EigenScore-style).** With K generations of dimension d, do not build the d×d covariance. Build the **K×K Gram** of centered embeddings — cost **O(K²d + K³)** instead of O(d³).
4. **Ledoit-Wolf default** whenever you need a full covariance and n is not huge.

### COUNCIL EXPLANATION

- **Contrarian:** Oja tracks only the top-k directions. If the hallucination signal lives in a small trailing eigen-direction, streaming PCA throws it away.
- **First Principles:** Most variance in high-dim activations is low-rank; you rarely need the full d×d object, only its dominant subspace.
- **Outsider:** Don't store the giant table. Store the few directions that matter and update them cheaply.
- **Expansionist:** Add a second Oja tracker on the *residual* to catch signal outside the top-k.
- **Executor:** Monday: implement Oja + QR, verify the recovered top eigenvector matches full PCA on a toy Gaussian.

---

## SECTION 6 — STAGE 0 VALIDATION GATE

**Nothing ships until this passes.** This section is Rule Zero made concrete.

### Setup

1. **Small model:** GPT-2, Llama-3.2-1B, or Phi-2.
2. **Data:** ~500 labeled QA generations (TriviaQA / SAPLMA-style true-false).
3. **Correctness labels via LLM-judge**, never ROUGE.

### Exact probe-training recipe (this IS baseline #1)

1. Run the model, extract **mid-layer last-token hidden state** (d-dim) for each example. (Test mean-pooling as an ablation, but last-token is the ITI/EigenScore default.)
2. Train **L2-regularized logistic regression** (scikit-learn `LogisticRegression`, `penalty='l2'`, tune C by cross-val) to predict the correctness label.
3. **Train/val split** (2-fold, or 80/20 stratified). Report **AUROC** on held-out data.

### Exact baseline formulas

- **Token predictive entropy:** for token t with vocab distribution p_t, **H_t = −Σ_v p_t(v) log p_t(v)**; sequence score = mean or last-token H_t.
- **Length-normalized log-prob / perplexity:** **LN-logprob = (1/T)Σ_t log p(y_t | y_<t)**; **perplexity = exp(−LN-logprob)**.

### Pass condition

QSLP's chosen score must beat **both** the linear probe AND token entropy/perplexity on **AUROC**, on held-out data, on a real model. Otherwise: status stays THEORY.

### COUNCIL EXPLANATION

- **Contrarian:** The linear probe is shockingly strong. An EMNLP 2025 Findings audit ("Representation-based Broad Hallucination Detectors Fail…") reports that much of the apparent gain of internal-state detectors comes from spurious correlation rather than genuine hallucinatory signal. Assume the baseline wins until proven otherwise.
- **First Principles:** AUROC on real labeled data is the only currency; elegance is not evidence.
- **Outsider:** Before believing your fancy detector, race it against a cheap one. If cheap wins, cheap wins.
- **Expansionist:** Add OOD splits (train TriviaQA, test NQ) — that's where the linear probe usually cracks and where a good detector earns its keep. (This is exactly where SEPs claim to win — Section 7.1.)
- **Executor:** Monday: build the probe + entropy baselines FIRST, get their AUROC numbers, and treat those as the bar.

---

## SECTION 7 — OPTIONAL v4.2 MODULES (2025-2026 methods, with verdicts)

### 7.1 Semantic Entropy Probes (SEPs) — Kossen et al. 2024 (arXiv:2406.15927) — INCLUDE

Linear probe on a single hidden state predicting **binarized semantic entropy** (not correctness). Semantic entropy is computed offline on training data by clustering N=10 generations by meaning-equivalence and taking the cluster-distribution entropy; the probe then predicts a binarized version of it from one hidden state. Trained **unsupervised w.r.t. correctness**, needs no multi-sample generation at test time — overhead is ~zero vs. the 5–10× cost of sampling-based semantic entropy. Reported to generalize better OOD than accuracy probes (ΔAUROC roughly +0.08–0.10 in their short-form experiments). **Verdict: INCLUDE as a cheap single-pass score** — exactly the kind of thing that could beat the Stage 0 baseline, especially OOD.

### 7.2 Split-conformal abstention — INCLUDE

Replaces the ad-hoc 3σ trigger with a **finite-sample coverage guarantee**. Calibration scores {s_1…s_n}, target miscoverage α:

- **q̂ = Quantile({s_i}, ⌈(n+1)(1−α)⌉ / n)**
- Guarantee: **P(s_{n+1} ≤ q̂) ≥ 1 − α** under exchangeability (Vovk et al. 2005; Angelopoulos & Bates 2021).

Abstain / flag when the test score exceeds q̂. Coverage is at most 1/(n+1) conservative. **Verdict: INCLUDE** — turns "fire at 3 sigma" into "fire with a calibrated false-alarm rate."

### 7.3 MMD kernel two-sample test — INCLUDE (as optional trigger)

Nonparametric drift alarm (Gretton et al. 2012). Unbiased estimator:

- **MMD²_u = 1/[m(m−1)]Σ_{i≠j}k(x_i,x_j) + 1/[n(n−1)]Σ_{i≠j}k(y_i,y_j) − 2/(mn)Σ_{i,j}k(x_i,y_j)**

Threshold ĉ_α = the (1−α) quantile of MMD² under a **permutation bootstrap** (shuffle X∪Y, recompute B times, take the ⌈(1−α)(B+1)⌉-th value). Reject "same distribution" when MMD²_u > ĉ_α. **Verdict: INCLUDE** as an alternative to W₂ velocity when you don't want a Gaussian assumption.

### 7.4 EigenScore / INSIDE — Chen et al., ICLR 2024 (arXiv:2402.03744) — INCLUDE (core self-consistency score)

- **E = (1/K)·logdet(Σ + α·I_K)** where Σ is the K×K covariance of centered embeddings **Σ = Zᵀ J_d Z**, Z = [z_1…z_K] ∈ ℝ^(d×K), and **J_d = I_d − (1/d)1_d 1_dᵀ** is the centering matrix. Equivalently E = (1/K)Σ_i log λ_i over eigenvalues of (Σ + αI).
- **α = 0.001**, **K = 10 generations** (their ablation suggests K≈20 as the best cost/performance trade-off). Embedding = **last token of the middle layer, layer 17 for LLaMA-7B (int(L/2))**; d=4096. Sampling: temperature 0.5, top-p 0.99, top-k 5.
- **Test-time feature clipping:** truncate top/bottom **0.2 percentile** activations in the **penultimate layer** (memory bank N=3000); consistently improves AUROC (up to ~1.8%).
- Reported LLaMA-7B AUROC: **CoQA 80.4, SQuAD 81.5, NQ 76.5, TriviaQA 82.7** (sentence-similarity correctness measure). **Verdict: INCLUDE** — the natural multi-sample companion to the covariance memory; shares the Gram-trick math with Section 5.

### 7.5 Lookback Lens — Chuang et al., EMNLP 2024 (arXiv:2407.07071) — INCLUDE only for RAG/contextual settings

Feature = per-head **lookback ratio** = attention mass on context / (context + newly generated). Logistic regression on the concatenated ratios across all layers/heads. Transfers across tasks/models (7B→13B without retraining); classifier-guided decoding reduced hallucinated examples in XSum by ~18.8% (510→414). **Verdict: INCLUDE only if PARADOXALI does context-grounded QA/summarization**; useless without a provided context.

### 7.6 HaloScope — Du et al., NeurIPS 2024 (arXiv:2409.17504) — OPTIONAL

SVD of the centered **unlabeled** hidden-state matrix; **membership score = norm of the projection onto the top singular vectors**; high score → tentatively hallucinated. Then train a binary truthfulness classifier (2-layer MLP) on those pseudo-labels. Requires no human annotations. **Verdict: OPTIONAL** — valuable with lots of unlabeled generations and no labels; otherwise the labeled linear probe is simpler.

### 7.7 SAE feature steering/detection — EXCLUDE for now

Sparse-autoencoder features as hallucination directions. Current evidence is mixed-to-negative: the EMNLP 2025 Findings audit reports SAE features do not provide consistent benefits for hallucination detection; Anthropic-style probing work found only minor improvement over standard linear probing. Newer positive results are task-specific and not broadly reproduced. **Verdict: EXCLUDE from core**; revisit only if a task-specific SAE clearly beats the probe in Stage 0.

### 7.8 ITI successors (NL-ITI, TruthX) — OPTIONAL upgrade to Section 4

NL-ITI (non-linear probe) and TruthX (autoencoder + contrastive; ~+20% avg TruthfulQA across 13 LLMs) can replace the direction-finder. **Verdict: OPTIONAL** — only after vanilla ITI is working and validated.

---

## SECTION 8 — NUMERICAL STABILITY CHECKLIST

1. **float64 for all covariance ops.** float32 square roots of ill-conditioned matrices diverge.
2. **Symmetrize** after every matrix operation: **A ← (A + Aᵀ)/2**.
3. **Eigenvalue clipping for PSD repair:** eigendecompose, clip λ_i ← max(λ_i, ε) with ε ≈ 1e−8, reconstruct.
4. **Normalize before Newton-Schulz.** Divide A by tr(A) or its largest singular value so ‖I − A‖ < 1 (convergence region). Un-normalize (post-compensate) after.
5. **Condition-number monitor.** Compute κ each step. κ small → Newton-Schulz. κ ≳ 50 → Denman-Beavers. κ huge → shrink harder or use Log-Euclidean.
6. **Coupled iterations, not plain Newton.** Plain Newton square-root iteration is unstable (Higham 2008). Use:
   - **Coupled Newton-Schulz** (Y₀=A/‖·‖, Z₀=I): **Y_{k+1}=½Y_k(3I−Z_kY_k)**, **Z_{k+1}=½(3I−Z_kY_k)Z_k**, with Y_k→A^(1/2), Z_k→A^(−1/2); ~5–10 iterations; pure matmuls, GPU-friendly.
   - **Coupled Denman-Beavers** (Y₀=A, Z₀=I): **Y_{k+1}=½(Y_k+Z_k^(−1))**, **Z_{k+1}=½(Z_k+Y_k^(−1))**; more stable at high κ (~20 iters), needs one inverse per step.
7. **Never explicit inverse.** Use Cholesky solve / `slogdet` for KL, W₂ and Mahalanobis terms.
8. **Shrinkage before square root, always.** Ledoit-Wolf linear shrinkage: **Σ̂ = (1−ρ)S + ρ·(tr(S)/p)·I** with the closed-form intensity from Ledoit-Wolf 2004 (`sklearn.covariance.LedoitWolf`); OAS (Chen et al. 2010, `sklearn.covariance.OAS`) as the alternative for Gaussian-ish data.

---

## SECTION 9 — COMPLEXITY BUDGET (d ≈ 2048–4096)

| Operation | Time cost | Memory | Notes |
|---|---|---|---|
| Full covariance from n samples | O(n·d²) | O(d²) | d²≈4M–16M floats; ~32–128 MB in float64 |
| Eigendecomposition / full SVD | O(d³) | O(d²) | The expensive one; seconds on CPU, sub-second on GPU at d=4096 |
| Coupled Newton-Schulz square root | O(iter·d³) | O(d²) | iter≈5–10; pure matmuls, very GPU-friendly |
| Denman-Beavers square root | O(iter·d³) | O(d²) | needs inverses per step; more stable at high κ |
| K×K Gram trick (EigenScore) | O(K²d + K³) | O(K² + Kd) | K≈10 → trivial; the big win over O(d³) |
| Oja streaming PCA step | O(d·k) | O(d·k) | k = subspace size; cheapest option |
| Ledoit-Wolf shrinkage | O(n·d²) | O(d²) | dominated by covariance formation |
| Gaussian KL / W₂² (with roots) | O(d³) | O(d²) | one square root + one Cholesky solve |

**Rule of thumb:** anything O(d³) per token is too slow for streaming. Push to the **K×K Gram** or **Oja** path and only pay O(d³) at trigger checkpoints, not every token.

---

## SECTION 10 — CHANGELOG v4.1 → v4.2

| Area | v4.1 | v4.2 |
|---|---|---|
| Ledoit-Wolf | "shrink first" | Exact linear-shrinkage estimator, target (tr S/p)·I, OAS alternative, sklearn pointers |
| Tyler | iteration named | Exact CWH plug-in ρ̂ (Eq.13), convergence theorem (Thm 1), refinement citations |
| Square root | "Newton-Schulz / DB" | Exact coupled iterations both forms, normalization condition, iteration counts, stability notes |
| Trigger | BW covariance velocity + z-score | Adds mean term via full W₂²; exact Gaussian KL; conformal + MMD options |
| Gate | ITI additive | Exact K=48 heads, α=15σ, mass-mean-shift chosen, autoregressive; NL-ITI/TruthX successors |
| Scale | mid layers, Oja, Gram | Exact costs, η guidance, layer 17 = int(L/2) |
| New modules | — | Section 7: SEPs, conformal, MMD, EigenScore, Lookback Lens, HaloScope, SAE verdict |
| Stability | scattered | Section 8 consolidated checklist |
| Complexity | — | Section 9 budget table |
| Stage 0 | described | Exact probe recipe + baseline formulas |

---

## CAVEATS

1. **AUROC numbers are benchmark-dependent.** The EigenScore figures (CoQA 80.4 / SQuAD 81.5 / NQ 76.5 / TriviaQA 82.7 on LLaMA-7B) and ITI's 32.5→65.1 on Alpaca are tied to specific datasets and models. They will **not** transfer unchanged to PARADOXALI's model/data. Re-measure everything.
2. **Simple baselines are strong.** Linear probes and token entropy are hard to beat and often generalize better OOD than fancy detectors. The EMNLP 2025 Findings audit shows several internal-state detectors mostly ride spurious correlation and fail to generalize OOD. This is why Rule Zero exists.
3. **Steering has a real cost.** ITI-style intervention trades truthfulness for helpfulness; over-steering makes the model evasive. Tune α against a helpfulness metric, not just truthfulness.
4. **SAE features are not a free win** for hallucination detection on current evidence — excluded from the core module set.
5. **The mean term matters.** v4.1's covariance-only trigger was blind to pure location shifts; if the W₂ mean term never fires in practice, that's a finding worth logging, not an assumption to make in advance.
6. **Everything here is THEORY until Stage 0 passes.** Rule Zero governs. No claim in this spec is validated on PARADOXALI's model yet — including the claim that any v4.2 module beats the linear-probe + token-entropy baseline. Build the baselines first.
