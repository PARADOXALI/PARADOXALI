# PARADOXALI — Execution Plan: Stage 0

**Document:** EXEC-001 · **Owner:** Alexander · **Status:** Active
**Objective:** Produce the Stage 0 AUROC scoreboard on ROG-QU ("Quantum").

> **Rev. 11 Dec 2026:** Stage 0 now runs first on **Quark** (MacBook Pro, M4 Pro, 24 GB) — no WSL needed. Current runbook: [`HANDOFF-CHATGPT-QUARK-DEC10.md`](HANDOFF-CHATGPT-QUARK-DEC10.md). The WSL sequence below is kept for Quantum later. Roles, scope and governance are unchanged.
**Definition of Done:** AUROC results table from a completed `stage0_trust.py` run, submitted for architect review.

---

## 1. Task Assignments

| # | Actor | Responsibility | Deliverable | Est. |
|---|-------|----------------|-------------|------|
| 1 | **Alexander** (Owner) | Enable WSL2 on Quantum: PowerShell (Administrator) → `wsl --install` → restart → create Ubuntu user | Working Ubuntu environment | 15 min |
| 2 | **Codex** (Executor) | Environment setup and benchmark execution per TAKEOFF.md: dependencies, repository clone, `stage0_trust.py` run. Authorized to resolve environment errors autonomously. **Not** authorized to modify benchmark logic without owner approval | Completed run + scoreboard output | 30–60 min |
| 3 | **Claude** (Architect) | Review submitted results against `docs/QSLP-v4.2-spec.md` and Rule Zero; diagnose any blocking errors escalated by Owner | Audit verdict: approve / fix / reject | On submission |

## 2. Out of Scope (this cycle)

- All non-Quantum machines (Singularity, Paradox, Nexus, Entropy, NUC)
- All secondary tooling (Docker, Tailscale, Intune, Antigravity, Gemini, Copilot, Cowork)
- Phase 2 items (UI filter, demo, fleet networking)

No exceptions during this cycle. Scope changes require a completed Stage 0.

## 3. Execution Sequence

```
Step 1 — Owner:   wsl --install  →  restart  →  Ubuntu user created
Step 2 — Owner:   npm install -g @openai/codex  →  codex  →  login
Step 3 — Owner:   paste TAKEOFF.md  →  instruct: "Execute the mission"
Step 4 — Codex:   dependencies → clone → python stage0_trust.py
Step 5 — Owner:   screenshot scoreboard → submit to Architect
Step 6 — Claude:  audit → verdict
```

## 4. Escalation Protocol

| Event | Action |
|---|---|
| Environment error Codex resolves | No action — logged in session |
| Error Codex cannot resolve | Screenshot → escalate to Architect |
| Codex proposes changing `stage0_trust.py` logic | **Halt** → Owner approval required |
| Scoreboard produced | Submit to Architect for audit |

## 5. Governance

- **Rule Zero:** no component is considered functional until it exceeds the linear-probe and token-entropy baselines on AUROC, on a real model, on held-out data.
- **Review chain:** Codex builds → Claude audits → Owner decides. No self-review.
- **Reporting standard:** results reported as measured. Negative results are valid deliverables.

---

**Next status update expected:** scoreboard screenshot or escalated error.
