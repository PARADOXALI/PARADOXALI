# AI-TEAM-WORKFLOWS.md — Who Does What, When, and Hands Off to Whom
**Owner/Router:** Alexander · **Hub:** the GitHub repo (github.com/PARADOXALI/PARADOXALI)

---

## The loop

```
Alexander decides what's next
   ▼
CLAUDE designs it (spec / plan / ruling)            ← architect
   ▼
CHATGPT plans the session, CODEX builds it          ← hands
   ▼
Codex opens a PR on the repo
   ▼
COPILOT auto-reviews (passive) → CLAUDE audits (via PR link)   ← cross-vendor gate
   ▼
Alexander merges  →  COWORK formats results/docs
   ▲
GEMINI reads papers & checks math (on request)      ← librarian
CODEX + Playwright verify UI on camera (Phase 2)   ← test pilot
```

**Routing rule:** Alexander carries messages between agents *only* when the repo can't. Anything that can be a PR, issue, or file in the repo — goes through the repo.

---

## CLAUDE — Architect + Audit Gate

| | |
|---|---|
| **Trigger** | "Architect review: …" · "council this" · any design question · a PR link |
| **Inputs** | Diffs / PR links (I fetch them) · scoreboards · errors · questions |
| **Does** | Designs specs & plans · runs the council · audits diffs vs. `QSLP-v4.2-spec.md` + Rule Zero · diagnoses errors · writes docs |
| **Output** | Rulings ✅/🔧/❌ · specs · plans · docs |
| **Hands off to** | Codex (to build) · Alexander (to decide) |
| **Can't** | Touch your machines · run code on the GPU · message the other agents |

## CHATGPT — Foreman

| | |
|---|---|
| **Trigger** | Start of a work session (paste `TAKEOFF.md`) |
| **Inputs** | TAKEOFF.md · today's goal · Claude's ruling |
| **Does** | Breaks the goal into steps · answers "how do I…" live · keeps the session on-mission |
| **Output** | Step list for Codex/you · session summary |
| **Hands off to** | Codex (execution) |
| **Can't** | Final approval of code — that's the audit gate |

## CODEX — Builder (the hands)

| | |
|---|---|
| **Trigger** | A GitHub issue · "Execute the mission" · a Claude-approved spec |
| **Inputs** | The repo · `AGENTS.md` · `TAKEOFF.md` · the task |
| **Does** | Installs · runs `stage0_trust.py` · fixes environment errors · implements features · opens PRs |
| **Output** | PRs (never direct pushes to main) · scoreboard output · closed issues |
| **Hands off to** | Copilot (auto-review) → Claude (audit) |
| **Never** | Edits `stage0_trust.py` logic without asking · builds on unmeasured scores |

## COPILOT PRO+ — Passive Co-pilot

| | |
|---|---|
| **Trigger** | Automatic: every PR · every keystroke in the IDE |
| **Does** | Inline autocomplete · automatic PR review comments |
| **Output** | Review comments on the PR |
| **Hands off to** | Claude sees its comments when auditing the same PR |
| **Never** | Merges · decides |

## GEMINI ULTRA — Librarian

| | |
|---|---|
| **Trigger** | "Check this against the literature" · new paper drops · math questions |
| **Inputs** | The v4.2 spec · papers (PDFs, long context) |
| **Does** | Verifies equations vs. published sources · summarizes new research · flags contradictions |
| **Output** | Short review memo → Alexander → (paste to) Claude |
| **Never** | Writes project code |

## TEST PILOT (Phase 2 only) — Codex + Playwright, reviewed by Claude

| | |
|---|---|
| **Trigger** | After the trust filter exists: "verify the badge" |
| **Does** | Codex writes a Playwright script that opens the chat, sends fixed questions, screenshots the 🟢🟡🔴 badge; Claude reviews the screenshots against the scoreboard |
| **Output** | Screenshots + pass/fail report in the PR · demo footage for README |
| **Never** | Runs before a passing scoreboard |

*(Antigravity held this seat until 14 Dec 2026; retired by council — same job, fewer tools.)*

## COWORK — Office

| | |
|---|---|
| **Trigger** | After results land: "format this" · weekly |
| **Does** | Turns raw output into `RESULTS.md` · writes issue summaries · polishes docs |
| **Output** | Clean docs → PR |
| **Never** | Lab work |

---

## Handoff phrases (copy-paste)

- **To Claude:** `Architect review: <PR link or diff> + <scoreboard> + <what the builder claims>`
- **To ChatGPT:** `Here is TAKEOFF.md. Today's goal: <one sentence>. Plan the session.`
- **To Codex:** `Execute issue #<n>. Follow AGENTS.md. Open a PR, don't push to main.`
- **To Gemini:** `Check section <n> of QSLP-v4.2-spec.md against the cited papers. Memo, 10 lines.`

## Rules that bind the team

1. **Builder ≠ reviewer, always cross-vendor.**
2. **The repo is the message bus.** PRs and issues over copy-paste wherever possible.
3. **One repo clone = one builder at a time.**
4. **Everyone reads `AGENTS.md` before acting.** Rule Zero applies to agents too.
5. **Alexander is the only merge button.**
