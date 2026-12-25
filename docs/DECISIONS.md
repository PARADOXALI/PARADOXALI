# DECISIONS.md — the decision log (chronological)

One line per decision that changed the plan. Newest at the bottom. If it isn't here, it isn't decided.

| Date | Decision | Where it lives |
|---|---|---|
| 2026-09 | Product = **trust layer / judge** for local LLMs, not a standalone synthetic AI. Rule Zero governs. | README, AGENTS.md |
| 2026-09 | Engine spec corrected v4.0 → v4.1 → **v4.2** (council review per section). "Quantum" = branding only. | docs/QSLP-v4.2-spec.md |
| 2026-09 | Stage 0 harness written: linear probe + entropy + NLL baselines, EigenScore contender. | stage0_trust.py |
| 2026-10 | Vault = **OneDrive `PARADOXALI-VAULT`**. DAS boxes: plain volumes, no RAID over USB. | docs/TOTAL-HANDOFF.md |
| 2026-11-07 | Field review: linear probe is the bar; velocity trigger is the contender; covariance memory tested once, cut if it loses. | docs/TOTAL-HANDOFF.md |
| 2026-11-14 | Division of labor fixed: ChatGPT foreman · Codex only builder · Claude architect/audit/council/GitHub · Gemini reader. Repo = message bus. | docs/AI-TEAM-WORKFLOWS.md |
| 2026-11-29 | Field update: external observers work (Oct 2026 papers) → observer-first architecture for Zero; Stage 1 adds curvature + variance slope + **lead time**. | docs/CLAUDE-PROJECT-INSTRUCTIONS.md §6 |
| 2026-12-10 | **Quark** (MacBook Pro M4 Pro) runs Stage 0 first; WSL on Quantum deferred. Mac mini parked as Zero's future home. | docs/HANDOFF-CHATGPT-QUARK-DEC10.md |
| 2026-12-10 | Council upgrades **A–E** proposed (calibration promise, observer-first, lead time, catches+false alarms, identity line). **Pending owner approval.** | docs/CLAUDE-PROJECT-INSTRUCTIONS.md §7 |
| 2026-12-11 | GitHub account found intact; repo recovered. Commit #2 synced all design docs. | ISSUES-LOG.md |
| 2026-12-13 | Claude GitHub App installed → Claude pushes without tokens; issues #1–#3 opened; Claude Project briefed from the repo. | ISSUES-LOG.md |
| 2026-12-14 | Email verified healthy at Microsoft; Google account = spare key; **no account deletions**. | ISSUES-LOG.md |
| 2026-12-14 | **Antigravity retired.** Test pilot = Codex + Playwright (Phase 2), Claude reviews. | docs/FLEET.md, docs/AI-TEAM-WORKFLOWS.md |
| 2026-12-14 | **Zero lives under the brand**: `PARADOXALI/zero`, `zero.paradoxali.com`. No separate org. | docs/ZERO.md |
| 2026-12-16 | Mac mini named **Atom** (At). Quark = Stage 0 lab, Atom = Zero's server. One builder per machine. | docs/FLEET.md |
| 2026-12-16 | **No builder bake-off. Codex is the builder on every machine** (Quark now, Atom later). Antigravity stays retired. Claude + Codex work through the repo: issue → branch → PR → Claude review → owner merges. | docs/AI-TEAM-WORKFLOWS.md |

| 2026-12-19 | **Tool diet:** Slack dropped (the repo is the notice board); GitHub Pro and Copilot Pro+ dropped (public repo needs neither; Claude reviews PRs). Team = ChatGPT · Codex · Claude · Gemini. | docs/FLEET.md, docs/AI-TEAM-WORKFLOWS.md |
| 2026-12-19 | **Pace rule:** nothing is due; one side quest per week, max; stop when it stops being interesting. The repo is the memory, so pausing costs nothing. | docs/WORKING-RULES.md |

| 2026-12-19 | **Entropy leaves the fleet** (given to family). Nexus governs alone; vault redundancy = OneDrive. Retire from Intune/Entra and reset before handover. | docs/FLEET.md |

| 2026-12-20 | **9000D build and NUC swarm dropped** (too heavy for spring 2027). One NUC 15 Plus stays parked, optional, unscheduled. Fleet = Quark · Atom · Quantum · Singularity · Paradox · Nexus. | docs/FLEET.md |

| 2026-12-24 | 8-port 2.5GbE switch bought; Atom gets wired when it arrives. Atom = the cluster master, from scoreboard #1 on. | docs/FLEET.md |
| 2026-12-25 | **Equation takeoff written** (`EQUATION-TAKEOFF-DEC25.md`). No v4.3 exists; it is written after scoreboard #1 (draft on a branch allowed on request). v4.2 = the Zero Equation. | docs/EQUATION-TAKEOFF-DEC25.md |

**Still the one open job:** Stage 0 on Quark → scoreboard #1 → Architect review. 🌊
