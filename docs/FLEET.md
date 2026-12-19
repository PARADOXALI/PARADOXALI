# FLEET.md — PARADOXALI Org Chart 🌊

**Who does what: the named fleet + 8 AIs + 1 human.** Hostnames = QSLP frameworks — "quantum" banned from equations, perfect on a nameplate.
Governance: the architect proposes, the lab executes, the judge verifies, **the human owns.**

---

## ⚖️ The Three Laws

1. **One repo clone = one builder.** Two agents editing the same working tree = friendly fire.
2. **Builder ≠ reviewer, always cross-vendor.** Same-family models share blind spots.
3. **`AGENTS.md` / `CLAUDE.md` brief every agent** before it touches anything. Rule Zero applies to AIs too.

---

## 🤖 The AI Air Force

| AI | Role | Does | Never |
|---|---|---|---|
| **ChatGPT** | 🧢 The Foreman | Daily planning, session driver, first drafts | Final approval |
| **Codex** | 🔨 The Builder · ✈️ Test Pilot (Phase 2) | Writes/runs code on the machines, closes issues; in Phase 2 drives the browser with a Playwright script and screenshots the 🟢🟡🔴 badge | Reviews its own builds |
| **Claude** | 📐 The Architect + Audit Gate | Designs vs. v4.2 spec; audits every diff + scoreboard; ✅ merge / 🔧 fix / ❌ reject | Rubber-stamps |
| **Claude Code** | 🧪 The Lab Engineer | Runs Stage 0 on the ROG, fights CUDA, obeys `CLAUDE.md` | Edits benchmark logic without asking |
| **Gemini Ultra** | 📚 The Librarian | Long-context reading: spec + papers, math-vs-literature checks | Builds |
| **Copilot** (free tier, optional) | 🎧 The Co-pilot | Inline autocomplete if wanted; PR review is Claude's job | Takes charge |
| **Cowork** | 🗂️ The Office | RESULTS.md formatting, issue writeups, digests, README polish | Lab work |

**Memory line:** *ChatGPT plans, Codex builds (and films, in Phase 2), Claude judges, Gemini reads, Cowork files. (Copilot optional.)*

> **14 Dec 2026:** Antigravity retired (council). Its only job was Phase 2 test-piloting; Codex + Playwright take it, Claude reviews the screenshots. Fewer tools, no empty lane.

---

## 💻 The Machine Fleet — real names, real specs

| Machine | Codename | Spec | Role | Active from |
|---|---|---|---|---|
| **MacBook Pro** ⚛️ | *Quark* (Qk) | M4 Pro · 24GB unified | **The Portable Lab** — Stage 0 runs here first (PyTorch MPS, no WSL) | **NOW** (added 10 Dec 2026) |
| **Mac mini** ⚛️ | *Atom* (At) | M4 · memory TBD | **Zero's home (later)** — always-on Ollama + Open WebUI, wired to the switch | After scoreboard #1 |
| **ROG-QU** 🥇 | *Quantum* | 64GB · RTX 5070 Ti | **The Lab** — WSL2 + CUDA: big runs, Stage 1+, the scoreboard at scale | After scoreboard #1 |
| **TUF-SI** 🥈 | *Singularity* | 32GB · RTX 4060 | **The Judge** — runs the 7B judge model; jury separate from witness | Full run (500 Q) |
| **LOQ-PA** 🥉 | *Paradox* | 64GB · RTX 4050 | **The Cockpit** — your seat + reserve generator | NOW (as your chair) |
| **Vivobook-NEX** 🎛️ | *Nexus* | Intune/Entra · **4TB NVMe** | **Command · Identity · Governance** — fleet admin, device management, tenant boss, master backup vault + maintenance hub. Keeps project code OFF itself (clean hands) | NOW (as admin) |
| **Entropy** 🔧 | *Entropy* | **4TB NVMe** | **Governance & Maintenance #2** — Nexus's backup twin: mirrors the vault, runs maintenance/updates, reserve generator via Tailscale | When ready |
| **NUC 15 Plus** 🧠 | *(1 of up to 7)* | Ultra 9 · 64GB · Hailo-8 · Samsung NVMe | **The Manager** — task queue, model/dataset cache for the whole fleet, results archive, always-on dashboard. (Hailo-8 = future vision side-quests, NOT LLM work) | Soon — start with the strongest one |
| **Corsair 9000D build** 🏭 | *"the huge guy"* | Desktop, PCIe GPU(s) | **The Heavy Lab** — first desktop compute node; graduates the fleet beyond laptops | April |

**Memory line:** *Quantum works, Singularity judges, Paradox is your seat, Nexus & Entropy govern + guard the vault, the NUC bosses, the huge guy lands in April.*

**Governance layer:** **Nexus + Entropy** (4TB each) form the twin **maintenance & governance** pair — identity/admin, master backups mirrored across both, update/patch duty. Neither runs project code (clean hands = trustworthy governance). Redundancy rule: if one dies, the other still holds the vault.

**Phase 2 shift:** Quantum serves model + QSLP engine · Paradox runs Open WebUI, Codex films it (Playwright) · Mac mini / NUC host the always-on demo.

---

## 🔁 The Work Loop

```
You + ChatGPT (plan)
      → Claude (architecture ruling vs. spec)
      → Codex / Claude Code (build & run on ROG)
      → cross-vendor review (Codex ⇄ Claude Code)
      → Claude audit gate (diff + scoreboard) → ✅ / 🔧 / ❌
      → RESULTS.md (wins AND losses)
```

**Handoff phrase to the Architect:**
> "Architect review: [diff/PR link + scoreboard.json + what the builder claims it did]"

**Standing order to every builder:**
> "A second AI audits your diff against docs/QSLP-v4.2-spec.md and AGENTS.md. Small commits. No edits to stage0_trust.py logic without flagging it."

---

## 🎯 Current Mission (everything waits on this)

**Quark (MacBook Pro) → `stage0_trust.py --k-samples 5` → scoreboard → Architect's desk.** (Rev. 11 Dec 2026; Quantum/WSL2 follows for the big runs.)
Rule Zero governs: nothing is real until it beats the linear probe + token entropy on AUROC.

<sub>PARADOXALI — the check-engine light for LLMs. Not a data lake. A data ocean. 🌊</sub>
