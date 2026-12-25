# QUARK SETUP MANUAL — the MacBook Pro, from box to Stage 0
**Machine:** Quark = MacBook Pro, M4 Pro, 24 GB · **Role:** the Stage 0 machine. Nothing else.
**Date:** 25 December 2026 · **Written by:** Claude (architect) · **Owner:** Alexander
**How to use this:** one step at a time. Each step has **Do → See → If not**. Don't move on until you **See** it. Technical steps are in English on purpose.
**Who does what:** you do Part A–B with your hands. Part C–D you can do yourself *or* let ChatGPT (foreman) walk you and Codex (builder) type. Part E is the finish line.

---

## Part A — First boot (Mac basics)

**A1. Setup Assistant**
Do: turn it on, pick Hebrew or English, connect Wi-Fi.
See: the Apple ID screen.

**A2. Apple ID**
Do: sign in with the **Apple ID you already use on your iPhone**. Do **not** create a new one.
See: your name at the top of System Settings.
If not: "Could Not Create Account" / "too many attempts" = Apple rate-limit. Tap **Set Up Later**, wait 15 minutes, do it from System Settings → sign in. The Mac works fine without it meanwhile.

**A3. Name the Mac "Quark"**
Do: System Settings → General → About → **Name** → `Quark`. Then System Settings → General → Sharing → **Local hostname** → `Quark`.
See: Terminal prompt later shows `Quark`.

**A4. Update macOS**
Do: System Settings → General → Software Update → install everything. Reboot.
See: "macOS is up to date".

**A5. Power**
Do: plug it in and leave it in. Stage 0 runs 20–60 minutes; battery mode throttles.
See: the charger icon in the menu bar.

**A6. FileVault (recommended)**
Do: System Settings → Privacy & Security → FileVault → Turn On. Save the recovery key in the OneDrive vault, **not** in this repo.
See: "FileVault is turned on".

---

## Part B — Your accounts (optional, 10 minutes)

**B1. Mail**
Do: Apple Mail → Add Account → **Microsoft Exchange** → `Alexander@paradoxali.com` → sign in with Microsoft (MFA on the tablet / passkey).
See: Inbox loads.
If not: Exchange, not "Other" / IMAP. Your mail is at Microsoft.

**B2. OneDrive**
Do: App Store → OneDrive → sign in with the same Microsoft account → make sure `PARADOXALI-VAULT` syncs.
See: the folder in Finder's sidebar.

**B3. Intune (only if you want Quark managed)**
Do: App Store → **Company Portal** → sign in → enrol.
See: Quark appears in the Intune admin center under Devices.
Note: skip for now if it's one thing too many. It changes nothing for Stage 0.

---

## Part C — Developer tools (the real part)

**C1. Terminal**
Do: Spotlight (⌘ Space) → type `Terminal` → Enter. Pin it to the Dock.
See: a window with a prompt ending in `%`.

**C2. Command Line Tools (gives you `git` and `python3`)**
Do: type `git --version` and press Enter.
See: a popup "The git command requires the command line developer tools" → **Install** → wait 5–10 minutes → run `git --version` again → prints `git version 2.x`.
If not: `xcode-select --install` does the same thing.

**C3. Python check**
Do: `python3 --version`
See: `Python 3.10` or newer.
If not: C2 wasn't finished. Repeat it.

**C4. Check it's the Apple Silicon Python**
Do: `python3 -c "import platform; print(platform.machine())"`
See: `arm64`.
If not (`x86_64`): the Terminal is running in Rosetta. Finder → Applications → Utilities → right-click Terminal → Get Info → untick "Open using Rosetta". Reopen Terminal.

**C5. Codex (the builder)**
Do: download the **Codex app for macOS** from OpenAI (chatgpt.com/codex, or search "OpenAI Codex app Mac"). Open it. Sign in with your **ChatGPT** account. Let it install its command-line tool when it offers.
See: the Codex window open and signed in; `codex --version` in Terminal prints a version.
If not: Codex needs a signed-in ChatGPT Plus/Pro account — same one you recovered on 19 Dec.

