# ASSIGNMENTS — 20 December 2026
**Owner:** Alexander · **Written by:** Claude (architect) · One assignment per AI, one at a time. Results come back to the repo (issue comment or PR) or to Claude as `Reader memo: …`.

---

## ChatGPT — Session 1: "Quark is ready → issue #2"
**Paste to ChatGPT, with `docs/HANDOFF-CHATGPT-QUARK-DEC10.md` attached:**

> You are the foreman for PARADOXALI (repo: github.com/PARADOXALI/paradoxali). Read the attached handoff; §0 rules are absolute: one step per message, stupidly simple, never assume a step worked.
> **Session goal:** confirm Quark is ready, then get issue #2 done.
> 1. Ask me for the five readiness checks, one at a time: `git --version` · `python3 --version` (3.10+) · `codex` opens signed in · MPS check prints `True` inside the venv · `stage0_trust.py` exists in `~/PARADOXALI-LAB/PARADOXALI`.
> 2. When all five pass, give me the exact line to tell Codex: *"Execute issue #2 in PARADOXALI/paradoxali. Follow AGENTS.md. The exact diff is in docs/HANDOFF-CHATGPT-QUARK-DEC10.md §4. Branch `quark-mps`, open a PR, never push to main."*
> 3. When the PR exists, tell me: *"Send the PR link to Claude: Architect review."* Then stop. Nothing else this session.
> Do not touch stage0_trust.py logic, do not add features, do not mention v4.3.

**Definition of done:** a PR for issue #2 is open and Claude has the link.

---

## Gemini — Reader memo #1: "velocity, direction, observers"
**Paste to Gemini first (new account):** `docs/HANDOFF-GEMINI-NOV14.md` — it is the role brief. Then this:

> Reader memo #1. Read these four papers and answer in **≤300 words**, numbered, no praise, discrepancies only:
> 1. *The Geometry of Truth: Layer-wise Semantic Dynamics* (arXiv 2510.04933) — quote its exact definitions of trajectory **velocity**, **acceleration** and **direction**, and the statistic behind "velocity carried no class signal (p > 0.3)".
> 2. *Geometry of Divergence* (arXiv 2608.30650) — quote its definitions of **temporal curvature** and **variance slope**; which layers, which models.
> 3. *External Observers May See More Clearly* (arXiv 2610.02066) and *Grounding Probes* (arXiv 2610.04642) — for each: observer model(s) and size, which hidden layer is read, how labels were made, the reported AUROC/F1, and whether the generator's internals are ever used.
> 4. One paragraph verdict: for a Stage 0 run on Qwen2.5-1.5B (mid layer, last token), which of these is directly measurable from the saved hidden states, and which needs a second (observer) model?
> Do not propose equations or a v4.3. Do not attribute any number to PARADOXALI.

**Definition of done:** the memo arrives; Alexander pastes it to Claude as `Reader memo: …`.

---

## Codex — waits for ChatGPT's line (issue #2). Nothing before that.
## Claude — reviews the PR; weighs the Reader memo; writes the next assignment after both land.
