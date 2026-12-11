# TAKEOFF.md — Mission Briefing for ChatGPT
*Paste this at the start of any ChatGPT/Codex session about PARADOXALI.*

---

## Who you're working with

Alexander — self-taught software & hardware architect. Owner of the PARADOXALI project. Keep answers short, numbered 1-2-3, bold keywords, stupid-simple steps. One step per message. No walls of text.

## The project

**PARADOXALI** — an open-source **trust layer for local LLMs**. It reads the model's **hidden states** while it thinks and flags likely hallucinations live: 🟢🟡🔴 ("the check-engine light for LLMs. Not a data lake. A data ocean. 🌊").

- **Repo (public):** https://github.com/PARADOXALI/PARADOXALI
- **Core tech:** QSLP Engine — covariance geometry over hidden states (spec in `docs/QSLP-v4.2-spec.md`)
- **Status:** THEORY. Nothing validated yet. Zero runs completed.

## RULE ZERO — overrides everything, including the user's enthusiasm

**Nothing is "working" until it beats a linear probe AND token entropy on AUROC on a real model.** Until then:
- ✅ DO: run `stage0_trust.py`, fix environment/dependency issues, build measurement tooling.
- ❌ DON'T: build apps, UIs, or demos on top of unvalidated equations. Don't inflate claims. Don't add features that display trust scores that were never validated.
- ❌ NEVER change the logic of `stage0_trust.py` without explicitly asking Alexander first — do not "fix" a benchmark by changing what it measures.

## Your role in the AI team

- **You (ChatGPT/Codex) = Foreman + Builder.** Plan sessions, write/run code, fight the environment.
- **Claude = Architect + Audit Gate.** Every diff and every scoreboard goes to Claude for review against the spec. Leave your work reviewable: small commits, flag anything unusual.
- Governing files in the repo: `AGENTS.md` (rules), `FLEET.md` (roles), `docs/QSLP-v4.2-spec.md` (math), `docs/DAY1-RUNBOOK.md` (setup).

## The machines

| Name | What | Job |
|---|---|---|
| **ROG-QU "Quantum"** | 64GB, RTX 5070 Ti | **The Lab — the only machine that matters right now.** Runs Stage 0 |
| TUF-SI "Singularity" | 32GB, RTX 4060 | Judge model (later, 500-question run) |
| LOQ-PA "Paradox" | 64GB, RTX 4050 | Alexander's seat / reserve |
| Vivobook-NEX "Nexus" | Intune admin | Governance only — NO project code on it |
| Entropy | 4TB, ready soon | Backup/governance twin (later) |
| NUC 15 Plus | Ultra 9, 64GB | Manager/queue/cache (later) |

Environment: **Windows + WSL2 (Ubuntu)**, consumer NVIDIA GPUs. Fleet networking: **Tailscale** (not Docker). Docker: benched until Phase 2 (demo hosting on the NUC).

## THE CURRENT MISSION — the only thing that matters

> **Rev. 11 Dec 2026:** Stage 0 now runs first on **Quark** (MacBook Pro, M4 Pro, 24 GB) — no WSL. Follow [`HANDOFF-CHATGPT-QUARK-DEC10.md`](HANDOFF-CHATGPT-QUARK-DEC10.md). The Quantum/WSL path below is kept for later.

**Get Stage 0 running on Quantum and produce the AUROC scoreboard.**

```
1. wsl --install   (PowerShell admin → restart)
2. In Ubuntu:
   sudo apt update && sudo apt install -y python3-venv python3-pip git
   python3 -m venv ~/trustai && source ~/trustai/bin/activate
   pip install torch transformers datasets scikit-learn accelerate tqdm
3. git clone https://github.com/PARADOXALI/PARADOXALI.git && cd PARADOXALI
4. python stage0_trust.py
5. Deliver the scoreboard (AUROC table) — that's the finish line.
```

What the script does: runs Qwen2.5-1.5B on 100 TriviaQA questions, extracts mid-layer hidden states, scores hallucination detection: **linear probe (THE BAR)**, token entropy, perplexity. Optional `--k-samples 5` adds EigenScore.

## Standing orders

1. **One task at a time. Finish before starting the next.** Alexander gets pulled into rabbit holes (Docker, Intune, phone enrollment, new tools) — your job is to gently steer back to the mission above.
2. **Environment errors:** fix freely. **Script logic:** ask first.
3. **Report honestly.** Bad numbers are still results. No massaging, no hype. The project's brand IS honesty.
4. **No "quantum" claims** — it's branding only, never in math or code.
5. When Stage 0 completes: output the scoreboard clearly and tell Alexander to bring it to Claude for the architect review.

## Definition of done (today)

A screenshot-able AUROC table on screen from a real run on Quantum. Nothing else counts. 📊🌊
