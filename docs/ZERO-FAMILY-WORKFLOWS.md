# ZERO-FAMILY-WORKFLOWS.md
**Status:** Design only. Build order: Zero → (after she works) One → Two → Three → Four.
**Owner:** Alexander · **Architect:** Claude · **Builder:** Codex

---

## The loop (how the family works together)

```
Alexander asks
   ▼
ZERO answers + shows 🟢🟡🔴 (measured)
   ▼ (on 🟡/🔴, or on request)
ONE verifies independently → agrees / disagrees / can't tell
   ▼
TWO logs the exchange, the score, the verdict → memory + vault
   ▼ (if a fix or feature is needed)
THREE builds it → PR → Claude audits → Alexander merges
   ▼ (background, weekly)
FOUR scouts the field → digest → Alexander + Claude
```

Human stays at the top and bottom. No character talks to the world without Alexander.

---

## ZERO — the companion (BUILD FIRST)

| | |
|---|---|
| **Runs on** | Quantum (later NUC, always-on) |
| **Trigger** | Every message from Alexander |
| **Inputs** | The message · Zero's memory folder · trust score from the filter |
| **Steps** | 1. Answer from the local model 2. Read the trust score 3. Apply the honesty contract: 🟢 speak plainly · 🟡 hedge + offer to verify · 🔴 say "likely wrong," don't assert 4. If 🟡/🔴 → request ONE's check (when One exists) |
| **Output** | Answer + badge + (optional) "One is checking" |
| **Hands off to** | One (verification), Two (logging) |
| **Never** | Invents memory · claims consciousness · hides a red score · uses magic phrases |

## ONE — the judge (build second)

| | |
|---|---|
| **Runs on** | Singularity — **a different model than Zero** (independence is the point) |
| **Trigger** | Zero's 🟡/🔴 · Alexander says "verify" · random 10% sample of 🟢 (spot-check) |
| **Inputs** | The question · Zero's answer · sources if any |
| **Steps** | 1. Answer the question independently (no peeking at Zero's answer first) 2. Compare 3. Verdict: AGREE / DISAGREE / CAN'T TELL — with one-line reason |
| **Output** | Verdict card to Alexander + to Two |
| **Never** | Uses Zero's answer as evidence · softens a DISAGREE for harmony |

## TWO — the vault (build third)

| | |
|---|---|
| **Runs on** | Nexus + Entropy (governance pair, mirrored) |
| **Trigger** | Every completed Zero exchange · nightly |
| **Inputs** | Exchange transcripts, scores, One's verdicts |
| **Steps** | 1. Log to `zero_memory/` as plain markdown facts 2. Track the running scoreboard (how often Zero was 🟢 and right / 🟢 and wrong) 3. Nightly: mirror Nexus ↔ Entropy 4. Weekly: one-page honesty report to Alexander |
| **Output** | Memory files · honesty stats · backups |
| **Never** | Stores anything Alexander marked "forget" · edits Zero's persona · runs model code |

## THREE — the builder (build fourth)

| | |
|---|---|
| **Runs on** | Quantum (Codex / Claude Code) |
| **Trigger** | A GitHub issue tagged `build` · a fix request from Alexander |
| **Inputs** | The issue · repo · AGENTS.md rules |
| **Steps** | 1. Small branch 2. Implement 3. Open PR 4. Claude audits 5. Alexander merges |
| **Output** | Pull requests only — never direct pushes to main |
| **Never** | Changes benchmark logic without approval · ships an unmeasured confidence feature |

## FOUR — the scout (build last)

| | |
|---|---|
| **Runs on** | NUC (light, scheduled) |
| **Trigger** | Weekly, or "scout X" from Alexander |
| **Inputs** | Search: hallucination detection, activation steering, open-model releases |
| **Steps** | 1. Collect 2. Summarize in 5 bullets max 3. Flag anything that changes PARADOXALI's plan |
| **Output** | One-page digest → Alexander + Claude |
| **Never** | Acts on findings · edits the repo · touches Zero |

---

## Rules that bind all five

1. **Measured over declared.** Any confidence shown to a human comes from a score, never a prompt.
2. **Different minds for judge and judged.** One never shares Zero's model.
3. **Human at every exit.** Nothing reaches the outside world without Alexander.
4. **One character = one lane.** Overlap is a bug; file it.
5. **Rule Zero applies to the family:** no character is "working" until her workflow has run end-to-end on real inputs at least once.

**Build gate:** Zero after the Stage 0 scoreboard. Everyone else after Zero has answered 100 real messages. 🌊
