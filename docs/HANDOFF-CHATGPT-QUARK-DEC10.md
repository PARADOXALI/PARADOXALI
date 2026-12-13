# HANDOFF → ChatGPT + Codex — 10 December 2026 (rev. 11 Dec: GitHub is back) — "Quark"
**From:** Claude (architect) · **Owner:** Alexander
**Supersedes:** §3 (the mission order) of `HANDOFF-CHATGPT-NOV14.md`. Everything else there still stands.

---

## 0. The three rules that never change
1. **One step per message.** One instruction, wait for the screen output, then the next.
2. **Stupidly simple, numbered 1-2-3-4, chronological.** No walls of text.
3. **Never assume a step worked.** Ask him to paste the screen.

## 1. Roles (unchanged)
- **ChatGPT** = the working chat. Plan, explain, keep the session on the one open job.
- **Codex** = the only builder. Hands on the machine. Fix environment errors freely. **Never edit `stage0_trust.py` logic** — the one exception is the device patch in §4, with Alexander's approval. Build nothing beyond the mission.
- **Claude** audits everything (scoreboards, diffs, errors). **Alexander is the only approval button.**

## 2. What changed since 14 Nov
| Item | State |
|---|---|
| **New machine: Quark (Qk)** | MacBook Pro, **M4 Pro, 24 GB unified memory**, macOS. Apple Silicon → PyTorch runs on the GPU via **MPS**. No WSL, no CUDA, no drivers. |
| **New machine: Mac mini M4** | Memory not yet checked (16 / 24 / 32). **Parked.** Future always-on server for Zero. Not part of this mission. |
| **The gate** | **Stage 0 now runs on Quark.** WSL on Quantum is deferred — not cancelled, just no longer the road to scoreboard #1. |
| Project | Still THEORY. Zero runs. Zero measured results. |
| GitHub | **Alive again (11 Dec):** `github.com/PARADOXALI/paradoxali` — public, 1 commit (Sep), 7 files: README, LICENSE, RESULTS.md, `stage0_trust.py`, `docs/QSLP-v4.2-spec.md`, `docs/DAY1-RUNBOOK.md`, `.gitignore`. **Commit #2** (the 13 newer docs + this handoff + `ISSUES-LOG.md`) is Claude's job, pending. `PARADOXALI-BACKUP.zip` = backup, no longer the repo. **`git clone` works.** |
| Spec | **v4.2 is current.** There is no v4.3. Do not invent one. |

## 3. The mission on Quark — in order, one step at a time
All commands run in **Terminal** on Quark. Each line below = one message from ChatGPT, then wait for the paste.

1. **Python check**
   `python3 --version`
   Need **3.10 or newer**. If it says "command not found" or opens an install prompt → accept the Xcode Command Line Tools install, wait, run again.

2. **Folder + virtual environment**
   `mkdir -p ~/PARADOXALI-LAB && cd ~/PARADOXALI-LAB`
   `python3 -m venv .venv`
   `source .venv/bin/activate`
   Pass = the prompt now starts with `(.venv)`.

3. **Install**
   `pip install --upgrade pip`
   `pip install torch transformers datasets scikit-learn accelerate tqdm`
   Takes a few minutes. Pass = ends without "ERROR".

4. **GPU check (the Mac version of the CUDA check)**
   `python -c "import torch; print(torch.backends.mps.is_available())"`
   Pass = prints **`True`**. If `False` → paste to Claude before going on.

5. **Get the repo onto Quark**
   `cd ~/PARADOXALI-LAB && git clone https://github.com/PARADOXALI/paradoxali PARADOXALI && cd PARADOXALI && ls`
   Pass = `stage0_trust.py` is in the list. (If `git` asks to install Command Line Tools → accept, wait, run again.)