**C6. Homebrew + gh (optional — only so Codex can open GitHub issues from here)**
Do: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` → then `brew install gh` → `gh auth login` (browser, sign in as PARADOXALI).
See: `gh auth status` says "Logged in to github.com as PARADOXALI".
Note: skip if you like. I open issues from the repo side.

---

## Part D — The project (one folder, one environment)

**D1. The folder**
Do: `mkdir -p ~/PARADOXALI-LAB && cd ~/PARADOXALI-LAB`
See: prompt now shows `PARADOXALI-LAB`.

**D2. Clone the repo**
Do: `git clone https://github.com/PARADOXALI/paradoxali PARADOXALI && cd PARADOXALI && ls`
See: `stage0_trust.py` in the list.
If not: no internet, or C2 not done.

**D3. Virtual environment**
Do: `python3 -m venv .venv && source .venv/bin/activate`
See: the prompt starts with `(.venv)`.
Note: every new Terminal window → `cd ~/PARADOXALI-LAB/PARADOXALI && source .venv/bin/activate` first. Always.

**D4. Install the packages**
Do: `pip install --upgrade pip && pip install torch transformers datasets scikit-learn accelerate tqdm`
See: ends with "Successfully installed …". Takes 3–10 minutes.
If not: read the last red line. Usually: no `(.venv)` in the prompt (D3), or Wi-Fi dropped.

**D5. Apple GPU check (MPS)**
Do: `python -c "import torch; print(torch.backends.mps.is_available())"`
See: `True`.
If not (`False`): C4 was `x86_64`, or macOS is old (A4). Fix those, redo D3–D4.

---

## Part E — The finish line (5 checks)

Run all five. All pass = Quark is ready.

| # | Command | Pass |
|---|---|---|
| 1 | `git --version` | prints a version |
| 2 | `python3 --version` | 3.10 or newer |
| 3 | `codex --version` (or: Codex app opens, signed in) | prints a version |
| 4 | `python -c "import torch; print(torch.backends.mps.is_available())"` (inside `.venv`) | `True` |
| 5 | `ls ~/PARADOXALI-LAB/PARADOXALI` | shows `stage0_trust.py` |

Then the workflow takes over:
1. **ChatGPT** (foreman) opens `docs/HANDOFF-CHATGPT-QUARK-DEC10.md` and plans the session, one step per message.
2. **Codex** (builder) does issue **#2**: branch `quark-mps`, the device patch, a PR. Nothing else in the file.
3. **Claude** (architect) reviews the PR — "Architect review".
4. **You** merge. Only you.
5. **Codex** runs Stage 0:
   `caffeinate -i env PYTORCH_ENABLE_MPS_FALLBACK=1 python stage0_trust.py --k-samples 5`
   First run downloads the model (~3 GB) and TriviaQA. Plugged in, Wi-Fi on, patience.
6. Scoreboard → screenshot + `stage0_results/` → **"Bring it to Claude for Architect review."** Bad numbers are still results.

---

## Part F — Do NOT install on Quark

| Thing | Why not |
|---|---|
| Claude Desktop / Claude Code | Claude works through the repo (issue → PR → review). Not a builder on this machine. |
| Gemini app / Antigravity | Antigravity retired 14 Dec. Gemini reads papers in a browser. |
| Ollama / LM Studio | Stage 0 uses `transformers` directly. Ollama can't show hidden states. |
| Docker, Node, CUDA toolkit | Not needed for Stage 0. (Node only if you choose the Codex CLI route instead of the app.) |
| Slack, Copilot | Dropped from the toolkit, 19 Dec. |
| A second builder | One builder per machine. Codex here. No bake-off. |

---

## Part G — If something breaks

| You see | Do |
|---|---|
| "Could Not Create Account" / "too many attempts" | Apple rate-limit. Wait 15 min. Use the iPhone's Apple ID, don't create one. |
| `command not found: git` | C2 not finished. `xcode-select --install`. |
| `python3` opens an install prompt | Same — accept it, wait, run again. |
| `(.venv)` missing from the prompt | `source .venv/bin/activate` (D3). |
| MPS prints `False` | C4 must say `arm64`; A4 must be up to date; then redo D3–D4. |
| `pip install` very slow / times out | Wi-Fi. Wait, run the same line again — pip resumes. |
| Stage 0 stops when the lid closes | Use `caffeinate -i …` exactly as written, keep it plugged in, lid open. |
| Anything about `stage0_trust.py` logic | **Stop.** Don't fix it. Open an issue. Rule 1. |

---

**Rule Zero still governs:** this manual makes the machine ready. It does not make the equation real. Only the scoreboard can do that. 🌊
