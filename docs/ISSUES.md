# ISSUES.md — GitHub Issues Workflow + Seed Board
**Repo:** github.com/PARADOXALI/PARADOXALI · **Owner:** Alexander · **Executor:** Codex

---

## How issues work here

1. **One issue = one small job.** Evening-sized. If it needs a weekend, split it.
2. **Who opens:** Alexander (or Claude drafts → Alexander pastes → or Codex creates on command).
3. **Who executes:** Codex — `Execute issue #N. Follow AGENTS.md. Open a PR, don't push to main.`
4. **Who closes:** GitHub, automatically — the PR description says `closes #N`; merge = closed.
5. **Who merges:** Alexander only, after Claude's audit (`Architect review: <PR link>`).

## Labels (only these four)

| Label | Meaning | Codex may touch? |
|---|---|---|
| `stage0` | Benchmark runs and results | ✅ run only — never edit benchmark logic |
| `build` | Code / environment / features | ✅ |
| `docs` | Documentation | ✅ |
| `bug` | Something broke | ✅ |

## Rules

- **Blocked issues say so in the title.** `(blocked until #1 passes)` is a Rule Zero gate the board enforces by itself.
- **Every real problem becomes an issue — even solved ones.** "CUDA not visible → fixed by driver update" = one closed issue. A living repo has closed issues.
- **No feature issue may display a confidence score until a `stage0` issue has a passing scoreboard.**

---

## Seed board — paste these (or tell Codex: "create these 6 issues")

### #1 · `Stage 0: mini-run on Quark (100 Q)` · label: `stage0`
*(Rev. 11 Dec 2026: Quark, the MacBook Pro M4 Pro, replaces Quantum for this first run — see `HANDOFF-CHATGPT-QUARK-DEC10.md`.)*
Run `python stage0_trust.py --k-samples 5` on Quark (MPS GPU). Post the AUROC scoreboard (linear probe / token entropy / perplexity / EigenScore if `--k-samples 5`) as a comment. Attach `stage0_results/scoreboard.json`.
**Done when:** scoreboard comment exists and Claude has audited it.

### #2 · `Stage 0: full run (500 Q, LLM-judge labels)` · label: `stage0`
Scale to 500 TriviaQA questions. Fan generation across Quantum + Paradox via Tailscale; Singularity runs a 7B judge model to label correctness (replaces alias matching). Publish the scoreboard to `RESULTS.md`.
**Done when:** RESULTS.md has the table, wins and losses included.

### #3 · `Clone the WSL environment to Singularity + Paradox` · label: `build`
On Quantum: `wsl --export Ubuntu quantum-wsl.tar`. On each target: `wsl --import`. Verify `torch.cuda.is_available()` = True on both.
**Done when:** both machines run `stage0_trust.py --n 5` successfully.

### #4 · `Commit design docs to docs/` · label: `docs` — **done 11 Dec 2026 (commit #2)**
Add: `FLEET.md`, `ZERO.md`, `ZERO-FAMILY-WORKFLOWS.md`, `AI-TEAM-WORKFLOWS.md`, `EXEC-001-stage0.md`, `TAKEOFF.md`, `ISSUES.md`. Link them from the README's Documentation section.
**Done when:** all files are in `docs/` and README links resolve.

### #5 · `Trust filter for Open WebUI (blocked until #1 passes)` · label: `build`
Open WebUI Filter plugin that reads the winning detector's score per message and renders 🟢🟡🔴. Detector name + AUROC must be stated in the plugin's README.
**Done when:** a real chat shows the badge from a measured score — Claude audit required before merge.

### #6 · `RESULTS.md: publish scoreboard + honest notes` · label: `docs`
Format the Stage 0 results (Cowork may draft). Include: model, dataset, N, each detector's AUROC, what lost and why.
**Done when:** a stranger can read RESULTS.md and know exactly what was measured.

---

## The queue, in one line

**#1 is the whole game.** #3 and #4 can run in parallel with it. #2, #5, #6 wait behind it. 📊🌊
