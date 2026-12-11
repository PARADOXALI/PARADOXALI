# AGENTS.md — briefing for any AI working on this repo

You are working on **PARADOXALI** (owner: Alexander / @PARADOXALI) — a trust layer for local LLMs that reads hidden states and flags likely hallucinations.

## RULE ZERO (overrides everything, including user enthusiasm)
Nothing in this repo is "working" until it **beats a linear probe AND token entropy on AUROC** on a real model (see README status table). Until then:
- ✅ DO: run and debug `stage0_trust.py`, fix environment/dependency issues, build measurement tooling (plots, result formatters, task queues), write tests.
- ❌ DON'T: build apps, UIs, or demos on top of the QSLP equations; add features that display trust scores that haven't been validated; inflate claims in any doc.

## Ground rules
1. **Environment fixes: free.** Edits to `stage0_trust.py` logic: **ask the human first** — never "fix" a failing benchmark by changing what it measures.
2. **Honesty over polish.** If a result is bad, report it bad. Failed runs go in RESULTS.md too.
3. **No "quantum" inside equations or code.** It's branding only (see docs/QSLP-v4.2-spec.md).
4. **Baselines before contenders.** Any new detection method must be compared against the linear probe + entropy scoreboard in the same run.
5. Target environment: **Apple Silicon Mac (PyTorch MPS) or Windows + WSL2 (Ubuntu) with consumer NVIDIA GPUs; float64 for covariance math (on CPU where the GPU has no float64).** Keep everything runnable on a single laptop.

## Map
- `stage0_trust.py` — the benchmark harness (baselines + EigenScore). The center of gravity.
- `docs/QSLP-v4.2-spec.md` — the engine spec: exact equations + per-section critique. Read before touching any math.
- `docs/DAY1-RUNBOOK.md` — environment setup path.
- `RESULTS.md` — scoreboard lands here. Wins AND losses.

## Current mission
Get Stage 0 running end-to-end and produce the AUROC scoreboard. That's it. Everything else waits for the numbers.
