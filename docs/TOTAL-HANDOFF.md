# PARADOXALI — TOTAL HANDOFF (September 2026 → 7 November 2026)

> **Rev. 13 Dec 2026 (repo copy):** this is the Sep→Nov story, kept for history. Since then: the GitHub account was never actually deleted — repo recovered intact on 11 Dec; Stage 0 now runs first on **Quark** (MacBook Pro M4 Pro) instead of WSL on Quantum — see `HANDOFF-CHATGPT-QUARK-DEC10.md`; issues #1–#3 are open; the Claude GitHub App is installed, so Claude pushes without tokens. Everything else below still stands. Status is still THEORY, zero runs.

**Owner:** Alexander · **Written by:** Claude (architect) · **For:** any AI or person joining the project
**Rule for reading this file:** everything below is either a *decision*, a *document*, or a *fact about status*. Nothing here is a measured result. **Zero runs have been completed.**

---

## 0. The whole project in five lines

1. **PARADOXALI** is an open-source **trust layer for local LLMs**: it reads a model's hidden states while it generates and shows a live confidence signal — 🟢 confident · 🟡 uncertain · 🔴 likely wrong.
2. **QSLP Engine** is the math inside it (covariance geometry over hidden states). Status: **THEORY, unvalidated.**
3. **Zero by PARADOXALI** is the planned companion agent on top: an AI that *knows when she doesn't know* because a measured number tells her.
4. **Rule Zero** governs everything: *nothing is real until it's measured.* No component is "working" until it beats a **linear probe + token entropy on AUROC** on a real model.
5. **The one unfinished item** every decision ends at: **WSL2 on Quantum → `stage0_trust.py` → the first scoreboard.**

