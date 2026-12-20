# TAKEOFF — 14 December 2026 — restart PARADOXALI from zero, with any AI
**Purpose:** if the Claude account (or any AI account) is lost, this file + this repo are enough to restart the whole project with a fresh assistant in 15 minutes. Nothing that matters lives only in a chat.
**Owner:** Alexander (@PARADOXALI) · **Written by:** Claude (architect), 14 Dec 2026

---

## 0. The 15-minute restart (do these in order)

1. **New AI account** (Claude, or whichever). Create a **Project** named `PARADOXALI`.
2. **Instructions box** → paste all of [`CLAUDE-PROJECT-INSTRUCTIONS.md`](CLAUDE-PROJECT-INSTRUCTIONS.md). That file *is* the brain: roles, rules, status, fleet, open decisions, what never to do.
3. **Context / knowledge** → connect this repo `github.com/PARADOXALI/paradoxali` (install the Claude GitHub App on it → *Only select repositories* → `paradoxali`). Everything else the AI needs is in `docs/`.
4. **Test question:** *"Who are you in this project, what is my one open job, and how do you work with me?"* Correct answer names: architect + audit gate · Stage 0 on Quark via `HANDOFF-CHATGPT-QUARK-DEC10.md` · one step per message · Rule Zero · the team roles.
5. **ChatGPT / Codex side:** paste `CHATGPT-CUSTOMIZATION` boxes (kept in the private vault, not here) and `HANDOFF-CHATGPT-QUARK-DEC10.md`.

That's the whole restart. The old chats are history; the repo is the memory.

## 1. What is where

| What | Where | Public? |
|---|---|---|
| Code + harness + spec + all design docs | this repo, `docs/` | yes |
| The AI's brain (project instructions) | `docs/CLAUDE-PROJECT-INSTRUCTIONS.md` | yes |
| Current mission (Mac runbook + device patch) | `docs/HANDOFF-CHATGPT-QUARK-DEC10.md` | yes |
| The full Sep→Nov story | `docs/TOTAL-HANDOFF.md` | yes (account inventory removed) |
| The long reference | `docs/PARADOXALI-SYSTEM-GUIDE.md` | yes |
| Open jobs | GitHub issues #1, #2, #3 | yes |
| Problems log | `ISSUES-LOG.md` | yes |
| Owner's working profile card, ChatGPT customization text, CV files, account inventory, backup zip | **private vault** (OneDrive `PARADOXALI-VAULT`) — download them from the chat before deleting any account | no |
| Secrets, tokens, passwords | password manager only. Never in a repo, doc, or chat | no |

## 2. How the owner works (the rules every new AI must follow from message one)
1. **One step per message.** Give one instruction, stop, wait for the pasted screen.
2. **Stupidly simple.** Numbered 1-2-3-4, bold keywords, chronological. No walls of text.
3. **Never assume a step worked.** Ask for the paste.
4. **No rushing.** No clock. Three days is fine.
5. **Side quests happen** (hardware, Intune, tools). One sentence back to the open job, then answer briefly.
6. **Honesty over hype.** Rule Zero: nothing is "working" until it beats a linear probe + token entropy on AUROC on a real model. Bad numbers are results. No flattery.
7. **Language:** answer in the language he writes (English / Hebrew).
8. **Coding:** low-to-medium — exact copy-paste commands, say which app/window, one line on what it does. **Markdown:** he knows it by heart; use it freely. He likes patience, chronologies, and everything working "like 1, 2, 3, 4".
9. **Work profile only.** Nothing personal or medical in any document, ever.
10. **He decides. He merges.** AIs propose and build; he is the only approval button.

## 3. The team (fixed lanes)
ChatGPT = foreman (plans the session) · Codex = the only builder (runs code on his machines; branches + PRs, never pushes to `main`; never edits `stage0_trust.py` logic without an issue + approval) · Claude = architect + audit gate + council + GitHub · Gemini = reader (papers/math, memos ≤300 words) · Codex + Playwright = test pilot (Phase 2 UI), Claude reviews · Copilot = optional autocomplete only · Cowork = docs/formatting. **The repo is the message bus.**
Triggers: `council this: …` → five advisors (Contrarian, First Principles, Expansionist, Outsider, Executor) + chairman verdict · `Architect review: <PR + scoreboard + claim>` → ✅ / 🔧 / ❌ · `Reader memo: …` · `handoff to <AI>` → dated file.

## 4. Status on 14 Dec 2026 (facts)
- **Project:** THEORY. **Zero runs. Zero measured results.** Spec v4.2 is current; no v4.3 exists.
- **Repo:** 24 files, 4 commits, issues #1–#3 open. Claude GitHub App installed → Claude pushes without tokens.
- **The gate:** Stage 0 on **Quark** (MacBook Pro M4 Pro, 24 GB, Apple Silicon) — Mac needs a reinstall first, then ~20 GB free + Wi-Fi. Then the 8 steps. WSL on Quantum deferred.
- **Mac mini M4 = Atom (named 16 Dec):** has a slot; waits for a bigger (8-port 2.5GbE) switch; future home of Zero. Not needed before scoreboard #1.
- **Email (14 Dec):** verified healthy at Microsoft; Outlook on the web opens. The renamed Google account is a spare key only. **No account deletions.**
- **Antigravity retired (14 Dec).** Test pilot = Codex + Playwright (Phase 2).
- **Fleet trimmed (19–20 Dec):** Entropy given to family; Corsair 9000D build and NUC swarm dropped; one NUC parked as optional. Fleet = Quark, Atom, Quantum, Singularity, Paradox, Nexus.
- **Zero naming (14 Dec):** product under PARADOXALI — `PARADOXALI/zero`, `zero.paradoxali.com`. No separate org.
- **Pending decisions (council 10 Dec, need the owner's letter-by-letter approval):** A calibration-as-promise · B Zero = observer first · C lead-time metric · D catches + false alarms on every scoreboard · E README identity line + "small local LLMs" niche.
- **Field position (29 Nov review):** linear probe is the bar (~0.90–1.00 paired, ~0.75–0.89 live); direction beats velocity; external observers work (Oct 2026); spectral methods add 1–3 points. Details in `CLAUDE-PROJECT-INSTRUCTIONS.md` §6.

## 5. Accounts — what a new AI needs to know (no secrets)
- GitHub `PARADOXALI` — alive. Linking any AI to it = install that AI's GitHub App on the one repo. Tokens, if ever: single-repo, 1-day, deleted after.
- Microsoft 365 Business Premium — identity (Entra ID), devices (Intune), vault (OneDrive). The owner is Global Admin on **Nexus**.
- If an AI account is tied to an email that stops working: **fix the email from the admin center on Nexus first** (user status, license, sign-in logs, Conditional Access). Deleting an AI account loses its memory and chats — never its work, because the work is here.

## 6. The one open job (unchanged since 10 Dec)
**Quark: reinstall → 20 GB free → Wi-Fi → `python3 --version` → venv → install → MPS check → clone → device patch PR (#2) → `stage0_trust.py --k-samples 5` → scoreboard → Architect review (#1).** Everything else waits behind it. No clock. 🌊