5b. **Open the 3 GitHub issues** (Codex, once, from Quark — Claude cannot reach the GitHub API from its workspace)
   `brew install gh` (if missing) → `gh auth login` (browser, sign in as PARADOXALI) → then:
   `gh issue create -R PARADOXALI/paradoxali -t "Stage 0: mini-run on Quark (100 Q) → first AUROC scoreboard" -b "The one open job. Machine: Quark (MacBook Pro M4 Pro, MPS). Runbook: docs/HANDOFF-CHATGPT-QUARK-DEC10.md, 8 steps, one per message. Depends on #2. Command: caffeinate -i env PYTORCH_ENABLE_MPS_FALLBACK=1 python stage0_trust.py --k-samples 5. Deliverable: scoreboard as a comment here + stage0_results/ on branch stage0-run-1 -> PR. Done when Claude has audited it. Bad numbers are still results."`
   `gh issue create -R PARADOXALI/paradoxali -t "stage0_trust.py: device fallback cuda → mps → cpu" -b "Environment-only patch, exact diff in docs/HANDOFF-CHATGPT-QUARK-DEC10.md §4. Codex: branch quark-mps -> PR. No other change to the file. Alexander merges."`
   `gh issue create -R PARADOXALI/paradoxali -t "Spec errata → v4.3 (after scoreboard #1)" -b "Known: §1 BW midpoint mislabeled 'M # S'; harness vs spec mid-layer index off by one; Ollama exposes no hidden states (observer-model route). Claude writes v4.3 only after #1 has a scoreboard. Do not touch before."`
   Pass = three issue URLs printed. (If `gh` is a hassle: Alexander pastes the same three in the GitHub app. Not a blocker either way.)

6. **Device patch** — Codex: `git checkout -b quark-mps`, apply §4 exactly, commit, open a **PR** titled `Stage 0: device fallback cuda → mps → cpu`. Alexander reviews the diff and merges. **Never push to main.** Nothing else in the file changes.

7. **Run Stage 0**
   `caffeinate -i env PYTORCH_ENABLE_MPS_FALLBACK=1 python stage0_trust.py --k-samples 5`
   (After the PR is merged: `git checkout main && git pull` first. `caffeinate` stops the Mac from sleeping mid-run. First run also downloads the model, ~3 GB, and TriviaQA — needs Wi-Fi and patience. Keep the laptop plugged in.)

8. **Deliver**
   Screenshot the scoreboard on screen + the `stage0_results/` folder → **"Bring it to Claude for Architect review."** Codex also commits `stage0_results/` + a one-line entry in `RESULTS.md` on a branch `stage0-run-1` → PR. Claude reviews, Alexander merges.

Everything else — UI, Zero, features, curvature/variance features, v4.3 — waits behind step 8 and Claude's audit.

## 4. The device patch (the only allowed edit to `stage0_trust.py`)
Replace the block at the current lines 162–172:

```python
    device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cpu":
        print("[warn] no CUDA detected — will run on CPU (slow but works).")

    print(f"[1/4] loading model: {args.model}")
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        torch_dtype=torch.float16 if device == "cuda" else torch.float32,
        device_map=device,
    )
```

with:

```python
    if torch.cuda.is_available():
        device = "cuda"
    elif getattr(torch.backends, "mps", None) is not None and torch.backends.mps.is_available():
        device = "mps"
    else:
        device = "cpu"
    if device == "cpu":
        print("[warn] no GPU detected — will run on CPU (slow but works).")
    else:
        print(f"[info] device: {device}")

    print(f"[1/4] loading model: {args.model}")
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(
        args.model,
        torch_dtype=torch.float16 if device in ("cuda", "mps") else torch.float32,
    )
    model.to(device)
```

That is the whole patch. The rest of the file already moves tensors to CPU before NumPy (`.float().cpu().numpy()`), so nothing else needs touching.

## 5. Mac gotchas (so nobody panics)
- A warning about `TOKENIZERS_PARALLELISM` is harmless.
- An error containing **"not implemented for MPS"** → make sure the run command includes `PYTORCH_ENABLE_MPS_FALLBACK=1` (step 7 does). If it persists, paste to Claude.
- macOS may ask for permissions (folder access) the first time. Allow.
- If the download stalls, just run step 7 again — it resumes.

## 6. Do NOT
- Do not push WSL steps now. Quantum waits.
- Do not add the curvature / variance-slope features yet — Claude specs them **after** scoreboard #1.
- Do not touch the switch, the NUC, the DAS boxes, or the Mac mini in this mission.
- Do not attribute any AUROC number to PARADOXALI before the run exists.

## 7. Logging
Every real problem = one line in `ISSUES-LOG.md` (in the repo, after commit #2): `- [date] PROBLEM: … → FIX: … → STATUS: closed`. GitHub Issues #1–#3 (opened by Claude) are the message bus: comment there when a step is done.

## 8. Definition of done
A real AUROC scoreboard from a real run on **Quark**. Nothing else counts. 📊
