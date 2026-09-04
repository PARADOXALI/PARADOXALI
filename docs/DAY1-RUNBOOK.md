# TRUST AI — Day 1 Runbook (ROG laptop, Windows → WSL2)

**Goal by end of day:** a real AUROC scoreboard. That number = the bar QSLP must beat.

---

## STEP 1 — Install WSL2 (~10 min, one restart)

PowerShell **as Administrator**:

```powershell
wsl --install
```

Restart Windows. Ubuntu opens automatically → create a username + password.

**GPU note:** make sure the normal **NVIDIA Windows driver** is updated (GeForce/Studio driver). That's all — it already includes WSL CUDA support. Do **NOT** install a Linux NVIDIA driver inside WSL.

---

## STEP 2 — Python environment (~15 min, inside the Ubuntu window)

```bash
sudo apt update && sudo apt install -y python3-venv python3-pip git
python3 -m venv ~/trustai
source ~/trustai/bin/activate
pip install --upgrade pip
pip install torch transformers datasets scikit-learn accelerate tqdm
```

**Verify the GPU is visible:**

```bash
python -c "import torch; print('CUDA:', torch.cuda.is_available(), '|', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU only')"
```

Expected: `CUDA: True | NVIDIA GeForce RTX ...`
If `False`: update the Windows NVIDIA driver, then `wsl --shutdown` in PowerShell and reopen Ubuntu.

---

## STEP 3 — Run Stage 0 (~30–60 min total incl. downloads)

Copy `stage0_trust.py` into WSL (e.g. put it in `C:\trustai\` on Windows, then):

```bash
cd /mnt/c/trustai
source ~/trustai/bin/activate
python stage0_trust.py
```

First run downloads the model (**Qwen2.5-1.5B-Instruct**, ungated, ~3 GB) and TriviaQA. Then it:

1. Generates answers to **100 questions** (greedy).
2. Extracts **mid-layer last-token hidden states**.
3. Labels correct/wrong by **TriviaQA alias matching** (Day-1 shortcut; the TUF LLM-judge replaces this in the full run).
4. Prints the **scoreboard**: linear probe, token entropy, NLL/perplexity — AUROC each.

**Optional — add the first QSLP-side contender (EigenScore/INSIDE):**

```bash
python stage0_trust.py --k-samples 5
```

(~5× generation time. Worth it: you end Day 1 with baselines AND a contender number.)

**Swap models any time:**

```bash
python stage0_trust.py --model microsoft/phi-2
python stage0_trust.py --model meta-llama/Llama-3.2-1B-Instruct   # needs: huggingface-cli login
```

---

## STEP 4 — Read the scoreboard

- **linear_probe (THE BAR)** — this is the number to beat. Expect ~0.70–0.90.
- **token_entropy / nll** — if these are close to the probe, the "smart" signal is weak on this data.
- **eigenscore (contender)** — first QSLP-family score. Above the probe = celebrate. Below = expected; the corrected v4.2 math gets its shot in the full run.
- **Hallucination rate** is printed too — if it's <10% or >90%, raise `--n` so AUROC is stable.

Outputs saved to `stage0_results/`: `hidden_states.npz` (X, y — reusable for BW/Tyler experiments without regenerating), `results.jsonl` (every Q&A), `scoreboard.json`.

---

## Troubleshooting (fast)

1. **CUDA out of memory** → close other GPU apps, or `--model Qwen/Qwen2.5-0.5B-Instruct`.
2. **Model download blocked/slow** → check Windows firewall/VPN; HuggingFace needs plain HTTPS.
3. **`trivia_qa` download slow** → it's a one-time ~2 GB pull; it caches.
4. **Weird answers / 0% correct** → print a few `results.jsonl` lines; if the model rambles, lower `--max-new-tokens` to 16.

---

## What tomorrow looks like (not today)

1. Full 500-question run, fanned out: ROG + TUF + LOQ via Tailscale, NUC as queue.
2. TUF runs a 7B judge model → replaces alias matching.
3. `hidden_states.npz` feeds the first **BW-distance / Tyler** contender from spec v4.2.

**Rule Zero still governs: nothing is "TRUST AI" until it tops this scoreboard.**
