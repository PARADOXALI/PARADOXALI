# GITHUB GLOW-UP — Setup Guide (WSL, copy-paste)

Two things make a GitHub "look good": **1)** a profile page with a README, **2)** one pinned repo that looks alive and honest. This kit gives you both.

---

## PART A — The project repo (`paradoxali`)

### 1. Create it on github.com
1. **New repository** → name: `paradoxali`
2. Description: `TRUST AI — real-time trust layer for local LLMs. Reads hidden states, flags hallucinations live.`
3. Public · **do NOT** initialize with a README (we bring our own)
4. License: choose **Apache License 2.0** in the dropdown → Create

### 2. Push the kit (in WSL bash)

```bash
mkdir -p ~/paradoxali/docs ~/paradoxali/stage0
cd ~/paradoxali

# copy the kit files in (adjust the /mnt/c path to where you downloaded them)
cp /mnt/c/Users/YOU/Downloads/README.md .
cp /mnt/c/Users/YOU/Downloads/gitignore.txt .gitignore
cp /mnt/c/Users/YOU/Downloads/stage0_trust.py .
cp /mnt/c/Users/YOU/Downloads/QSLP-v4.2-spec.md docs/
cp /mnt/c/Users/YOU/Downloads/DAY1-RUNBOOK.md docs/

git init -b main
git add .
git commit -m "TRUST AI: Stage 0 harness + v4.2 spec + honest README"
git remote add origin https://github.com/YOUR-USERNAME/paradoxali.git
git push -u origin main
```

(First push asks you to log in — pick "Sign in with browser" / a token.)

### 3. Repo polish (2 minutes, big visual payoff)
1. Repo page → ⚙️ next to **About** → paste the description + add **topics**:
   `llm` `hallucination-detection` `interpretability` `trustworthy-ai` `local-llm` `open-webui` `pytorch`
2. Create an empty `RESULTS.md` ("Scoreboard lands here after Stage 0.") — commit it. A promised-results file signals seriousness.
3. Settings → uncheck **Packages/Deployments** from the sidebar if unused (less clutter).

---

## PART B — The profile page

1. Create a **new repo named exactly your username** (e.g. `YOUR-USERNAME/YOUR-USERNAME`), public, initialize WITH a README.
2. Replace its content with `PROFILE-README.md` from this kit (edit the links → your username).
3. Your github.com/YOUR-USERNAME front page now shows it automatically.

## PART C — Profile polish checklist

1. **Photo + name + bio** (Settings → Profile). Bio: `Building TRUST AI — a trust layer for local LLMs. Rule Zero: benchmarks before claims.`
2. **Pin** the `paradoxali` repo (Customize your pins on your profile).
3. **Commit rhythm beats commit volume.** Small real commits ("stage0: add NLL baseline") several times a week reads better than one giant dump.
4. **Releases:** after the full Stage 0 run, tag it: `git tag v0.1-stage0 && git push --tags` → write 3 lines of release notes with the AUROC table. Releases make a repo look maintained.
5. **Social preview** (Settings → General → Social preview): even a plain dark image with "TRUST AI 🟢🟡🔴 — trust layer for local LLMs" makes shared links pop.

---

## What NOT to do (Contrarian's corner)

1. ❌ Don't upload the raw AI-chat transcripts or the flawed v4.0 doc — the repo tells the *corrected* story; history stays in your private notes.
2. ❌ Don't claim SOTA, "quantum", or "AGI-adjacent" anywhere. Your differentiator IS the honesty — the Rule Zero badge does more marketing than any superlative.
3. ❌ Don't commit `stage0_results/` model dumps or venvs — the `.gitignore` handles it.
4. ❌ Don't fork big repos into your profile just to look busy — empty forks are the #1 "abandoned account" smell. Star them instead.
