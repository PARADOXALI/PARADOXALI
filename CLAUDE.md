# CLAUDE.md — brief for Claude (and any coding agent) in this repo

Read [`AGENTS.md`](AGENTS.md) first. It is the contract. This file only adds what Claude needs.

## Rule Zero
Nothing in this repo is "working" until it **beats a linear probe AND token entropy on AUROC** on a real model, on held-out data. Until then every number is a baseline, every equation is theory, and every status line says so.

## Roles (Dec 2026)
- **ChatGPT** = foreman: plans the session, one step per message.
- **Codex** = the only builder: hands on the machines. Branches + PRs, never pushes to `main`.
- **Claude** = architect + audit gate: reviews every diff and scoreboard, runs the council, manages GitHub.
- **Alexander** = the only merge button.

## Hard rules for any agent
1. Never edit the logic of `stage0_trust.py` without an issue and an approval. Environment fixes (device selection, paths, installs) are fine, as a PR.
2. Never attribute an AUROC number to PARADOXALI before a run exists. Baselines are baselines.
3. "Quantum" in any name is branding only — never physics, never in an equation.
4. Secrets never go in this repo, in docs, or in chat logs.
5. Every real problem = one line in `ISSUES-LOG.md`.

## The one open job
Stage 0 on **Quark** (MacBook Pro, M4 Pro) → `stage0_trust.py --k-samples 5` → first scoreboard → Architect review. Runbook: `docs/HANDOFF-CHATGPT-QUARK-DEC10.md`. Everything else waits behind it.