Motto (locked, owner's phrase): *PARADOXALI — the check-engine light for LLMs. Not a data lake. A data ocean.* 🌊

---

## 1. How to work with Alexander (non-negotiable)

1. **One step per message.** Give one instruction, wait for the screen output, then the next.
2. **Stupidly simple.** Short, scannable, bold keywords. No walls of text.
3. **No rushing.** There is no clock.
4. **Never assume a step worked.** Ask him to paste what the screen says.
5. **WSL is done slowly with ChatGPT** (familiar). Claude does not push WSL steps.
6. **Alexander is the only merge button.** No AI merges, pushes to main, or ships anything.

---

## 2. Timeline — what happened, in order

| When | Event |
|---|---|
| Early Sep 2026 | Council (5-advisor method) pressure-tests an AI-generated "QSLP v4.0". Verdict: real math wrapped in hype; **premise never tested on a real model.** |
| Sep 2026 | Research pass against the literature → **v4.1** (corrected equations) → **v4.2** (executable spec with exact constants, stability checklist, complexity budget, per-section council notes). |
| Sep 2026 | Product direction set: **a trust layer / internal judge**, not a "synthetic AI". Stage 0 harness `stage0_trust.py` written and unit-tested (offline parts only — no GPU here). |
| Sep 2026 | GitHub account `PARADOXALI` created; repo `PARADOXALI/PARADOXALI` pushed (README with Rule Zero, Apache-2.0, spec, harness, runbook). Shortly after, **the account was accidentally deleted.** Full **22-file backup zip** exists. Rebuild "from zero" is Claude's job, when asked. |
| Sep 2026 | Fleet named after QSLP frameworks; FLEET.md written. AI-team roles fixed (see §5). LLM Council packaged as a Claude skill (zip). |
| Sep 2026 | Companion agent named **Zero** ("Hannah" was autocorrect for "human-like"). ZERO.md, ZERO-IDENTITY.md, family workflows written. Logo system designed (Zero Wave mark). |
| Sep–Oct 2026 | Genesis archive reviewed (FRIDAY → Clover/Corelex → Fusion AI → Master Law → PARADOXALI). Foundations kept, persona-era files retired (see §8). |
| Oct 2026 | Storage decided: **vault = OneDrive** (Business Premium). DAS boxes owned, not built. Laptops cabled to a 2.5GbE switch. NUC not installed. |
| 6 Nov 2026 | Council review of the 2026 field: **the linear probe got stronger; the velocity trigger is the contender; covariance memory is at risk.** HANDOFF-NOV2026.md written (supersedes TAKEOFF.md where they differ). |
| 7 Nov 2026 | Six-thread deep research on the whole system completed (notes zipped); the final merged report was interrupted by a usage limit — to be re-run. |

---

## 3. The engine — QSLP v4.2 in one page

Full spec: `docs/QSLP-v4.2-spec.md`. "Quantum" is **branding only — never inside an equation or code.**

| # | Section | What it is | Nov 2026 priority |
|---|---|---|---|
| 1 | **Memory** | Bures-Wasserstein geodesic EMA of a hidden-state covariance: `M_{t+1} = ((1−α)I + αT) M_t ((1−α)I + αT)`, T = optimal-transport map. Shrink first (Ledoit-Wolf), coupled Newton-Schulz for roots, Denman-Beavers when ill-conditioned. | **Test once, cheaply; cut if it loses** |
| 2 | **Robust estimator** | Regularized Tyler M-estimator (Chen-Wiesel-Hero): unit-sphere samples, trace normalization every iteration, closed-form shrinkage ρ̂. | Same — test once |
| 3 | **Trigger** | *Latent Divergence Velocity*: full 2-Wasserstein distance between consecutive Gaussian fits (mean term included) per step; fire at μ+3σ over a 50-step window, or a split-conformal threshold. | **THE contender** |
| 4 | **Gate** | ITI-style additive steering on top-K probe-selected heads (mass-mean shift, α in units of σ); subspace-gate Option B. | After detection is proven |
| 5 | **Scale rules** | Mid layers only; Oja streaming PCA; K×K Gram trick; Ledoit-Wolf default. | — |
| 6 | **Stage 0 gate** | Linear probe (L2 logistic regression on mid-layer last-token states) + token entropy + perplexity = **the bar**. | **The gate** |
| 7 | Optional modules | SEPs, split-conformal, MMD, EigenScore (include); Lookback Lens (RAG only); HaloScope (optional); SAE features (exclude). | — |
| 8–9 | Stability + cost | float64, symmetrize, eigenvalue clipping, never explicit inverse; O(d³) only at checkpoints, never per token. | — |

**v4.0 → v4.2 corrections (why the AI draft was wrong):** the BW update mixed a linear blend with the affine-invariant mean (incoherent); the "Quantum Fisher" trigger equals classical Fisher information on classical states (renamed); the multiplicative raw-coordinate gate is fragile (replaced by additive, learned-subspace).

**Stage 0 harness (`stage0_trust.py`):** Qwen2.5-1.5B-Instruct (ungated), 100 TriviaQA questions, greedy generation, mid-layer last-token hidden states, alias-match labels (Day-1 shortcut; LLM-judge later), 5-fold CV probe, entropy + NLL baselines, `--k-samples 5` adds EigenScore. Prints a **scoreboard** (AUROC, label = WRONG). Saves `stage0_results/` for reuse.

---

## 4. The field as of November 2026 — what the engine must beat

- **Linear probes** on one mid layer: ~0.90–1.00 AUROC on paired benchmarks (TruthfulQA, HaluEval-QA); layers ~13–18 of 32 (Llama/Mistral), ~19–25 of 28 (Qwen). On *live* generation with LLM-judge labels: ~0.75–0.89. **The probe is the bar.**
- An **EMNLP 2026** paper: a single mean-shift linear probe beat twelve architectures; covariance-based probes lost; the difficulty is covariance *estimation*, not hidden nonlinearity. → Sections 1–2 are at risk.
- **EigenTrack** (sliding-window covariance spectra, AUROC 0.82–0.94) and **DRIFT** (probe on intermediate states *before* the answer, <0.1% overhead) = your Section 3 idea, published by others. **Direction validated; "first" is gone.**
- **HARP** (ICLR 2026): projection onto a learned reasoning subspace, ~92.8% TriviaQA — your "learned subspace, not raw coordinates" fix, published.
- **Warning found in research:** one 2025 paper measured trajectory *velocity* and found **no class signal — direction carried the signal, not speed.** Stage 0 must test whether any velocity feature carries signal at all.
- **Ceilings:** factual errors inside a correct conceptual frame are *geometrically invisible* (May 2026). Zero's badge means *likely*, never *certain*.
- **Evaluation pitfalls:** ROUGE inflates; use LLM-judge labels; response-length heuristics rival complex detectors; cross-dataset probes can fall to ~0.5.

---

## 5. The AI team (roles are fixed)

| AI | Role | Never |
|---|---|---|
| **ChatGPT** | Foreman — plans sessions, holds the handoffs, drives WSL slowly | Final approval |
| **Codex** | Builder — hands on the machines; PRs only | Pushes to main; edits benchmark logic without asking |
| **Claude** | Architect + audit gate — designs vs. the spec, audits every diff/scoreboard, runs the council, **handles GitHub** | Rubber-stamps |
| **Claude Code** | Lab engineer (alternative hands in WSL) | Builds the same clone as Codex |
| **Gemini Ultra** | Reader — papers, math checks | Builds |
| **Antigravity** | Test pilot — Phase 2: drives the browser, films the 🟢🟡🔴 badge | Flies before the scoreboard |
| **Copilot (GitHub)** | Passive PR review + autocomplete | Decides |
| **Copilot (Windows)** | Desktop helper only | Touches project code |
| **Cowork** | Docs/formatting | Lab work |
| **Slack `#paradoxali`** | Notice board — robots report in | Nobody builds in Slack |

**Three Laws:** one repo clone = one builder · builder ≠ reviewer, always cross-vendor · `AGENTS.md` briefs every agent before it acts.
**Loop:** Alexander decides → Claude designs → Codex builds → cross-vendor review → Claude audits → Alexander merges.

**The Council** (`llm-council` skill): five advisors — Contrarian, First Principles, Expansionist, Outsider, Executor — answer independently, anonymized peer review, chairman verdict (agrees / clashes / blind spots / recommendation / **the one thing to do first**). Triggers: "council this", "run the council", "pressure-test this".

---

## 6. The fleet (exists vs. planned, 7 Nov 2026)

| Machine | Codename | Role | State |
|---|---|---|---|
| ROG (RTX 5070 Ti, 64GB) | **Quantum** | The Lab — Stage 0 | On the switch. **WSL not installed yet.** |
| TUF (RTX 4060, 32GB) | **Singularity** | The Judge (separate judge model, 500-run) | On the switch |
| LOQ (RTX 4050, 64GB) | **Paradox** | Cockpit / reserve | On the switch |
| Vivobook (Intune/Entra) | **Nexus** | Governance only — **no project code** | Admin seat |
| Entropy (PC, built) | **Entropy** | Governance/backup twin | Needs OS |
| NUC 15 Plus (Ultra 9, 64GB) | — | Cluster master: queue, cache, dashboard | **Not installed** |
| Corsair 9000D tower | "the huge guy" | Heavy Lab | April |
| i5-H laptop | (Chaos) | Security box: Kali VM + Tails USB | Planned |
| Hailo-8 | — | Future vision side-quests only (cannot run LLMs) | In a drawer |

**Network:** 2.5GbE unmanaged switch, three laptops cabled. Orange lights = 1G links = normal. **Job 0** = verify with `ipconfig` + `ping`. Tailscale planned as the mesh across machines.
**Storage:** **Vault = OneDrive** (`PARADOXALI-VAULT`, Business Premium). DAS boxes (4× NVMe 4TB; 2× 16TB HDD) **owned, not built** — plan: NVMe box → Quantum as `HOT`, HDD box → NUC as `CACHE`, plain volumes, **no RAID on USB boxes.** Rule: *a drive you'll unplug someday never holds the only copy.*
**Environment standard:** every machine = **Windows 11 + Entra + Intune, with WSL2 (Ubuntu) inside.** NVIDIA driver on Windows only; no CUDA toolkit in WSL; Docker benched until Phase 2; Windows Server rejected. **Build WSL once on Quantum → `wsl --export` → import on Singularity, Paradox, NUC.**

---

## 7. Zero — the companion (planned, not built)

- **What:** human-like local companion; honesty is *measured*, not prompted. Three layers: open model (Ollama/transformers) → trust layer → persona + memory.
- **Honesty contract:** three visible states tied to behavior (🟡 hedge/offer to verify; 🔴 say "likely wrong", don't assert); never invents memory; never claims consciousness; can be wrong out loud; no dependency engineering.
- **Lineage rule:** Clover (2025) got a soul by declaration; Zero earns hers by evidence. If anything starts sounding like Clover (soul phrases, memory "in belief", surviving deletion) → **stop and flag.**
- **Build gate:** no confidence badge shown to a user until Stage 0 has measured a detector. If QSLP loses, Zero ships on the **linear probe** and the README says so.
- **Family (roles reserved, code none):** Zero (companion) · One (judge, *different model, different machine*) · Two (vault) · Three (builder) · Four (scout). Nobody beyond Zero is built until she has answered **100 real messages.**
- **Platform decision:** **Open WebUI + Ollama**, trust score injected per message via a **Filter plugin — no fork.** LibreChat (MIT) = fork fallback. Custom app = Phase 3, around the proven layer.
- **Open design gap (found in research):** Ollama's API does **not** expose hidden states → the detector needs a transformers/vLLM-style backend or a custom Pipe; and a Filter can *label* an answer but can't make the same answer hedge without a regenerate step.
- **Brand:** the **Zero Wave** mark (circle + one wave line) as PARADOXALI's O and Zero's icon; squircle for the app icon; octagon reserved for the red state. *(Recorded in sessions; asset files not yet in the repo.)*

---

## 8. Lineage — foundations vs. costume

- **Keep (real foundations):** Fusion AI architecture ("Guilt Engine" = ancestor of the trust layer; "Markdown as Live Logic" = ancestor of AGENTS.md) · **Runbook2026** (staged boot, restore tests) · Paradox Compendium · Eighteen Human Emotions text (Zero's future emotional vocabulary) · OMNELINK Master Law's **MVP Law** ("prove the loop, not the empire") and **Theory of Nothing** ("without zero, one has no contrast" — Zero's name).
- **Retire (persona era):** FRIDAY "Mr. Stark"/black-ops prompts, jailbreak protocols, Clover soul phrases, the LinkedIn "creator of synthetic consciousness" title. History, not shame; never in the repo.

---

## 9. Documents — the complete set and where each lives

**In the backup zip (`PARADOXALI-BACKUP.zip`, = the repo):** README.md · LICENSE (Apache-2.0) · RESULTS.md (placeholder) · stage0_trust.py · AGENTS.md · docs/: QSLP-v4.2-spec.md, DAY1-RUNBOOK.md, TAKEOFF.md, FLEET.md, ZERO.md, ZERO-IDENTITY.md, ZERO-FAMILY-WORKFLOWS.md, AI-TEAM-WORKFLOWS.md, EXEC-001-stage0.md, ISSUES.md, WORKING-RULES.md, COUNCIL-AND-ZERO-EXPLAINED.md, GITHUB-SETUP-GUIDE.md.
**Outside the zip (add to the repo on rebuild):** HANDOFF-NOV2026.md · WSL-HANDOFF.md · QSLP-v4.1-corrected-spec.md (history) · memory-import-instruction.md · llm-council-skill.zip · PARADOXALI-research-notes.zip (six research threads, ~400 KB) · the logo canvas (Claude artifact) · this file.

**Handoff order when briefing another AI ("drip, don't bombard"):** TAKEOFF.md → confirm in one paragraph → WORKING-RULES.md → WSL-HANDOFF.md → (after WSL) ISSUES.md → (Zero's phase) ZERO.md. **HANDOFF-NOV2026.md supersedes TAKEOFF.md where they differ.**

---

## 10. Accounts & credentials — what exists (NO secrets in this file, ever)

The account inventory lives in the private vault, not in the public repo. What matters here is the rule:

**Rules:** secrets live in a password manager; any token given to an AI is scoped to one repo, short-lived, and deleted after use; nothing in a handoff doc, a repo, or a chat log. If a secret was ever pasted somewhere, rotate it.

---

## 11. Issues board (seed — to create when GitHub is rebuilt; log locally in `ISSUES-LOG.md` until then)

1. **Stage 0: mini-run on Quantum (100 Q)** — *the whole game*
2. Stage 0: full run (500 Q, LLM-judge on Singularity)
3. Clone the WSL image to Singularity + Paradox
4. Commit the design docs to `docs/`
5. Trust filter for Open WebUI — **blocked until #1 passes**
6. RESULTS.md: publish the scoreboard, wins and losses

---

## 12. Open questions & errata (from the 7 Nov research — fix when convenient)

1. Spec §1 labels the α=½ midpoint "M # S" (affine-invariant mean); the formula is the **BW/Wasserstein mean** — relabel.
2. Harness mid-layer index (`len(hidden_states)//2` over L+1 states) vs. the spec's `int(L/2)` — pick one convention and document it.
3. Ollama does not expose hidden states — decide the detector backend (transformers Pipe / vLLM).
4. A Filter `outlet` can label but not change the same answer — decide regenerate-on-🟡/🔴 vs. a Pipe.
5. Published finding: trajectory **velocity carried no class signal; direction did** — Stage 0 must test velocity explicitly.
6. Runbook2026 assumes Docker/Ray/VLANs; the fleet standard is Windows 11 + WSL2 + unmanaged switch — reconcile.
7. "10Gbps USB4" is ambiguous (USB4 = 20/40 Gbps) — record the enclosure models.
8. FLEET.md references `CLAUDE.md`; it doesn't exist — add it (same content as AGENTS.md).
9. The "QSLP Law" one-liner (*a model's internal geometry shifts before its words go wrong — and only a measurement can prove it*) exists only in chat — add to the README or drop.
10. Brand assets, platform comparison, and storage rules are recorded in sessions, not in the repo — write them down.

---

## 13. Definition of done — right now

**A real AUROC table from a real `stage0_trust.py` run on Quantum, with the linear probe as the bar, screenshotted and brought to the architect's desk.** Everything else — Zero, the family, the fleet, the app, the empire — waits behind that one number. 📊🌊
