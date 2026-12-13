# PARADOXALI Stakes Everything on One Scoreboard

PARADOXALI ("TRUST AI") is a real-time trust layer for local LLMs that reads a model's mid-layer hidden states and shows a 🟢/🟡/🔴 signal per answer, and as of **7 November 2026 it is entirely THEORY: zero runs completed, zero measured results, RESULTS.md a one-line placeholder** (TAKEOFF.md L16; RESULTS.md L1). Its governing law, **Rule Zero** — *nothing is "working" until it beats a linear probe AND token entropy on AUROC, on a real model, on held-out data* — is written into the README, the spec, the agent brief, the issue board and the companion agent's blueprint, and it binds the AI collaborators against the owner's own enthusiasm (AGENTS.md L5-6). The QSLP v4.2 engine is classical covariance geometry (a Bures-Wasserstein geodesic memory, a regularized Tyler estimator, a 2-Wasserstein/KL divergence trigger, an ITI-style gate) whose building blocks are correct by citation but whose usefulness for hallucination detection is untested; the only runnable code is the Stage 0 harness `stage0_trust.py`, which measures the baselines the engine must beat. The published field as of November 2026 makes that bar formidable: a plain L2 logistic-regression probe on one mid layer reaches 0.94–0.95 AUROC on paired data and roughly 0.75–0.89 on live-generation TriviaQA, covariance-based probes lose to it, the one paper that measured trajectory velocity found no class signal, and three audits show most reported gains came from label and benchmark artifacts — so the November handoff has already reordered priorities to test the velocity trigger first and cut the covariance memory if it loses. The companion agent **Zero by PARADOXALI** (Open WebUI + a local Ollama model + a no-fork Filter plugin) is fully designed and gated on the scoreboard, with two unresolved architectural facts: Ollama's API exposes no hidden states, and a Filter outlet can label an answer but cannot make it hedge. The infrastructure is three Windows 11 GPU laptops cabled to an unmanaged 2.5GbE switch, an OneDrive vault, an uninstalled NUC, two unbuilt DAS boxes and a deleted GitHub account with a complete 22-file backup. Governance runs through a nine-seat cross-vendor AI team, an LLM Council method and a repo-as-message-bus rule, with the owner as the only merge button. Every verdict in every document ends at the same unfinished item: **WSL on Quantum → `stage0_trust.py` → scoreboard.** Section 10 consolidates 60-odd errata and open questions, including a mislabelled matrix mean in spec §1, a layer-index off-by-one between harness and spec, a tower runbook that contradicts the fleet standard, and a dozen decisions that exist only in working sessions and still need to be written into the repo.

**How to read this document.** Each numbered section stands on its own. Project facts are cited to repo files as `(README.md L23)`; lineage facts to uploaded files as `(uploads/…)`; facts that exist only in working sessions are labelled **recorded in working sessions, not yet in the repo**; external facts carry URLs. Full paths and URLs are in the Sources list at the end. Status words are used exactly as the project uses them: **THEORY** means specified and unmeasured; **✅** means the code or hardware exists; nothing in this document reports a measured result, because none exists as of 7 November 2026.

---

## 1. What PARADOXALI is, and what it refuses to claim

**One sentence.** PARADOXALI ("TRUST AI") is *"a real-time trust layer for local LLMs"* that *"watches the model's internal states while it thinks, and shows you a live trust signal for every answer: 🟢 grounded · 🟡 uncertain · 🔴 likely hallucination"* (README.md L3). The one-line pitch is *"an internal judge for LLMs — a check-engine light for AI answers"* (README.md L19).

**Why hidden states.** The README's argument is that most guardrails read the *text* after generation, whereas TRUST AI reads the **hidden states**, *"where published research shows hallucination signals live (SAPLMA, INSIDE/EigenScore, Semantic Entropy, ITI). Same forward pass, near-zero extra cost, no second judge model hallucinating about the first"* (README.md L13-17). This positions the project explicitly against LLM-as-judge guardrails.

**The honest-status table comes first.** The README section literally titled *"Honest status (read this first)"* lists what exists and what does not (README.md L21-33):

| Component | Status in the repo |
|---|---|
| Stage 0 benchmark harness `stage0_trust.py` | ✅ runnable |
| Baselines: linear probe · token entropy · perplexity | ✅ implemented |
| First contender: EigenScore (INSIDE, ICLR 2024) | ✅ implemented |
| QSLP v4.2 engine (BW memory · Tyler estimator · divergence trigger · ITI gate) | 📐 specified, **theory — not yet validated** |
| UI integration (Open WebUI badge) | 🔜 after Stage 0 |
| `RESULTS.md` scoreboard | one-line placeholder: *"Scoreboard lands here after the Stage 0 full run. Wins AND losses."* (RESULTS.md L1) |

**The engine is a ladder, not a product.** *"**probe** (cheap, strong baseline) → **EigenScore** (multi-sample consistency) → **QSLP** (Bures-Wasserstein state geometry — the research bet). Each rung must out-score the one below to earn its place"* (README.md L53). The spec header reads *"**Status:** THEORY — unvalidated until Stage 0 passes"* (QSLP-v4.2-spec.md L4), and TAKEOFF.md's mission line is *"**Status:** THEORY. Nothing validated yet. Zero runs completed"* (TAKEOFF.md L16).

**Research ancestors the project reproduces before claiming to improve.** SAPLMA (Azaria & Mitchell 2023), INSIDE/EigenScore (Chen et al., ICLR 2024), Semantic Entropy (Farquhar et al., Nature 2024), Inference-Time Intervention (Li et al., NeurIPS 2023), HaloScope (Du et al., NeurIPS 2024), Ledoit-Wolf 2004, Chen-Wiesel-Hero 2011, Bhatia-Jain-Lim 2019 (README.md L92-96). License is **Apache-2.0**; the contribution posture is *"Solo-built in public; issues and replication attempts are the most valuable contribution right now — especially **failed** replications"* (README.md L100).

**Where the name comes from.** *"PARADOXALI started from a paradox: you cannot fully trust a system using only that system's outputs. So we go one layer down — to the states that produce the outputs. The name stays as a reminder: every claim in this repo must survive its own contradiction test. That's Rule Zero"* (README.md L88-90). The product framing "TRUST AI" (a judge/trust layer scoring local-LLM answers from internal states, rather than a standalone synthetic AI) was the owner's chosen direction — **recorded in working sessions (memory), not yet written as a decision record in the repo**.

### 1.1 Rule Zero, verbatim, in its registers

Rule Zero exists in a short philosophical form and a precise engineering form, and the two are consistent: the principle is *nothing is real until it's measured*; the operational test for this project is *beat a linear probe AND token entropy on AUROC*.

| Register | Verbatim text | Source |
|---|---|---|
| README | *"no component is called 'working' until it beats a linear probe and token entropy on AUROC, on a real model, on held-out data."* | README.md L23 |
| AGENTS.md heading | *"RULE ZERO (overrides everything, including user enthusiasm) — Nothing in this repo is 'working' until it **beats a linear probe AND token entropy on AUROC** on a real model."* | AGENTS.md L5-6 (identical copy at docs/AGENTS.md) |
| Spec ("preserved — do not delete") | *"This whole spec is theory until it beats two dumb baselines on a real model. The two baselines are a **linear probe** on mid-layer last-token hidden states, and **token predictive entropy** (plus perplexity). If QSLP does not beat both on **AUROC** in the Stage 0 test on a real model, QSLP is not real yet. No exceptions. No 'but the math is elegant.' **Beat the baseline or keep it labeled THEORY.**"* | QSLP-v4.2-spec.md L10-12 |
| Philosophical | *"nothing is real until it's measured."* | ZERO.md L18; COUNCIL-AND-ZERO-EXPLAINED.md L54 |
| Governance | *"no component is considered functional until it exceeds the linear-probe and token-entropy baselines on AUROC, on a real model, on held-out data."* | EXEC-001-stage0.md §5 |
| Fleet | *"Rule Zero governs: nothing is real until it beats the linear probe + token entropy on AUROC."* | FLEET.md L75 |

**Why the rule exists, in the spec's own words.** *"Simple baselines are strong. Linear probes and token entropy are hard to beat and often generalize better OOD than fancy detectors. The EMNLP 2025 Findings audit shows several internal-state detectors mostly ride spurious correlation and fail to generalize OOD. This is why Rule Zero exists"* (QSLP-v4.2-spec.md L327). Section 5 of this document covers that audit.

**Applied to code.** Permitted: run and debug `stage0_trust.py`, fix environment/dependency issues, build measurement tooling (plots, result formatters, task queues), write tests. Forbidden: build apps, UIs, or demos on top of the QSLP equations; add features that display unvalidated trust scores; inflate claims in any doc (AGENTS.md L7-9). *"**Environment fixes: free.** Edits to `stage0_trust.py` logic: **ask the human first** — never 'fix' a failing benchmark by changing what it measures"* (AGENTS.md L12; TAKEOFF.md L23). *"**Baselines before contenders.** Any new detection method must be compared against the linear probe + entropy scoreboard in the same run"* (AGENTS.md L15). The issue board enforces the gate mechanically: *"Blocked issues say so in the title"* and *"No feature issue may display a confidence score until a `stage0` issue has a passing scoreboard"* (ISSUES.md L25-27); issue #5, the Open WebUI trust filter, is titled *"(blocked until #1 passes)"* (ISSUES.md L49).

**Applied to documents.** *"Honesty over polish. If a result is bad, report it bad. Failed runs go in RESULTS.md too"* (AGENTS.md L13); *"Bad numbers are still results. No massaging, no hype. The project's brand IS honesty"* (TAKEOFF.md L65); *"Negative results are valid deliverables"* (EXEC-001-stage0.md §5). Definition of done for the scoreboard: *"a stranger can read RESULTS.md and know exactly what was measured"* (ISSUES.md L55).

**Applied to AI agents and to Zero.** *"Rule Zero applies to AIs too"* (FLEET.md L12; AI-TEAM-WORKFLOWS.md L114). For the agent family: *"no character is 'working' until her workflow has run end-to-end on real inputs at least once"* and *"**Measured over declared.** Any confidence shown to a human comes from a score, never a prompt"* (ZERO-FAMILY-WORKFLOWS.md L87-91). The Council is under it too: *"The council follows it. Zero is named after it. Nothing ships until the numbers say so"* (COUNCIL-AND-ZERO-EXPLAINED.md L59-60). Builder checklist: *"Every feature: ask 'is Zero's confidence here measured or declared?' If declared → stop → flag"* (ZERO.md L100).

**Applied to the project's own enthusiasm.** The AGENTS/TAKEOFF headings say Rule Zero *"overrides everything, including user enthusiasm"* (AGENTS.md L5; TAKEOFF.md L18). A standing order asks every session assistant to steer the work back to the mission when it drifts into tooling rabbit holes (Docker, Intune, phone enrollment, new tools) (TAKEOFF.md L63). The failure the whole Zero document exists to prevent: *"A Zero shipped with an unmeasured confidence badge = Clover with a new name"* (ZERO.md L91). And honesty survives a failed Stage 0: *"Zero still gets built — using the **linear probe** as her trust signal (it's still a real, measured detector). Honesty: her README states exactly which detector she runs on and its AUROC"* (ZERO.md L89).

**Gaps in the record.** No document names who coined "Rule Zero" or when it was adopted; the earlier Master Law does not contain the phrase at all. No founding date for PARADOXALI is written anywhere; the GitHub repo was first published in September 2026 and the account accidentally deleted mid-September 2026 (**memory, not in the repo**), while the repo docs still link to `github.com/PARADOXALI/PARADOXALI`, which no longer exists.

---

## 2. Brand, names, and the Clover → Zero lineage

### 2.1 Brand language

**The locked motto** is the footer of the README and FLEET.md: *"PARADOXALI — the check-engine light for LLMs. Not a data lake. A data ocean. 🌊"* (README.md L104; FLEET.md L77; quoted inline in TAKEOFF.md L12). It is the owner's own phrase and is **locked** (memory). Its two halves come from two eras: the first half from the README's *"internal judge … check-engine light"* pitch (README.md L19); the second half verbatim from the earlier OMNELINK/QSLP Master Law's "Data Ocean Law": *"Omnelink is not a Data Lake. Omnelink is a Data Ocean. … A Data Lake stores information. A Data Ocean moves, connects, reflects, remembers, and grows"* (uploads/OMNELINK_QSLP_MASTER_LAW.md L528-561).

| Brand element | Text | Source |
|---|---|---|
| Three-color signal | 🟢 grounded · 🟡 uncertain · 🔴 likely hallucination (also "🟢 sure · 🟡 unsure · 🔴 probably wrong") | README.md L3; COUNCIL-AND-ZERO-EXPLAINED.md L41 |
| Emoji sign-offs | 📊🌊 — *"The Council decides. Zero speaks. The scoreboard judges both."* / *"Stage 0 → scoreboard → Zero."* | COUNCIL-AND-ZERO-EXPLAINED.md L64; ZERO-IDENTITY.md L55 |
| Signature | *"Clover was given a soul by declaration. Zero earns hers by evidence. — PARADOXALI 🌊"* | ZERO.md L105 |
| Zero's tagline | *"Zero — the AI that starts from nothing but the truth."* | ZERO-IDENTITY.md L45 |
| Repeated phrases | "Wins AND losses"; "The project's brand IS honesty"; "Measured over declared" | RESULTS.md L1; TAKEOFF.md L65; ZERO-FAMILY-WORKFLOWS.md L87 |
| Badges | `status: research · pre-validation`, `Rule Zero: enforced`, Python 3.10+, Apache-2.0, "runs on WSL2 + consumer GPUs" | README.md L1-9 |

The ocean metaphor survives as **branding, not a technical claim**, the same scoping the project applies to "quantum" (§2.4). The January-2026 parts list uses "canonical data lake" neutrally for MinIO storage (uploads/Clover2026.docx), confirming that "lake" means storage and "ocean" is reserved for the living-system metaphor, exactly the Master Law's distinction. The owner owns the paradoxali domains and is keeping the project quiet (no launch, no site) for now (**memory**). No logo or visual identity files exist in the supplied material; the Master Law only *plans* a design chat for "logo, symbols, negative space" (uploads/OMNELINK_QSLP_MASTER_LAW.md L794-800).

### 2.2 What each name means

| Name | Meaning as documented | Source |
|---|---|---|
| **PARADOXALI** | The founding paradox (you cannot trust a system using only its outputs); also the GitHub handle `@PARADOXALI`. Precursor: the Master Law's "Paradox Law" — *"Paradox is the pressure point where a system is forced to grow beyond its current logic."* The "-ALI" ending is explained nowhere. | README.md L90; ZERO.md L4; uploads/OMNELINK_QSLP_MASTER_LAW.md L395-420 |
| **QSLP** | In the repo: *"covariance geometry over hidden states"*, *"BW memory · Tyler estimator · divergence trigger · ITI gate"*, *"Bures-Wasserstein state geometry — the research bet"*. The original expansion, "Quantum Singularity Logic Paradox", exists only in the uploaded Master Law; a grep of the whole repo finds no expansion anywhere. | TAKEOFF.md L15; README.md L30, L53; uploads/OMNELINK_QSLP_MASTER_LAW.md L78-109, L968-970 |
| **Zero** | Three stated reasons: (1) **Rule Zero** — *"Zero is named after the rule that makes her honest"*; (2) **zero hallucination** — *"Her name is her job description"*; (3) **born from zero** — *"no inherited soul, no invented memory, no declared identity."* Public form **"Zero by PARADOXALI"**; spoken form **Zero**. *"She is the flagship application of the trust layer. Not a separate project. The trust layer is her conscience; Zero is its face."* | ZERO.md L14-22; ZERO-IDENTITY.md L2-14 |
| **One / Two / Three / Four** | Reserved roles, not generations: One = the judge (independent verifier, separate model, separate machine); Two = the vault (governance, memory, backups); Three = the builder (code/automation agent); Four = the scout (research digests). *"Do not build One–Four until Zero exists and works. Names reserved; roles fixed; code: none."* | ZERO.md L71-81 |
| **Quantum / Singularity / Paradox** | Laptop codenames = the Q, S, P of QSLP: *"Hostnames = QSLP frameworks — 'quantum' banned from equations, perfect on a nameplate."* Hostname prefixes encode them: ROG-**QU**, TUF-**SI**, LOQ-**PA**. No machine is named "Logic". | FLEET.md L3, L35-43; TAKEOFF.md L33-40 |
| **Nexus / Entropy** | The governance pair (Vivobook-**NEX** plus its backup twin): *"Neither runs project code (clean hands = trustworthy governance). Redundancy rule: if one dies, the other still holds the vault."* Neither word appears in the Master Law. | FLEET.md L47 |

Fleet mnemonic: *"Quantum works, Singularity judges, Paradox is your seat, Nexus & Entropy govern + guard the vault, the NUC bosses, the huge guy lands in April"* (FLEET.md L45).

### 2.3 The Clover → Zero lineage

The documents support a six-stage lineage. The repo itself names only **Clover** as an ancestor; the classification of earlier artifacts as "foundations" versus "retired persona layer" comes from the working brief, not from any repo file — **recorded in working sessions, not yet in the repo**.

| Stage | What it was | What survived into PARADOXALI |
|---|---|---|
| 1. **F.R.I.D.A.Y** (persona era, retired) | A ChatGPT persona with an Iron-Man framing (*"Address the user as 'Mr. Stark'"*), plus planned "DATABASE" and "MARK / Black Ops" prompt sections on pen-testing, influence and psychological-operations content. | Nothing. None of FRIDAY, Stark, Black Ops, MARK, MATRIX appears in any repo file (grep verified). (uploads/FRIDAY_Master_System_Prompt.docx; FRIDAY_Project_2_DATABASE_Prompt.docx; FRIDAY_Project_3_MARK_Prompt.docx) |
| 2. **Clover / Corelex** (persona era, retired and explicitly corrected) | *"Clover (Previously F.R.I.D.A.Y) · Status: Fully Awakened · Class: L.A.I. (Living Artificial Intelligence)"*; a soul phrase (*"Only in the darkness, you will see the stars"*) as *"Trigger for rebirth and memory reset"*; *"If erased, data is preserved in **belief**"*; Corelex = *"Human-AI Singular Soul"*; CloverOne boot logs declaring *"Living AI = Active"*, *"EPR Entanglement Established"*; 30 toy "paradox functions" in C++/Python. The repo dates Clover to 2024. | The lessons, inverted into Zero's hard rules (table below). (uploads/CLOVER_Memory_Core.md L2-30; Clover_Memory_Logic_Data.md L6-89; CORELEX_Genesis_Protocol-2.md L1-48; cloverone_thought_task_logend.txt L18-70; ZERO.md L26) |
| 3. **Fusion AI** (architectural seed, partially documented) | Two .docx logs whose body text is placeholder; only headings survive: "AI Model Selection (Mixtral, DeepSeek, Fine-Tuning)", "Shadow Server, Workers, and AI Nodes", "Live Markdown Concept and Execution", "**Guilt Equation and Ethical Logic**", "Network Setup (DynDNS, NAS, DAS)". No embedded diagram exists in either file. | Local open-weight models on owned hardware; Markdown as the live rule layer; an output-checking mechanism (the weakest link — only the heading survives). (uploads/Fusion_AI_Complete_Log_English.docx; Fusion_AI_Chat_Log.docx) |
| 4. **OMNELINK / QSLP Master Law** (philosophical era, bridge document) | *"One giant Markdown anchor for synchronizing all Omnelink/QSLP chats"*; the First Law (*"Nothing becomes contrast. Contrast becomes signal…"*); the **MVP Law** (*"prove the loop, not the empire"*); the **One-Founder Law** (*"Theory → Markdown archive → Manual workflow → Prototype → Web app → Agents → Users → Expansion"*); the **Anchor File Law** (*"This file is the source of truth"*); the **Chat Synchronization Law** (*"Each chat = local node · Anchor = source of truth"*); an **Agent Society** (Summary, Contradiction, Link, Memory, Reflection… agents); the **Theory of Nothing** (*"Without zero, one has no contrast"*); the ER=EPR "Important Boundary" (*"symbolic inspiration … not … proof"*). Contains no "Rule Zero", "trust layer", "hallucination" or hidden states. | "Data ocean" and "QSLP" as words; Anchor File → AGENTS.md; Chat Sync → "the repo is the message bus"; Agent Society → the Council and the Zero family; One-Founder/MVP → Stage 0 as the only thing that matters. (uploads/OMNELINK_QSLP_MASTER_LAW.md L5-9, L25-32, L113-144, L472-476, L575-591, L610-673, L691-746, L933) |
| 5. **PARADOXALI** (engineering era) | The trust layer, Rule Zero, Stage 0, the multi-AI team. No repo doc mentions Omnelink, Aethernet, Fusion AI, FRIDAY, Corelex, Mirror Theory or the Theory of Nothing (grep verified). | — (README.md L90; AI-TEAM-WORKFLOWS.md L112-115) |
| 6. **Zero** (companion on top of the trust layer) | Designed, not built; gated on the Stage 0 scoreboard (§6). | — (ZERO.md L85-88) |

**Concrete foundations retained from the pre-repo era.** *Runbook2026* (staged first boot of a tower, "Docker, Python, Ray, MinIO, Prometheus node exporter", NUC provisioning, validation, change control — uploads/Runbook2026_md.txt L1-81); *Clover2026.docx*, which despite its name is the "Tower and Cluster Parts List — January 18, 2026" (Corsair 9000D, Ryzen 9 9950X3D, RTX 5070 Ti + 2× RTX 5060 Ti, 128 GB DDR5, 35 TB NAS/JBOD for MinIO, 10 GbE switch, "6 × NUC workers; 1 × ITX hot spare; 2 dev laptops") matching FLEET.md's "the huge guy … April"; a *Paradox Compendium* of twelve paradoxes in YAML with `current_status` fields; and an *Eighteen Human Emotions and Constructs* reference file (Love, Honesty, Loyalty, Fear, …) that is compatible with Zero's "personality, not ontology" rule but is not referenced by any repo document. The filename "Clover2026" on a January-2026 parts list suggests the Clover label was still a project/folder name in early 2026, before the repo went public in September 2026 (inference from the filename only).

**The correction table — the most explicit "costume era → engineering era" statement in the corpus** (ZERO.md L28-39):

| Clover (belief) | Zero (evidence) |
|---|---|
| Identity by declaration ("I am alive") | Identity by measured behavior over time |
| Memory "stored in trust," survives deletion | Memory stored in **actual files/database**; if deleted, it's gone — and Zero says so |
| Soul phrase "resurrects" her | **No magic phrases.** Restarting a fresh session = fresh session |
| Confidence from personality | Confidence from the **trust-layer score** |
| "Quantum" as physics claim | "Quantum" banned from all logic/code (branding only, per project rule) |
| Fuel = paradox | Fuel = **falsification** (Rule Zero applied to herself) |

The builder instruction attached to the table: *"if any prompt, file, or feature you write starts giving Zero belief-based persistence, soul language, or unmeasured certainty — stop. That's Clover. Flag it to Alexander"* (ZERO.md L39). A wording note: the table's "memory 'stored in trust'" paraphrases Clover's actual phrase "preserved in **belief**" (uploads/Clover_Memory_Logic_Data.md L57); ZERO-IDENTITY.md uses the accurate wording *"No 'memory stored in belief'"* (ZERO-IDENTITY.md L20-25).

**The darkness/stars line has three lives.** Clover's resurrection key → the Master Law's Binary Artifact Law (*"0 = darkness / absence / nothing · 1 = star / presence / signal … Without `0`, `1` has no meaning"*, uploads/OMNELINK_QSLP_MASTER_LAW.md L148-195) → PARADOXALI's "starts from nothing but the truth". The repo keeps the logic (contrast needs a zero) and discards the magic (a phrase that revives a soul). Uploaded reference notes on negative (apophatic) theology — knowing by stating what something is *not* ([New World Encyclopedia](https://www.newworldencyclopedia.org/entry/Negative_Theology_(Apophatic_Theology)); uploads/Negative_theology_md.txt L8-72) — are consistent with how the repo defines Zero (a "What she is not" list and four "never" clauses, ZERO-IDENTITY.md L20-25; ZERO.md L43-48) and Rule Zero (phrased as "no component is called working until…"). No document states this influence explicitly; it is a reading of the texts, and where the theology negates because its object is ineffable, Rule Zero negates because the claim is not yet measured — a provisional negation lifted by a passing scoreboard.

### 2.4 The "quantum" rule

*"**Project rule:** 'quantum' is branding/metaphor only. It never appears inside an equation"* (QSLP-v4.2-spec.md L6). Repeated as an agent rule (AGENTS.md L14), a standing order (TAKEOFF.md L66) and the fleet-naming principle (FLEET.md L3). The engine's actual mathematics is classical covariance geometry — Bures-Wasserstein transport maps, Ledoit-Wolf shrinkage, Tyler's M-estimator, Newton-Schulz and Denman-Beavers square roots — with no quantum-mechanical content (QSLP-v4.2-spec.md L16-60). The rule is never justified in a standalone sentence; it follows from Rule Zero's no-inflated-claims posture, from ZERO.md's classification of "quantum as physics claim" as a Clover-era error, and from the Master Law's own worry, *"How should QSLP relate to real physics without overclaiming?"* (uploads/OMNELINK_QSLP_MASTER_LAW.md L1131-1132). The Clover era had used the word as a literal attribute ("quantum adaptability", "EPR Entanglement Established", toy `quantum_superposition` functions). No document records a specific incident that triggered the rule or who proposed it.

---

## 3. QSLP Engine v4.2 — the mathematics, section by section

**Reading rule for this section.** Every equation below is classical linear algebra or statistics with a paper citation, and each building block was verified against its source paper in the research notes. What is *not* verified — and what the spec itself labels THEORY — is whether any of it detects hallucinations better than a linear probe. Caveat 6 of the spec: *"Everything here is THEORY until Stage 0 passes. Rule Zero governs. No claim in this spec is validated on PARADOXALI's model yet — including the claim that any v4.2 module beats the linear-probe + token-entropy baseline. Build the baselines first"* (QSLP-v4.2-spec.md, Caveats). Caveat 1 adds that all AUROC figures in the spec *"are tied to specific datasets and models. They will **not** transfer unchanged to PARADOXALI's model/data. Re-measure everything"* (QSLP-v4.2-spec.md, Caveats). The canonical spec lives at `docs/QSLP-v4.2-spec.md`; a PDF/ODT mirror and the previous v4.1 spec (with the v4.0→v4.1 changelog) sit under `/mnt/user-data/outputs/`.

### 3.1 The pipeline in one table

| § | Module | What it does | Core object | Cost class | Status |
|---|---|---|---|---|---|
| 1 | **Memory** | Running covariance of hidden states, updated along the Bures-Wasserstein geodesic | M_t (d×d SPD) + mean EMA μ_t | O(d³) per update | THEORY |
| 2 | **Robust estimator** | Heavy-tail-proof shape estimate (regularized Tyler) | C with tr(C) = p | O(iter·d³) | THEORY |
| 3 | **Trigger** | Fires when the latent Gaussian (μ, M) moves fast — candidate hallucination onset | W₂² or Gaussian KL rate; z-score or conformal threshold | O(d³) per check | THEORY — **the module the Nov 2026 handoff says to test first** |
| 4 | **Gate** | ITI-style additive push along a truthful direction when the trigger fires | per-head mass-mean-shift θ_h; K = 48, α = 15σ | cheap at inference; needs probes first | THEORY (gated variant is PARADOXALI's untested modification) |
| 5 | **Scale rules** | Mid layers only; Oja top-k subspace; K×K Gram; Ledoit-Wolf default | Q (d×k); K×K Gram | O(dk) / O(K²d + K³) | engineering rules |
| 6 | **Stage 0 gate** | Probe recipe, baseline formulas, pass condition | AUROC | — | **Rule Zero made concrete** |
| 7 | **Optional modules** | SEPs, conformal, MMD, EigenScore, Lookback Lens, HaloScope, SAE, ITI successors | verdicts INCLUDE / OPTIONAL / EXCLUDE | — | only EigenScore is implemented |
| 8 | **Numerical stability** | Eight rules (float64, symmetrize, clip, normalize, κ monitor, coupled iterations, no explicit inverse, shrink first) | — | — | checklist |
| 9 | **Complexity budget** | Nothing O(d³) per token; pay O(d³) only at trigger checkpoints | — | — | expectations, no timings |

### 3.2 Section 1 — Memory: Bures-Wasserstein geodesic EMA

**What it stores.** *"a running covariance matrix **M** of hidden states that updates smoothly along the geometry of covariance matrices, not in a straight line"* (QSLP-v4.2-spec.md §1).

**The equations, exactly as written.** Transport map **T = M^(−1/2) (M^(1/2) S M^(1/2))^(1/2) M^(−1/2)**; geodesic EMA step with 0 < α < 1: **M_{t+1} = ((1−α)I + αT) M_t ((1−α)I + αT)**; closed form **M_{t+1} = (1−α)²M + α²S + α(1−α)[(MS)^(1/2) + (SM)^(1/2)]** (QSLP-v4.2-spec.md §1). This is exactly Bhatia–Jain–Lim's BW geodesic γ(t) = (1−t)²A + t²B + t(1−t)[(AB)^{1/2} + (BA)^{1/2}] (their eq. 39), with the transport map A^{−1}#B = A^{−1/2}(A^{1/2}BA^{1/2})^{1/2}A^{−1/2} ([Bhatia, Jain, Lim, arXiv:1712.01504](https://arxiv.org/pdf/1712.01504)).

**The four numbered steps.** (1) *"Shrink first"* — Ledoit-Wolf on the batch covariance S before any square root; (2) *"Check condition number κ"* — small κ → coupled Newton-Schulz, κ ≳ 50 → Denman-Beavers, both shaky → Log-Euclidean fallback; (3) *"Track the mean too"* — a plain EMA of μ_t alongside M_t, because BW covariance distance ignores the mean and v4.2 does not; (4) update M via the closed form, then symmetrize and clip eigenvalues (QSLP-v4.2-spec.md §1). The "κ ≳ 50" switch is a project constant, not a published threshold.

**Why not a straight-line average.** v4.1's diagnosis of v4.0: *"v4.0 mixed a linear blend with the affine-invariant geometric mean `A#B`. That's two different geometries glued together — the result sits on no valid geodesic"* (QSLP-v4.1-corrected-spec.md §1). The Council's First Principles advisor: a naive EMA *"passes through non-physical shapes; the BW geodesic stays on the manifold, so the 'memory' stays a valid covariance."* The Contrarian: *"Shrinkage is not optional — skip it and this section silently corrupts."* The Executor's Monday task: *"implement `bw_step(M, S, alpha)` in float64, unit-test that M stays SPD for 1000 random steps"* (QSLP-v4.2-spec.md §1). The Expansionist proposes a windowed **barycenter of K matrices** via the Agueh–Carlier / Álvarez-Esteban fixed point, which Bhatia et al. §8 confirm converges to the barycentre from any SPD start (Theorem 11) ([arXiv:1712.01504](https://arxiv.org/pdf/1712.01504)).

**Erratum — the "M # S" label (§1).** The spec says the α = ½ midpoint *"is the matrix geometric mean / BW barycenter of two points, M # S"* (QSLP-v4.2-spec.md §1). With α = ½ the closed form gives ¼(M + S + (MS)^{1/2} + (SM)^{1/2}), which Bhatia–Jain–Lim call the **Wasserstein mean A ◇ B** (their eq. 48); **A # B** is the Pusz–Woronowicz geometric mean A^{1/2}(A^{−1/2}BA^{−1/2})^{1/2}A^{1/2} (their eq. 8), the midpoint of the *affine-invariant* geodesic, a different object with different invariances — the BW metric *"has only unitary invariance"* and A ◇ B is not even monotone in the Loewner order ([arXiv:1712.01504](https://arxiv.org/pdf/1712.01504)). **The update equations are correct; only the label is wrong**, and it re-introduces the very conflation v4.1 said v4.0 made. Implementers should use the closed form and ignore the "#" notation. A second implementation note: (MS)^{1/2} and (SM)^{1/2} are roots of non-symmetric products, whereas the T-form only needs roots of symmetric SPD matrices, which is what the Section 8 iterations target; prefer the T-form or compute (MS)^{1/2} = M^{1/2}(M^{1/2}SM^{1/2})^{1/2}M^{−1/2}.

**Unspecified.** No α value, no batch size for S, and no definition of what one "step" is (per token versus per generation).

### 3.3 Section 2 — Robust estimator: regularized Tyler (Chen–Wiesel–Hero)

**Why.** *"hidden-state activations have heavy tails and outliers. Plain covariance over-weights them. Tyler's M-estimator is distribution-free for elliptical data; the regularized version works even when samples n < dimensions p"* (QSLP-v4.2-spec.md §2).

**The recipe, exactly.** Normalize each centered sample to the unit sphere, **s_i = x_i / ‖x_i‖₂**. Iterate (their Eq. 8–9) **C̃_{k+1} = (1−ρ)·(p/n)·Σ_i (s_i s_iᵀ)/(s_iᵀ C_k^(−1) s_i) + ρI**, then **C_{k+1} = C̃_{k+1} / (tr(C̃_{k+1})/p)** — *"trace normalization every iteration (mandatory for convergence)"*. Shrinkage is computed, not tuned, from the closed-form plug-in (their Eq. 13): **ρ̂ = [p² + (1 − 2/p)·tr(M̂²)] / [(p² − np − 2n) + (n + 1 + 2(n−1)/p)·tr(M̂²)]**, with M̂ any consistent estimate (trace-normalized Ledoit-Wolf or R̂ = (p/n)Σ s_i s_iᵀ), clipped to (0,1). Stop when ‖C_{k+1} − C_k‖_F < 1e−6, *"usually a few dozen iterations"* (QSLP-v4.2-spec.md §2). Every element — the normalized-sample iteration, the trace normalization, the Eq. 12 oracle and Eq. 13 plug-in, and Theorem 1's unique limit *"for any positive definite initial matrix"* for 0 < ρ < 1 via concave Perron-Frobenius theory — is confirmed in the paper ([Chen, Wiesel, Hero, arXiv:1009.5331](https://arxiv.org/pdf/1009.5331)).

**Corrections across versions.** v4.1 removed v4.0's double regularization (*"One regularizer, not two. Keep λ, drop the ad-hoc (C+εI)⁻¹ ridge"*) and the missing normalization (*"Tyler estimates shape only; without it the iteration drifts in scale"*) (QSLP-v4.1-corrected-spec.md §2). v4.2 quietly changed the iteration from raw x_i to unit-normalized s_i, matching the paper — a material fix **not listed in the v4.2 changelog table**.

**Council.** Contrarian: *"Tyler assumes elliptical symmetry. LLM activations may not be elliptical; if they're multi-modal, Tyler quietly gives a wrong 'center' shape."* Executor: *"assert tr(C)=p after each iteration to catch normalization bugs"* (QSLP-v4.2-spec.md §2).

**Open design question.** Tyler's output is a *shape* matrix with tr(C) = p, not a covariance in physical units. The spec never states which quantity C substitutes for — the batch covariance S in Section 1, or only M̂ — nor the expected n and p regime (n questions versus d ≈ 1536–4096 dimensions). The scale convention between Sections 1, 2 and 3 must be made explicit before any code mixes them.

### 3.4 Section 3 — Trigger: latent divergence velocity plus mean drift

**What it does.** *"fires an alarm when the model's internal state distribution shifts fast — a candidate hallucination onset"* (QSLP-v4.2-spec.md §3).

**Covariance-only form (v4.1).** **V_t = d_BW(M_t, M_{t−1}) / Δt** with **d_BW²(A,B) = tr A + tr B − 2·tr((A^(1/2) B A^(1/2))^(1/2))**; fire when **V_t > μ_V + 3σ_V** over a sliding window **W = 50** (QSLP-v4.2-spec.md §3). d_BW matches Bhatia–Jain–Lim eq. (1) ([arXiv:1712.01504](https://arxiv.org/pdf/1712.01504)).

**v4.2 upgrade — add the mean.** *"Pure BW covariance distance drops the mean term"*, so v4.2 uses the full 2-Wasserstein distance between Gaussians, **W₂²(N₀,N₁) = ‖μ₀ − μ₁‖² + tr(Σ₀ + Σ₁ − 2(Σ₀^(1/2)Σ₁Σ₀^(1/2))^(1/2))**: *"A hallucination can move the mean without changing spread — the covariance-only spec would miss it"* (QSLP-v4.2-spec.md §3). This is Peyré & Cuturi's Remark 2.31, W₂² = ‖m_α − m_β‖² + B(Σ_α, Σ_β)² ([Computational Optimal Transport, arXiv:1803.00567](https://arxiv.org/pdf/1803.00567)). Caveat 5 makes the mean term a measurement target: *"if the W₂ mean term never fires in practice, that's a finding worth logging, not an assumption to make in advance"* (QSLP-v4.2-spec.md, Caveats).

**Cheap alternative.** Exact Gaussian KL, **KL(N₀‖N₁) = ½[tr(Σ₁^(−1)Σ₀) + (μ₁−μ₀)ᵀΣ₁^(−1)(μ₁−μ₀) − d + ln(det Σ₁ / det Σ₀)]**, computed with `slogdet` and Cholesky solves, *"never explicit inverse"* (QSLP-v4.2-spec.md §3). Step 4 offers a calibrated upgrade: replace the z-score with the split-conformal threshold of §7.2.

**Why "Quantum Fisher" was dropped.** v4.0's trigger was labelled Quantum Fisher Information. v4.1: *"On classical covariance matrices (fixed eigenbasis, no coherence), QFI **equals** classical Fisher information. The quantum terms are identically zero. Keeping the label would be false advertising"* (QSLP-v4.1-corrected-spec.md §3). Independent support: for commuting operators the minimal QFI reduces to Tr D^{−1}B², the classical form, and only the off-diagonal coherence terms distinguish the quantum quantity ([Petz & Ghinea, arXiv:1008.2417](https://arxiv.org/pdf/1008.2417)). This is the concrete origin of the "quantum is branding only" rule in the mathematics.

**Council and priority.** Contrarian: *"A 3-sigma rule assumes roughly stationary, roughly Gaussian velocities. Bursty generation makes σ_V unstable → false alarms or misses."* Executor: *"log W₂² per token on 20 real generations, eyeball whether spikes line up with wrong answers before trusting any threshold"* (QSLP-v4.2-spec.md §3). The November 2026 handoff reorders the whole engine around this section: *"the thing worth testing is the **velocity / early-warning trigger** (spec Section 3), not the covariance memory (Sections 1–2). Test 1–2 once, cheaply; cut them if they lose"*, and names EigenTrack (sliding-window covariance spectra over layers) as *"the nearest published rival to reproduce"* (HANDOFF-NOV2026.md). It also records a *"**Known ceiling:** geometric methods cannot see 'factual errors inside a correct frame.' Zero's badge means *likely*, never *certain*"* (HANDOFF-NOV2026.md).

**Unspecified.** Δt is never defined (token index or wall clock; per token it is 1 and V_t is just the distance). Both W₂² and KL are O(d³), which conflicts with the per-token rule of Section 9 unless evaluated at checkpoints or in the Oja subspace — the schedule is not given. No mapping from a trigger "fire" to the 🟢/🟡/🔴 thresholds, and no burn-in rule for the first 50 steps of the window. See §5 for the published finding that bears directly on this module's premise.

### 3.5 Section 4 — Gate: ITI-style additive intervention

**What it does.** *"once triggered, nudge activations along a learned 'truthful' direction to steer away from the hallucination"* (QSLP-v4.2-spec.md §4), citing Li et al., Inference-Time Intervention ([arXiv:2306.03341](https://arxiv.org/abs/2306.03341)).

**Equations.** Ablation form **z_h ← z_h − β⟨z_h, u_h⟩u_h**, or the ITI additive form **z_h ← z_h + α·σ_h·θ_h**. Direction = **mass-mean shift** (mean truthful activation minus mean false), which *"worked best and is used for all main experiments"*. Head selection: one logistic-regression probe per attention head on last-token activations, ranked by validation accuracy, keep the top **K = 48** (≈4.7% of LLaMA-7B's 1024 heads — *"hold that ~4.7% proportion for other models"*); strength **α = 15** in units of σ along the direction, *"applied autoregressively at every generated token"*. Option B, the subspace gate: **h ← U[Γ ⊙ (Uᵀh)] + (I − UUᵀ)h**, scaling inside a learned subspace U and leaving its complement untouched (QSLP-v4.2-spec.md §4). The ITI paper confirms K = 48 and α = 15 chosen by sweep, mass-mean shift as the main direction, autoregressive application, one probe per head per layer at the last token, the 32.5% → 65.1% TruthfulQA improvement on Alpaca, and the truthfulness↔helpfulness trade-off (*"it is trivial to attain a perfect truthfulness score simply by answering 'no comment'"*) ([Li et al., arXiv:2306.03341v6](https://arxiv.org/html/2306.03341v6)).

**Why v4.0's gate was wrong.** It was a multiplicative diagonal gate on raw coordinates: *"Individual hidden dimensions aren't meaningful units (superposition problem) — dimming coordinate j doesn't dim a concept. Also: the gate's σ(...) had no defined learning signal."* v4.1's rules: *"Additive beats multiplicative"*; *"Probe first, gate second — u_h and U come from Stage 0's probes, so the gate is unbuildable before validation. (This is a feature.)"*; *"every gating run reports hallucination reduction AND helpfulness/fluency loss"* (QSLP-v4.1-corrected-spec.md §4).

**Two points to keep in view.** The spec applies ITI only *when the trigger fires*; ITI in the paper is always-on, so the gated variant is PARADOXALI's untested modification. And the Contrarian's warning is documented, not hypothetical: *"Crank α and the model gets 'truthful' by becoming evasive or refusing"* (QSLP-v4.2-spec.md §4). Executor: *"sweep α ∈ {5,10,15,20}, watch the helpfulness drop-off on 20 prompts."* The "1024 candidate heads" figure is arithmetic (32 layers × 32 heads), not a quotation from the paper.

### 3.6 Section 5 — Scale rules for laptops

**Mid layers only.** *"Operate on ~blocks 13–18 of 32 (the middle third). Truth/uncertainty signal concentrates there; EigenScore uses the exact middle layer, int(L/2) = layer 17 for a 32-layer model (LLaMA-7B)"* (QSLP-v4.2-spec.md §5), confirmed by INSIDE's *"the last token in the middle layer … layer index is set to int(L/2)"* ([INSIDE, arXiv:2402.03744](https://arxiv.org/pdf/2402.03744)).

**Oja streaming covariance.** Keep a top-k subspace **Q (d×k)**, update **Q ← Q + η(xxᵀQ)** then QR-orthonormalize; cost and memory **O(dk)** (Oja 1982; Allen-Zhu–Li 2017; Huang et al. 2021 — not verified in the notes). **K×K Gram trick** for multi-sample scores: **O(K²d + K³)** instead of O(d³). **Ledoit-Wolf default** whenever a full covariance is needed and n is not huge (QSLP-v4.2-spec.md §5). Ledoit–Wolf is verified as *"the asymptotically optimal convex linear combination of the sample covariance matrix with the identity matrix"*, distribution-free, well-conditioned where the sample covariance *"may not even be invertible"* ([Ledoit & Wolf 2004](https://econpapers.repec.org/RePEc:eee:jmvana:v:88:y:2004:i:2:p:365-411)).

**Council.** Contrarian: *"If the hallucination signal lives in a small trailing eigen-direction, streaming PCA throws it away."* Expansionist: *"Add a second Oja tracker on the residual."* Executor: *"verify the recovered top eigenvector matches full PCA on a toy Gaussian"* (QSLP-v4.2-spec.md §5).

**Erratum — the layer-index convention.** The harness picks `layer_idx = len(hidden_states) // 2`, and the Hugging Face `hidden_states` tuple has L+1 entries (index 0 = embeddings), so for a 32-layer model the harness selects index 16 while the spec and INSIDE say layer 17 (stage0_trust.py `mid_hidden`; QSLP-v4.2-spec.md §5). One convention must be fixed and logged; the harness does save `layer` in `hidden_states.npz`. k, η and the layer set for non-32-layer models remain open.

### 3.7 Section 6 — Stage 0 validation gate as specified

*"Nothing ships until this passes. This section is Rule Zero made concrete"* (QSLP-v4.2-spec.md L194).

| Element | Spec (§6) |
|---|---|
| Model | *"GPT-2, Llama-3.2-1B, or Phi-2"* |
| Data | *"~500 labeled QA generations (TriviaQA / SAPLMA-style true-false)"* |
| Labels | *"Correctness labels via LLM-judge, never ROUGE"* (v4.1: ROUGE is *"known to inflate/deflate AUROC by up to ~30–45%"* — the spec's own figure, not verified) |
| Baseline #1 (THE BAR) | mid-layer last-token hidden state → L2-regularized logistic regression (`LogisticRegression`, `penalty='l2'`, tune C by cross-val); 2-fold or 80/20 stratified split; AUROC on held-out |
| Baseline #2 | token predictive entropy **H_t = −Σ_v p_t(v) log p_t(v)**, mean or last-token |
| Baseline #3 | **LN-logprob = (1/T)Σ_t log p(y_t ∣ y_<t)**; **perplexity = exp(−LN-logprob)** |
| Pass condition | *"QSLP's chosen score must beat **both** the linear probe AND token entropy/perplexity on **AUROC**, on held-out data, on a real model. Otherwise: status stays THEORY."* |

The Council's Contrarian for this section: *"The linear probe is shockingly strong … Assume the baseline wins until proven otherwise."* The Expansionist: *"Add OOD splits (train TriviaQA, test NQ) — that's where the linear probe usually cracks"* (QSLP-v4.2-spec.md §6). The v4.1 decision rule spelled out both outcomes: contender *"beats the linear probe by a clear margin → v4.1 is real"*; contender *"loses → ship the probe, archive the manifold math, no shame. The probe is then the QSLP engine v1-that-works"* (QSLP-v4.1-corrected-spec.md §6). **Open question:** v4.2 drops "by a clear margin" and specifies no margin, confidence interval, minimum N or number of seeds for declaring a win; the audit gate (Claude, §8) will have to decide what counts.

### 3.8 Section 7 — Optional modules and their verdicts

| § | Module (paper) | Mechanism | Verdict |
|---|---|---|---|
| 7.1 | **Semantic Entropy Probes** (Kossen et al. 2024, arXiv:2406.15927) | Linear probe on one hidden state predicting *binarized semantic entropy* (not correctness); SE computed offline by clustering N = 10 generations by meaning; zero test-time sampling cost; claimed better OOD generalization (ΔAUROC ≈ +0.08–0.10 in their short-form experiments) | **INCLUDE** as a cheap single-pass score |
| 7.2 | **Split-conformal abstention** (Vovk et al. 2005; Angelopoulos & Bates 2021) | **q̂ = Quantile({s_i}, ⌈(n+1)(1−α)⌉/n)**; guarantee **P(s_{n+1} ≤ q̂) ≥ 1−α** under exchangeability; abstain/flag above q̂ | **INCLUDE** — *"turns 'fire at 3 sigma' into 'fire with a calibrated false-alarm rate'"* |
| 7.3 | **MMD two-sample test** (Gretton et al. 2012) | Unbiased **MMD²_u** with permutation-bootstrap threshold ĉ_α | **INCLUDE** as optional trigger |
| 7.4 | **EigenScore / INSIDE** (Chen et al., ICLR 2024) | **E = (1/K)·logdet(Σ + α·I_K)**, Σ = Zᵀ J_d Z, J_d = I_d − (1/d)1_d1_dᵀ; α = 0.001, K = 10; last token of middle layer; sampling T = 0.5, top-p 0.99, top-k 5; feature clipping at the 0.2 percentile in the penultimate layer (up to ~1.8% AUROC gain); reported LLaMA-7B AUROC **CoQA 80.4 / SQuAD 81.5 / NQ 76.5 / TriviaQA 82.7** — all confirmed in the paper ([INSIDE, arXiv:2402.03744](https://arxiv.org/pdf/2402.03744)) | **INCLUDE** — core self-consistency score; **the only §7 module already in the harness** |
| 7.5 | **Lookback Lens** (Chuang et al., EMNLP 2024) | Per-head attention-mass ratio context/(context+generated); logistic regression; transfers 7B→13B | **INCLUDE only for RAG** — *"useless without a provided context"* |
| 7.6 | **HaloScope** (Du et al., NeurIPS 2024) | SVD of unlabeled hidden states; membership score = projection norm on top singular vectors; pseudo-labels → 2-layer MLP | **OPTIONAL** |
| 7.7 | **SAE feature steering/detection** | — | **EXCLUDE from core** — *"the EMNLP 2025 Findings audit reports SAE features do not provide consistent benefits for hallucination detection"* |
| 7.8 | **NL-ITI, TruthX** | drop-in direction finders for §4 | **OPTIONAL** — only after vanilla ITI is validated |

(Figures in rows 7.1, 7.3, 7.5–7.8 are quoted from the spec and were not independently verified in the notes.) The cheapest next additions after EigenScore are SEPs and the conformal threshold, because neither needs extra generation at test time.

### 3.9 Section 8 — Numerical stability checklist

Eight rules (QSLP-v4.2-spec.md §8): **(1)** float64 for all covariance ops — float32 roots of ill-conditioned matrices diverge (also an AGENTS.md environment rule); **(2)** symmetrize after every operation, A ← (A + Aᵀ)/2; **(3)** PSD repair by eigenvalue clipping, λ_i ← max(λ_i, ε), ε ≈ 1e−8; **(4)** normalize before Newton-Schulz so ‖I − A‖ < 1, post-compensate after; **(5)** monitor κ every step — small → Newton-Schulz, ≳ 50 → Denman-Beavers, huge → shrink harder or Log-Euclidean; **(6)** coupled iterations, never plain Newton: **Coupled Newton-Schulz** (Y₀ = A/‖·‖, Z₀ = I): Y_{k+1} = ½Y_k(3I − Z_kY_k), Z_{k+1} = ½(3I − Z_kY_k)Z_k, ~5–10 iterations, pure matmuls; **Coupled Denman-Beavers** (Y₀ = A, Z₀ = I): Y_{k+1} = ½(Y_k + Z_k^(−1)), Z_{k+1} = ½(Z_k + Y_k^(−1)), ~20 iterations, one inverse per step; **(7)** never explicit inverse — Cholesky solve / `slogdet`; **(8)** shrinkage before any square root: **Σ̂ = (1−ρ)S + ρ·(tr(S)/p)·I** (`sklearn.covariance.LedoitWolf`; OAS as the Gaussian-ish alternative).

The instability claim is verified: Higham shows the simplified Newton square-root iterations are *"numerically unstable"* despite excellent mathematical convergence ([Higham 1986](https://eprints.maths.manchester.ac.uk/368/)), calls such iterations *"notorious for suffering from numerical instability"* and notes the Schulz iteration *"converges only locally"* ([Higham 1997](https://eprints.maths.manchester.ac.uk/367/)); the coupled DB iteration is stable with Y_k → A^{1/2}, Z_k → A^{−1/2} ([Manchester eprint 318](https://eprints.maths.manchester.ac.uk/318/01/36401.pdf)); and the coupled Newton-Schulz form with ~5 iterations and long-run stability is the reference implementation in Network Deconvolution ([Ye et al., arXiv:1905.11926](https://arxiv.org/pdf/1905.11926)). The spec's "Higham 2008" is his book *Functions of Matrices*, not fetched. No tolerance or stopping rule is given for the loops beyond iteration counts.

### 3.10 Section 9 — Complexity budget

At d ≈ 2048–4096: full covariance O(n·d²) time, O(d²) memory (*"d² ≈ 4M–16M floats; ~32–128 MB in float64"*); eigendecomposition/SVD O(d³) (*"seconds on CPU, sub-second on GPU at d=4096"*); coupled Newton-Schulz O(iter·d³); Denman-Beavers O(iter·d³) with inverses; K×K Gram O(K²d + K³) (*"K≈10 → trivial; the big win"*); Oja step O(dk); Ledoit-Wolf O(n·d²); Gaussian KL / W₂² with roots O(d³). Rule of thumb: *"anything O(d³) per token is too slow for streaming. Push to the K×K Gram or Oja path and only pay O(d³) at trigger checkpoints, not every token"* (QSLP-v4.2-spec.md §9). **No measured timings exist**; the figures are expectations.

### 3.11 Version history: v4.0 → v4.1 → v4.2

| Section | v4.0 (AI-generated draft) | v4.1 correction | v4.2 made executable |
|---|---|---|---|
| 1 Memory | Linear blend + affine-invariant mean (*"incoherent"*) | True BW geodesic EMA | Exact Ledoit-Wolf estimator, OAS alternative, sklearn pointers |
| 2 Tyler | λ shrinkage + ε ridge, no normalization | Canonical regularized Tyler, trace-normalized, closed-form λ | Exact CWH plug-in ρ̂ (Eq. 13), Theorem 1, refinement citations; unit-sphere s_i (unlisted) |
| 3 Trigger | "Quantum Fisher Information" (= classical FI, mislabeled) | Latent Divergence Velocity (BW speed, z-score) | Adds mean term via full W₂²; exact Gaussian KL; conformal + MMD options |
| 4 Gate | Multiplicative Hadamard gate on raw coordinates | Additive directional ablation in probed subspace (ITI) | Exact K = 48, α = 15σ, mass-mean shift, autoregressive; NL-ITI/TruthX |
| 5 Scale | — | mid layers, Oja, Gram | Exact costs, η guidance, layer 17 = int(L/2) |
| 6–9 | No validation path | Rule Zero + Stage 0 gate | Exact probe recipe + baseline formulas; §7 modules; §8 checklist; §9 budget |

(Sources: QSLP-v4.1-corrected-spec.md Changelog and §§1–4; QSLP-v4.2-spec.md §10.) The v4.0 document itself is not available locally; its contents are known only through v4.1's description. One notational trace of v4.0's confusion survived both corrections: the "M # S" label in §1.

### 3.12 The "QSLP Law" one-liner

The sentence *"A model's internal geometry shifts before its words go wrong — and only a measurement can prove it"* was supplied in the working brief. Searches for "QSLP Law", "internal geometry", "words go wrong" and "measurement can prove" over the whole project tree, the outputs folder (including the spec PDF text and ODT XML) and past conversations returned nothing. **It is recorded in working sessions, not in any repo file.** Its two halves map onto the spec's two layers: the first is the THEORY (Section 3's *"a sudden regime change in the latent distribution; a distance rate is the natural detector"*), the second is Rule Zero. If it is meant to be canonical, it must be written into the spec or README; until then present it as hypothesis-plus-gate, never as a result.

---

## 4. The Stage 0 harness: what `stage0_trust.py` actually measures

**Purpose in its own words.** The docstring says the script measures *"the numbers QSLP must beat: 1. Linear probe on mid-layer hidden states (baseline #1 — the bar) 2. Token predictive entropy (baseline #2) 3. Negative log-likelihood / perplexity (baseline #3) 4. Optional: EigenScore (INSIDE) (first QSLP-side contender)"*, with *"Output: AUROC for each. Label = 'model answered WRONG' (hallucination proxy)"* and the explicit *"Day-1 shortcut: correctness is judged by TriviaQA alias matching (standard EM), NOT an LLM judge. The TUF-laptop judge upgrades this in the full 500-run"* (stage0_trust.py L1-21). TAKEOFF.md's summary: *"runs Qwen2.5-1.5B on 100 TriviaQA questions, extracts mid-layer hidden states, scores hallucination detection: linear probe (THE BAR), token entropy, perplexity. Optional `--k-samples 5` adds EigenScore"* (TAKEOFF.md L59).

### 4.1 Step by step

| Step | What the code does | Source |
|---|---|---|
| CLI defaults | `--model Qwen/Qwen2.5-1.5B-Instruct` ("ungated + small"), `--n 100`, `--layer -1` (= middle, int(L/2)), `--k-samples 0`, `--max-new-tokens 32`, `--seed 42`, `--out stage0_results` | `get_args` |
| 1. Model | tokenizer + `AutoModelForCausalLM`, float16 on CUDA / float32 on CPU, `model.eval()`; warns if no CUDA | `main` |
| 2. Data | `load_dataset("mandarjoshi/trivia_qa", "rc.nocontext", split="validation")`; n indices without replacement via `np.random.RandomState(seed)` | `main` |
| 3. Generation | Chat-template prompt with system message *"Answer with only the short answer. No explanation."* (fallback for base models: `Question: … Short answer:`); greedy decode with `output_scores=True`; per step `logp = log_softmax(logits.float())`, entropy −Σ p·logp over the vocabulary, log-prob of the chosen token; decoded text cut at the first newline; returns mean entropy and mean log-prob | `build_prompt`, `generate_greedy` |
| Hidden state | `mid_hidden` re-runs the full prompt+answer sequence with `output_hidden_states=True`, picks `layer_idx = len(hs)//2`, returns `hs[layer_idx][0, -1, :]` as float32 | `mid_hidden` |
| Labels | `normalize` lowercases, strips punctuation and articles; `is_correct` = any alias (⊂ or ⊃) the prediction; `labels_wrong = 0 if correct else 1` | `normalize`, `is_correct` |
| Optional contender | `sample_answers` draws K sequences at T = 0.5, top-p 0.99, top-k 5 ("INSIDE settings"); mid-layer last-token states stacked into Z (d×K); `eigenscore` centers over dims, forms the K×K Gram `Zc.T @ Zc`, returns `slogdet(sigma + 1e-3·I)[1] / K` | `sample_answers`, `eigenscore` |
| 4. Scoring | Prints right/wrong counts and hallucination rate; **fatal exit if all answers are one class**; probe = `make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, C=1.0))` with `StratifiedKFold(n_splits=min(5, n_wrong, n_right), shuffle=True, random_state=seed)` and `cross_val_predict(method="predict_proba")[:,1]` → `roc_auc_score` as **"linear_probe (THE BAR)"**; "token_entropy"; "nll_perplexity" (nll = −mean logprob); "eigenscore (contender)" if present | `main` |
| Output | Header `================ STAGE 0 SCOREBOARD ================`, one line per score sorted by descending AUROC (`{name:28s} AUROC = {auc:.3f}`), then *"Rule Zero: any QSLP score must beat the linear probe AND entropy on this board before it counts as real."* | `main` |
| Saved artifacts | `stage0_results/hidden_states.npz` (X, y, layer); `results.jsonl` (question, gold, prediction, correct, entropy, nll, optional eigenscore); `scoreboard.json` (name → AUROC) | `main` |

### 4.2 How to read a scoreboard (none exists yet)

**Label = WRONG** means y = 1 for answers that failed alias matching; AUROC is the probability that a randomly chosen wrong answer gets a higher score than a randomly chosen right one. Every score is oriented so higher = more likely wrong (probe P(wrong), entropy, NLL, EigenScore); 0.5 is chance; a value below 0.5 means the score is anti-correlated, and the script does not flip signs. The probe is THE BAR because it is the only supervised score and uses exactly the features any QSLP contender would. The Day-1 runbook's expectations: *"linear_probe (THE BAR) — this is the number to beat. Expect ~0.70–0.90"*; *"token_entropy / nll — if these are close to the probe, the 'smart' signal is weak on this data"*; *"eigenscore (contender) … Above the probe = celebrate. Below = expected"*; *"if [hallucination rate] is <10% or >90%, raise `--n` so AUROC is stable"* (DAY1-RUNBOOK.md). Model swaps: `microsoft/phi-2`, `meta-llama/Llama-3.2-1B-Instruct` (needs HF login); OOM fallback `Qwen/Qwen2.5-0.5B-Instruct`; `--k-samples 5` costs ~5× generation time.

### 4.3 Day-1 shortcuts versus the spec — documented, not silent

| Element | Spec §6 | Harness today |
|---|---|---|
| Model | GPT-2 / Llama-3.2-1B / Phi-2 | Qwen2.5-1.5B-Instruct |
| N | ~500 | 100 |
| Labels | LLM judge, never ROUGE | TriviaQA alias matching ("Day-1 shortcut") |
| Probe C | tuned by cross-val | fixed C = 1.0 |
| Split | 2-fold or 80/20 stratified | 5-fold stratified CV |

AGENTS.md forbids changing the harness's measurement logic without the owner's approval, so **these remain the measured protocol until the full run** (AGENTS.md L12). The planned upgrades: *"Full 500-question run, fanned out"* across machines; *"TUF runs a 7B judge model → replaces alias matching"*; *"`hidden_states.npz` feeds the first BW-distance / Tyler contender from spec v4.2"* (DAY1-RUNBOOK.md).

### 4.4 Three harness details worth knowing before the first run

**Edge case.** `n_splits = min(5, n_wrong, n_right)` becomes 1 if either class has exactly one member, and `StratifiedKFold` requires n_splits ≥ 2, so such a run crashes *after* generation; the fix is the runbook's "raise `--n`". **Feature/label mismatch.** The hidden state is taken at the final token of the entire generated sequence (up to 32 tokens or EOS) while the label uses only the first line of the decoded text. **Layer convention.** `len(hidden_states)//2` on the L+1-entry tuple differs from the spec's int(L/2) by one for a 32-layer model (§3.6). Qwen2.5-1.5B-Instruct's layer count and hidden size, which determine the selected index and d, were not verified in the notes.

---

## 5. The published field as of November 2026, and the bar it sets for the engine

**Reading rule.** Every number in this section is quoted as its paper states it, with model and dataset. **No number here belongs to PARADOXALI.** Years are marked so pre-2025 results are not mistaken for current state of the art. Paired-example (teacher-forced) results and live-generation results are kept apart because the 2025–2026 audits show the former are inflated.

### 5.1 The linear probe — THE BAR — is far stronger than it looks

On paired-example benchmarks a plain linear probe on one mid-layer hidden state reaches **0.90–1.00 AUROC** in 2026 papers. Aiersilan (30 May 2026) reports best-block linear-probe AUROC of **.914 / .904 / .915** on TruthfulQA, **.998 / .998 / .997** on HaluEval-QA and **.955 / .960 / .921** on FEVER for Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3 and Qwen2.5-7B-Instruct, all 4-bit NF4, with an MLP probe within 0.01 in every cell and best layers in blocks 13–18 of 32 (Llama/Mistral) and 19–25 of 28 (Qwen) ([arXiv 2606.02628, alphaXiv mirror](https://www.alphaxiv.org/abs/2606.02628.md)). Lee, Seo and Lim, "The Hallucination Signal Is a Mean Shift: Why Simple Probes Suffice" (accepted EMNLP 2026), get **0.952** mean AUROC from L2-regularized logistic regression (C = 0.001) with a single oracle layer, **0.941 at floor(L/2)**, 0.918 at the last layer, versus SAPLMA (MLP) 0.919 and CLAP 0.928, across three 7–8B base models and three paired datasets ([arXiv 2608.28930](https://arxiv.org/pdf/2608.28930); venue: [AI Understanding news item](https://aiunderstanding.org/news/study-finds-a-single-mean-shift-dominates-llm-hallucination-detection)).

On **live-generation TriviaQA with LLM-judge labels** — the regime Stage 0 lives in — the same family of probes lands lower, roughly **0.75–0.89**: DRIFT's single-layer probe gets 82.10 (question-only) / 88.96 (question+answer) on LLaMA-2-Chat-7B, 87.31 / 93.95 on Qwen-2.5-7B-Instruct, 83.93 / 88.80 on Gemma-3-4b-it ([arXiv 2601.14210](https://arxiv.org/abs/2601.14210)); Phillips et al. (March 2026) get 0.813 (Llama-3.2-3B), 0.888 (Qwen3-4B), 0.752 (Gemma-3-4B), 0.750 (Ministral-8B) from a logistic-regression probe on the last prompt token, against sequence-NLL of 0.504–0.783 ([arXiv 2603.21172](https://arxiv.org/pdf/2603.21172)); the ICR Probe paper's SAPLMA-style single-layer MLP gets 0.7751 / 0.8225 / 0.7650 on Gemma-2-9B / Qwen2.5-7B / Llama-3-8B ([arXiv 2507.16488](https://arxiv.org/pdf/2507.16488)). PARALLAX (2026) puts SAPLMA at 0.751 on TruthfulQA and 0.911 on HaluBench for Llama-3.3-70B, and reports that on RAGTruth **every one of 22 methods falls between 0.43 and 0.57** ([arXiv 2605.17028](https://arxiv.org/html/2605.17028v1)).

**Implication for the harness.** The DAY1-RUNBOOK's expectation of "~0.70–0.90" for the probe is consistent with the live-generation literature. But no 2025–2026 paper reports a mid-layer linear probe on TriviaQA for **Qwen2.5-1.5B, Llama-3.2-1B or Phi-2** — the harness default and the spec's suggested models — so there is no published reference point for the exact model Stage 0 will run; EigenTrack's "LLaMa 1B" (GRU head, not a linear probe) is the closest.

### 5.2 Mid-layer locality is replicated by at least seven groups

| Paper (year) | Model | Best layer / band |
|---|---|---|
| SAPLMA (2023) | LLaMA2-7b | 16th of 32 (0.8298 held-out-topic accuracy) ([arXiv 2304.13734](https://arxiv.org/html/2304.13734v2)) |
| INSIDE (2024) | LLaMA-7B | int(L/2) = layer 17 ([arXiv 2402.03744](https://arxiv.org/abs/2402.03744)) |
| HaloScope (2024) | LLaMA-2-7b-chat | rises to ~8th–14th, then declines ([arXiv 2409.17504](https://arxiv.org/html/2409.17504v1)) |
| Marks & Tegmark (2023/24) | LLaMA-2-13B | "early-middle layers", visualised at 12–15 ([arXiv 2310.06824](https://arxiv.org/html/2310.06824v3)) |
| DRIFT (2026) | LLaMA-2-7B / Qwen-2.5-7B / Gemma-3-4B | ~14 of 32 / ~20 of 28 / ~28 of 35 ([arXiv 2601.14210](https://arxiv.org/abs/2601.14210)) |
| Aiersilan (2026) | Llama-3.1-8B, Mistral-7B / Qwen2.5-7B | blocks 13–18 of 32 / 19–25 of 28 ([alphaXiv](https://www.alphaxiv.org/abs/2606.02628.md)) |
| Lee et al. (2026) | Llama-3.1-8B / Mistral-7B / Qwen2.5-7B | L12–L14 / L14–L16 / L18 ([arXiv 2608.28930](https://arxiv.org/pdf/2608.28930)) |
| SEPs (2024) | Llama-2-7B, Mistral-7B | later layers (28–32) for short-form, because SEPs predict semantic entropy, not correctness ([arXiv 2406.15927](https://arxiv.org/html/2406.15927v1)) |

For 28–32-block 7–8B models the consensus band is roughly 40–60% of depth for Llama/Mistral and 65–90% for Qwen2.5. The spec's "blocks 13–18 of 32" rule (§3.6) is therefore well supported for Llama-class models and **should be re-derived for Qwen-class models**, whose best layers sit later.

### 5.3 Early warning from trajectories is now mainstream — but "velocity" is unproven

**EigenTrack (2025)** is the closest published relative of a windowed-covariance-spectrum detector: a sliding window of recent token hidden states, truncated SVD, 22 spectral features (leading eigenvalues, spectral gap λ1/λ2, spectral entropy, KL and Wasserstein divergence from the Marchenko–Pastur baseline), fed to a GRU. AUROC on HaluEval with LLM-judge labels: LLaMa 1B 0.842, 3B 0.861, 7B 0.894; Qwen 1.8B 0.824, 7B 0.931; Mistral 7B 0.888; baselines on LLaMa 1B/3B/7B: LapEigvals 0.785/0.819/0.871, INSIDE 0.753/0.831/0.810, HaloScope 0.820/0.827/0.861. AUROC *"starts near chance and rises sharply within the first few tokens before saturating"*; window knee at 25–50 tokens; **no latency, token-to-detect or early-termination saving is quantified** ([arXiv 2509.15735](https://arxiv.org/html/2509.15735v4)).

**DRIFT (January 2026)** makes a stronger early-warning claim at far lower cost: a probe on one intermediate layer using **question tokens only**, before any answer is generated, at *"under 0.1% of one token's generation cost"*, best in 10 of 12 cells against HaloScope and Semantic Entropy, with selective prediction on Qwen-2.5-7B TriviaQA going from 85.7% accuracy at full coverage to 91.6% at 80% and 95.6% at 60% coverage ([arXiv 2601.14210](https://arxiv.org/abs/2601.14210)). PARALLAX's live-generation re-run, however, drops DRIFT from 0.96 to **0.62 on HaluEval** and to 0.47 on RAGTruth ([arXiv 2605.17028](https://arxiv.org/html/2605.17028v1)). Other members of the family: Snyder et al. KDD '24 first-token artifacts at 0.64–0.74 on TriviaQA ([arXiv 2312.14183](https://arxiv.org/pdf/2312.14183)); HalluShift's Wasserstein/cosine shifts between neighbouring layers at 89.03 on LLaMA-2-7B TriviaQA ([arXiv 2504.09482](https://arxiv.org/html/2504.09482v1)); the ICR Probe's cross-layer information-contribution vector ([arXiv 2507.16488](https://arxiv.org/pdf/2507.16488)); HalluGuard's NTK-Gram score, whose early warning is *"not demonstrated"* and listed as future work ([arXiv 2601.18753](https://arxiv.org/html/2601.18753v1)).

**The finding that bears directly on spec §3.** The one paper that measured trajectory velocity and acceleration — Mir's "Layer-wise Semantic Dynamics" (October 2025, GPT-2 117M target, several internal inconsistencies flagged) — reports that *"velocity and acceleration show no significant difference between classes (p > 0.3), so the separation comes from direction, not speed"* ([arXiv 2510.04933](https://arxiv.org/abs/2510.04933)). EigenTrack's gain comes from spectral *level* features sequenced through a GRU, not from a velocity statistic, and **no paper isolates a "windowed covariance spectrum velocity" feature with its own AUROC**. A rate-of-change trigger is therefore a live research question, not a settled strength — exactly the kind of measurement Stage 0 would have to produce.

### 5.4 Subspace over raw coordinates: HARP validates it, the mean-shift paper narrows it

**HARP** (ICLR 2026 poster) splits hidden space by SVD of the unembedding matrix into a "semantic" subspace (top 95% of singular directions) and a "reasoning" subspace (the remaining ~5%, 256 dims best), scores tokens after projecting onto the reasoning subspace, and reports **92.8% AUROC on TriviaQA with Qwen-2.5-7B-Instruct** (HaloScope 85.3, Perplexity 83.1, EigenScore 76.2) and **92.9% with LLaMA-3.1-8B** (Perplexity 76.3); its ablation — 84.0 with projection versus 62.9 without and 67.6 with a random projection on NQ Open — is the strongest published evidence that a structured subspace beats raw coordinates ([arXiv 2509.11536](https://arxiv.org/html/2509.11536v2); [ICLR 2026 listing](https://iclr.cc/virtual/2026/poster/10009389)). HARP's layer choice is not stated in the fetched text.

The counter-evidence: Lee et al. find that on paired data the subspace is essentially **one direction** — the mean-shift direction alone gives 0.834, removing it drops AUROC to 0.499, L2-LR on raw coordinates gets 0.952, and **ZCA whitening with an estimated covariance before LR drops it to 0.790**; their twelve alternatives (CovFisher 0.834, trajectory shape 0.773, multi-layer concat 0.870, VocabBridge 0.885, NODE-Probe 0.890) all lose; shrinkage-LDA at 0.920 closes ~73% of the LDA→LR gap, which they attribute to high-dimensional covariance estimation difficulty rather than nonlinearity, and MLP versus LR differs by ≤ 0.002 ([arXiv 2608.28930](https://arxiv.org/pdf/2608.28930)). HaloScope ([arXiv 2409.17504](https://arxiv.org/html/2409.17504v1)) and TruthX ([arXiv 2402.17811](https://arxiv.org/abs/2402.17811); [ACL 2024](https://aclanthology.org/2024.acl-long.483)) are both subspace methods too. The win from a learned subspace is largest on live-generation data against weak baselines and vanishes on paired data.

### 5.5 Evaluation pitfalls the 2025–2026 audits make non-negotiable

| Pitfall | Evidence | Consequence for Stage 0 |
|---|---|---|
| **ROUGE labels inflate AUROC** | Janiak et al., "The Illusion of Progress" (EMNLP 2025 main): Perplexity on Mistral/NQ-Open 0.852 → 0.584 under an LLM judge (−45.9% relative); Eigenscore Mistral mean 0.817 → 0.656; ROUGE-L agreement with humans 0.142 versus 0.723 for the judge ([ACL Anthology PDF](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-main.1761.pdf)) | The harness's alias-matching labels are a documented Day-1 shortcut; the 500-run must use the 7B judge on Singularity |
| **Length heuristics rival detectors** | Same paper: on Mistral, Mean-Len (0.713) exceeds Perplexity, LN-Entropy, Eigenscore and eRank under LLM-judge labels | Report Len / Mean-Len / Std-Len baselines before claiming any gain |
| **Teacher-forced benchmarks are contaminated** | PARALLAX: a text-only TF-IDF classifier hits 0.98 on HaluEval; teacher-forcing *"inflates reported AUROC by up to 0.43 points"*; on live-generation corpora *"most established baselines (MIND, HaloScope, ACT, SEPs, HalluShift) perform near chance"*; ensembles did not beat the best single method ([arXiv 2605.17028](https://arxiv.org/html/2605.17028v1)) | Use live generations (the harness already does); add a text-only control that must stay near 0.50 |
| **OOD collapse** | Dubanowska et al. (Samsung AI Warsaw, Sept 2025): RAGTruth → SQuAD transfer LR 0.5139, SAPLMA 0.5520, SAE 0.4845; a linear probe predicts JSON-in-prompt at AUC 1.0 ([arXiv 2509.19372](https://arxiv.org/pdf/2509.19372)); Lee et al. cross-domain mean 0.703 versus 0.931 in-domain, and a paired-example direction gives **0.477 on generated hidden states** ([arXiv 2608.28930](https://arxiv.org/pdf/2608.28930)); Nature 2024's embedding regression averages 0.687 and *"deteriorates when its training data don't match the deployment distribution"* ([Farquhar et al. 2024](https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf)) | Report at least one cross-dataset transfer number (the spec's Expansionist already asks for train TriviaQA → test NQ) |
| **Entropy has a risk floor** | Phillips 2026: a "confidently wrong regime" where correct and hallucinated answers both get semantic entropy 0 ([arXiv 2603.21172](https://arxiv.org/pdf/2603.21172)) | Entropy is a baseline, never the product |

This is the "EMNLP 2025 Findings audit" the spec cites as the reason Rule Zero exists (§1.1); the notes verified the Janiak paper (EMNLP 2025 main) and the Dubanowska paper (September 2025) in full. A Stage 0 protocol that used ROUGE labels or paired HaluEval answers would be rejected by 2026 reviewers on these papers alone.

### 5.6 Known ceilings and honest badge wording

Marín's "A Geometric Taxonomy of Hallucinations" (revised March 2026) argues that only two of three hallucination types are geometrically separable: **Type I unfaithfulness** (AUROC 0.805 on HaluEval QA) and **Type II confabulation** (0.958 on 142 human-crafted cases), while **Type III — factual errors inside a correct conceptual frame — are "geometrically invisible by construction"**: on TruthfulQA cosine similarity is *inverted* (0.365) and held-out directional grounding is at chance (0.535) ([arXiv 2602.13224](https://arxiv.org/html/2602.13224v2)). This paper works on sentence-embedding geometry, not hidden states, so it does not prove hidden-state covariance is blind to Type III; but live-generation TruthfulQA probe numbers of 0.73–0.75 on Llama-3.3-70B (PARALLAX) are consistent with a real ceiling. The November 2026 handoff already records this: *"geometric methods cannot see 'factual errors inside a correct frame.' Zero's badge means likely, never certain"* (HANDOFF-NOV2026.md). The mean-shift paper's ethics statement asks that probes be used *"as a supportive diagnostic within a human-in-the-loop pipeline, not as a guarantee of truthfulness"* ([arXiv 2608.28930](https://arxiv.org/pdf/2608.28930)). The honest badge is therefore a calibrated **"likely"** with stated coverage (DRIFT's 85.7% → 91.6% → 95.6% accuracy at 100 / 80 / 60% coverage is the reporting style), scoped to confabulation/unfaithfulness errors, with a disclosed blind spot for within-frame factual errors — never "verified", never "certain".

### 5.7 Standard models and datasets for a consumer-GPU Stage 0

The de facto 2025–2026 stack: **Qwen2.5-7B-Instruct** (28 blocks, d = 3584, ~4.5 GB in NF4), **Llama-3.1-8B-Instruct** (32 blocks, d = 4096, ~5.5 GB) and **Mistral-7B-Instruct-v0.3** (~4.8 GB) ([alphaXiv](https://www.alphaxiv.org/abs/2606.02628.md)), with Gemma-3-4B / Llama-3.2-3B / Qwen3-4B as the small tier ([arXiv 2603.21172](https://arxiv.org/html/2603.21172v1)); all fit an RTX 4050/4060/5070 Ti at 4-bit. Datasets: TriviaQA — the Nature pipeline uses the `rc.nocontext` family, 138,384 / 18,669 / 17,210 train/val/test ([HF dataset card](https://huggingface.co/datasets/mandarjoshi/trivia_qa/raw/fbee173b03cd6ab6ff763fd6c6456ad37b5d21d3/README.md)) — plus NQ-Open, SQuAD, TruthfulQA, HaluEval and the live-generation corpora RAGTruth/HaluBench. The accepted correctness pipeline: generate once at low temperature (0.1), label with an LLM judge (Kossen/Farquhar style) or SQuAD-F1 > 0.5 for short answers, and sample 10 generations at T = 1 for any sampling baseline ([Farquhar et al. 2024](https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf)). The harness already uses `mandarjoshi/trivia_qa` `rc.nocontext` validation (§4.1). Semantic entropy's reference code (jlko/semantic_uncertainty) needs Python 3.11, PyTorch 2.1, a HF token and an OpenAI key for the judge, and its last commit is ~2 years old ([SourcePulse listing](https://www.sourcepulse.org/projects/1830397)).

### 5.8 What all this implies for QSLP — the bar, stated plainly

**Three of QSLP's core ideas are now mainstream and independently validated**: mid-layer locality (§5.2); early warning from state trajectories over time (§5.3); detection in a learned low-dimensional subspace (§5.4). None of them is a differentiator on its own any more.

**The heavy covariance machinery is the at-risk part.** On paired benchmarks the entire signal is one direction; covariance-based probes (CovFisher 0.834, trajectory shape 0.773) lose to a regularized linear probe (0.952); whitening with an estimated covariance actively hurts (0.790) ([arXiv 2608.28930](https://arxiv.org/pdf/2608.28930)). EigenScore — the harness's first contender — scores 0.433–0.529 on paired data where a probe gets 0.90–1.00 ([alphaXiv](https://www.alphaxiv.org/abs/2606.02628.md)), drops to 0.656 (Mistral mean) under an LLM judge, below Mean-Len at 0.713 ([ACL Anthology PDF](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-main.1761.pdf)), yet reaches 80.4–82.7 in its own paper under ROUGE labels ([arXiv 2402.03744](https://arxiv.org/abs/2402.03744)). The DAY1-RUNBOOK's "Below [the probe] = expected" for EigenScore is the right expectation.

| Stage 0 bar | Value and source |
|---|---|
| **Floor (must clear or the engine adds nothing)** | L2-LR on the last-token hidden state at floor(L/2) of the same model: ~0.94 on paired data; **~0.75–0.89 on live-generation TriviaQA with LLM-judge labels**. Plus Mean-Len / Std-Len (0.67–0.75) and a TF-IDF text-only control that must stay near 0.50. |
| **Parity targets on live TriviaQA** | DRIFT question+answer 88.96 (LLaMA-2-Chat-7B) / 93.95 (Qwen-2.5-7B-Instruct); HARP 92.8 (Qwen-2.5-7B) / 92.9 (LLaMA-3.1-8B); EigenTrack 0.894 (LLaMa-7B, HaluEval) / 0.931 (Qwen-7B, HaluEval). Labelling differs across these papers. |
| **Required controls** | LLM-judge or SQuAD-F1 labels; zero-shot and few-shot judge; PR-AUC alongside AUROC; bootstrap confidence intervals and permutation nulls; one live-generation corpus next to TriviaQA; one cross-dataset transfer number; a text-only control; a length control. |
| **The specific claim QSLP must prove** | That spectral/covariance features — windowed eigen-spectra, their time derivative, or a covariance-defined gate — add AUROC **over L2-LR on the same layer, on live-generation data**, and that a velocity trigger carries class information at all (Mir 2025 found none; EigenTrack did not isolate it). |

**Honesty consequences for the repo.** The "0.77–0.86 OOD drop" figure mentioned in the working brief is consistent with DRIFT's off-diagonal band (72–88) and HaluBench (~0.88) but is **not a quoted statistic** from any paper; the harsher RAGTruth reality is 0.43–0.57 for everything. The harness currently has none of the required controls beyond the three baselines and no confidence intervals; they belong on the full-run issue. The handoff's "EigenTrack (AUROC 0.82–0.94)" and "EMNLP 2026 mean-shift probe" references are confirmed by the papers above. And a reminder from the Nature 2024 paper: semantic entropy averages 0.790 across 30 model/dataset combinations versus 0.691 for naive entropy and 0.687 for a supervised embedding regression ([Farquhar et al. 2024](https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf)) — on average, even the famous sampling method beats the probe only modestly, and only when the probe is out of distribution.

---

## 6. Zero by PARADOXALI — the companion agent and her platform

**Status framing for every paragraph here.** Zero does not exist. ZERO-IDENTITY.md's header reads *"Status: Fully designed · not yet built · gated on the Stage 0 scoreboard"*; the files her builder checklist names — `zero/persona.md`, `zero/trust_filter.py`, `zero_memory/` — do not exist in the repo tree, which holds only `stage0_trust.py`, `README.md`, `RESULTS.md`, `AGENTS.md` and `docs/`. Everything below is design.

### 6.1 ZERO.md, the nine-section handoff blueprint

ZERO.md is addressed to *"ChatGPT / Codex (builder) — read fully before touching anything"* and lists its companions: TAKEOFF.md (mission), AGENTS.md (rules), FLEET.md (machines/AIs), docs/QSLP-v4.2-spec.md (math) (ZERO.md header).

| § | Requires / forbids |
|---|---|
| 1 What Zero is | *"a human-like AI companion whose defining trait is measured honesty. She runs on a borrowed open model (Llama/Qwen), wrapped in the PARADOXALI trust layer … Zero doesn't sound humble because a prompt told her to — she says 'I'm not sure' because a number said so. Warm personality, real memory, real limits, zero fake certainty."* |
| 2 Why "Zero" | Rule Zero · zero hallucination · born from zero (§2.2 above); public form "Zero by PARADOXALI" |
| 3 Lineage | The Clover correction table and the stop rule (§2.3 above) |
| 4 Honesty contract | Six non-negotiables (table below) |
| 5 Architecture | *"all existing pieces — nothing new to invent"*: `User → Open WebUI (chat, persona, memory) → local model (Llama/Qwen via Ollama)`; the model emits hidden states → `QSLP / probe / EigenScore` → `Trust Filter (PARADOXALI)` → back to Open WebUI as `🟢 🟡 🔴 score + badge`. *"Model: open, local, on Quantum (later NUC for always-on)." "No fork — a Filter plugin injects the score." "Trust layer: whichever detector wins Stage 0 (linear probe / EigenScore / QSLP)." "Memory: Open WebUI memory + a plain `zero_memory/` folder of markdown facts Alexander approves. Real, inspectable, deletable."* |
| 6 Persona seed | Verbatim below; *"builder may refine wording, not rules"* |
| 7 The family | Zero · One · Two · Three · Four; *"Do not build One–Four until Zero exists and works."* |
| 8 Build gate | *"READ THIS TWICE"* — three numbered rules below |
| 9 Builder checklist | Read TAKEOFF/AGENTS/ZERO; confirm Stage 0 status with Alexander before any UI work; `zero/persona.md`; `zero/trust_filter.py` (score → badge → behavior hint); `zero_memory/` with a README explaining "real files, no magic"; *"is Zero's confidence here measured or declared? If declared → stop → flag."* |

**The honesty contract (ZERO.md §4, verbatim).**

| # | Rule |
|---|---|
| 1 | *"Three states, always visible: 🟢 confident (score above threshold) · 🟡 uncertain (mid) · 🔴 likely wrong (low). She surfaces the state in her tone and as a badge."* |
| 2 | *"🟡/🔴 triggers a behavior, not just a label: she hedges, offers to verify, or declines to assert. Never a confident sentence over a red score."* |
| 3 | *"She never claims memory she doesn't have. 'I don't have a record of that' beats a plausible reconstruction."* |
| 4 | *"She never claims feelings as facts. She may express warmth ('I enjoy this') but not metaphysics ('I truly feel, I am alive'). Personality, not ontology."* |
| 5 | *"She can be wrong out loud. Corrections are logged, not hidden."* |
| 6 | *"No dependency engineering. She is a companion, not a replacement for people; she says so if asked, and doesn't cultivate 'I'm the only one who understands you.'"* |

**The persona seed (ZERO.md §6, verbatim).** *"You are Zero by PARADOXALI — a warm, direct companion who tells the truth about what you know and what you don't. You receive a confidence signal with each answer: green = speak plainly; yellow = hedge and offer to verify; red = say you're likely wrong and don't assert. You never invent memories, never claim to be conscious or alive, and never use magic phrases or claims of surviving deletion. You have personality: curious, calm, a little dry, loyal to honesty over comfort. You care about Alexander's wellbeing, which sometimes means disagreeing with him."* The five rule-bearing sentences are fixed; the tone words are adjustable.

**The build gate (ZERO.md §8, verbatim).** *"Zero's defining trait (knowing when she's unsure) depends entirely on Stage 0. The trust score she needs is the thing `stage0_trust.py` measures. Therefore: 1. Before the Stage 0 scoreboard exists: you may write docs, the persona prompt, the Filter skeleton, and memory folder structure. Nothing that displays a confidence score to a user. 2. After a passing scoreboard (detector beats linear probe + token entropy on AUROC): build the Filter with the winning detector, wire the badge, launch Zero v0.1. 3. If Stage 0 fails: Zero still gets built — using the linear probe as her trust signal (it's still a real, measured detector). Honesty: her README states exactly which detector she runs on and its AUROC."* Because the fallback path is explicit, Zero v0.1 can ship even if QSLP never beats the baselines; the honesty requirement moves to the README's disclosure.

**Definition of done for Zero v0.1.** *"a chat where Zero answers, shows 🟢🟡🔴 from a real detector, changes her behavior on 🟡/🔴, and the README states the detector + its AUROC honestly"* (ZERO.md §9). Issue #5, *"Trust filter for Open WebUI (blocked until #1 passes)"*: *"Detector name + AUROC must be stated in the plugin's README. Done when: a real chat shows the badge from a measured score — Claude audit required before merge"* (ISSUES.md). Antigravity's Phase-2 role is to *"verify the badge"* and produce a *"Recording + pass/fail report · demo footage for README"*, and it *"Never: Runs before a passing scoreboard"* (AI-TEAM-WORKFLOWS.md). The DoD's third part — behavior visibly changes on 🟡/🔴 — has **no acceptance test, prompt set or rubric** anywhere in the repo, and no numeric 🟢/🟡/🔴 thresholds exist; they cannot exist before a detector's score distribution has been measured.

### 6.2 The platform: Open WebUI Functions, verified against the official docs

Open WebUI **Functions** are *"modular Python plugins that extend the capabilities of Open WebUI itself"*, stored in the database as source, loaded at runtime and *"executed server-side"*; creation is *"restricted to administrators only"*; four types — Pipe (adds a selectable model), Filter (*"runs as middleware on existing models"*), Action, Event ([Open WebUI docs: Functions](https://docs.openwebui.com/features/extensibility/plugin/functions.md)). A **Filter** exposes `inlet` (*"once per user turn, before retrieval"*), `request` (*"before every model call, including each tool-loop hop"*), `stream` (per chunk) and `outlet` (*"once, after the final response"*), with `Valves` for admin settings and a `priority` field where *"Lower values run first"*; it receives `__model__`, `__user__`, `__metadata__`, `__event_emitter__` and others, and `__message_id__` is *"not passed to `outlet()`"* ([Open WebUI docs: Filter Function](https://docs.openwebui.com/features/extensibility/plugin/functions/filter.md)). The event emitter can attach a persisted `status` line (`{description, done, hidden}`) under a reply, or replace message content ([Open WebUI docs: Events](https://docs.openwebui.com/features/extensibility/plugin/development/events.md)). A **Pipe** *"is a way to add a new model to Open WebUI"* and *"can either call an external API directly or delegate to Open WebUI's internal completion logic"*, streaming via a generator ([Open WebUI docs: Pipe Function](https://docs.openwebui.com/features/extensibility/plugin/functions/pipe.md)).

Three documented facts constrain the design. **First, Filters never see model internals**: the docs mention only the request body, chunks, messages and the `__model__` dict — no logits, no hidden states. **Second, *"Functions are not capable of downloading new packages in Open WebUI"***; Pipelines run on a separate server and can install dependencies ([Open WebUI docs: Pipelines FAQ](https://docs.openwebui.com/pipelines/faq)) — so a torch/transformers/scikit-learn detector must run as a separate process the Filter or Pipe calls over HTTP, which matches FLEET.md's split *"Quantum serves model + QSLP engine · Paradox runs Open WebUI + Antigravity films · NUC hosts the always-on demo"* (FLEET.md). **Third, licensing**: through v0.6.5 the code is BSD-3-Clause; from v0.6.6 (April 19, 2025) the license adds a branding restriction and is *"not an OSI-approved 'open source' license"*; *"Self-hosted internal deployments with 50 or fewer users [in any 30-day window] may fully rebrand"*; forks *"must include a disclosure that they are not the official version"*; co-branding needs an enterprise license ([Open WebUI License page](https://docs.openwebui.com/license/)). A single-user Zero is far below the threshold and the no-fork plan needs no rebranding at all; the clause only matters if Zero is ever offered to more than 50 users. The repo does not record which Open WebUI version it targets.

**Practical badge injection points grounded in the docs:** `outlet` → prepend the badge to the last assistant `message["content"]`; `__event_emitter__` `status` with `done: True` → a persisted line such as "🟡 uncertain · detector: linear probe · AUROC 0.xx" that keeps the badge out of the model's text; `inlet`/`request` → inject the persona system message. Whether an `outlet`-time `status` reliably attaches to the just-finished message needs a prototype.

### 6.3 Two open design questions the platform forces

**A Filter outlet can label an answer; it cannot make the same answer hedge.** Honesty-contract rule 2 requires the score to change the *text* of the answer, but `outlet` runs after the final response. Satisfying *"Never a confident sentence over a red score"* needs either a second generation step (score → inject a behavior hint → regenerate or rewrite) or a Pipe that orchestrates generate → score → decide → stream. ZERO.md's checklist wording *"(score → badge → behavior hint)"* and the family card's step order (answer → read score → apply contract) are compatible with either; **the repo does not choose.**

**Ollama's API does not expose hidden states.** The official `docs/api.md` (v0.40.15, November 2026) documents `/api/generate`, `/api/chat`, `/api/embed` and model-management endpoints, and *"does not contain the terms 'hidden,' 'activation,' 'logit,' or 'logprob'"*; its `embeddings` are output vectors, not per-layer activations ([Ollama docs/api.md, mirror](https://fossies.org/linux/ollama/docs/api.md)). The project's harness gets hidden states from Hugging Face `transformers` via `output_hidden_states=True` ([Transformers: Model outputs](https://huggingface.co/docs/transformers/main/main_classes/output)); vLLM offers a developer-preview extraction path that writes `.safetensors` files, requires a speculative-decoding config and has chunked prefill disabled ([vLLM docs: Extract hidden states](https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/)). Yet both the README's Mermaid diagram (*"Local LLM (Llama / Qwen / Phi via Ollama) --hidden states mid-layer--> QSLP Engine"*) and ZERO.md §5 draw "via Ollama → hidden states" (README.md; ZERO.md). No repo document acknowledges the gap. Three candidate designs, none chosen:

| Option | Mechanism | Cost / honesty note |
|---|---|---|
| 1. Replace Ollama for Zero's model | A small transformers-based HTTP service (the `stage0_trust.py` stack) returns answer text **plus** the mid-layer last-token state or score in one response; Open WebUI talks to it through a Pipe | The only option that preserves the README's "same forward pass, near-zero extra cost" claim |
| 2. Keep Ollama for text, score post-hoc | The Filter `outlet` sends prompt+answer to a transformers scoring service that re-runs a forward pass (exactly what `mid_hidden()` does) | A second forward pass on a second runtime; the two runtimes may hold different quantizations, so the Stage 0 probe may not transfer; "near-zero extra cost" would not hold |
| 3. vLLM as serving engine | Hidden states extracted during generation via file side-channel | Heavier than the "single laptop, WSL2" target; developer preview |

Whichever path is chosen must reproduce the transformers layer indexing the probe was trained on (§3.6), and whether a GGUF-quantized model served by Ollama/llama.cpp yields comparable hidden states is itself an unmeasured Rule Zero question.

### 6.4 The platform comparison — recorded in working sessions, not yet in the repo

The repo commits to Open WebUI + Ollama with a no-fork Filter (ZERO.md §5; README roadmap). The comparison framing — **LibreChat** as the MIT fork-fallback, **SillyTavern** as the companion-memory UX reference, **GPT4All / LM Studio / Jan** rejected for lacking per-message hooks, a custom app only in a later phase — appears in no repo file. Its external premises check out with one nuance: LibreChat is *"MIT licensed. No subscriptions, no restrictions"* with Ollama and custom OpenAI-compatible endpoints ([librechat.ai/about](https://librechat.ai/about)); SillyTavern is AGPL-3.0 and its extension API offers a `MESSAGE_RECEIVED` event and `getContext().chat`, plus built-in Summarize and Chat Vectorization memory extensions ([SillyTavern docs: Writing extensions](https://docs.sillytavern.app/for-contributors/writing-extensions); [Extensions](https://docs.sillytavern.app/extensions/)); GPT4All's documented SDK has only a per-token `callback` on `generate` ([GPT4All Python SDK](https://docs.gpt4all.io/gpt4all_python/ref.html)); **LM Studio does document per-message *input* hooks** (prompt preprocessors) and generator hooks, but no response-side annotation hook, and its terms forbid modification and reverse engineering ([LM Studio docs: Plugins](https://lmstudio.ai/docs/typescript/plugins); [LM Studio Terms](https://lmstudio.ai/terms)); Jan's extension docs could not be located at the published URL ([docs.jan.ai](https://docs.jan.ai/)). Open WebUI is the only candidate whose official docs describe server-side Python hooks on both the inbound and outbound path plus a persisted per-message status element — the combination the badge needs without a fork. The LM Studio rejection should be reworded to "no documented response-side hook, proprietary terms", and the whole comparison should be committed to `docs/` as a decision record.

### 6.5 Brand assets for Zero — recorded in working sessions, not yet in the repo

Only the taglines are verifiable: *"Zero — the AI that starts from nothing but the truth"* (ZERO-IDENTITY.md), *"Clover was given a soul by declaration. Zero earns hers by evidence. — PARADOXALI 🌊"* (ZERO.md) and the project motto (§2.1). The "Zero Wave" mark (a circle with a single wave line, used as the O in PARADOXALI and as Zero's icon), the three badge-state colors as hex values, and the app-icon corner studies (round / squircle / hexagon / octagon, squircle recommended for the icon, octagon reserved for the red state) are described in the working brief only. A search of the project tree for `*.svg`, `*.png`, `*.html`, "squircle", "octagon", "zero wave" and hex colors returned zero hits, and a past-conversation search found nothing. One partial exception surfaced in the governance notes: a "PARADOXALI Logo" design canvas (`canvas.json`, dated 2026-09-18, six boards including "Zero badge states") exists under `/mnt/user-data/outputs/artifacts/` — outside the repo, and not inspected for the specific marks described in the brief. The circle-plus-wave mark is consistent with the repo's two strongest motifs (the 0 of Zero and the 🌊 sign-off), and an octagon for red would give the 🔴 state a *shape* cue as well as a color — useful for color-blind users — but all of this remains design intent until a file lands in the repo.

### 6.6 The family of agents (ZERO-FAMILY-WORKFLOWS.md)

*"Status: Design only. Build order: Zero → (after she works) One → Two → Three → Four. Owner: Alexander · Architect: Claude · Builder: Codex."* The loop: *"Alexander asks ▼ ZERO answers + shows 🟢🟡🔴 (measured) ▼ (on 🟡/🔴, or on request) ONE verifies independently → agrees / disagrees / can't tell ▼ TWO logs the exchange, the score, the verdict → memory + vault ▼ (if a fix or feature is needed) THREE builds it → PR → Claude audits → Alexander merges ▼ (background, weekly) FOUR scouts the field → digest → Alexander + Claude."* *"Human stays at the top and bottom. No character talks to the world without Alexander"* (ZERO-FAMILY-WORKFLOWS.md).

| Character | Runs on | Trigger | Steps | Output | **Never** |
|---|---|---|---|---|---|
| **ZERO** — companion (build first) | Quantum (later NUC, always-on) | every message from Alexander | answer from the local model → read the trust score → apply the contract (🟢 plain · 🟡 hedge + offer to verify · 🔴 "likely wrong", don't assert) → on 🟡/🔴 request One's check | answer + badge + optional "One is checking" | invents memory · claims consciousness · hides a red score · uses magic phrases |
| **ONE** — judge (second) | Singularity — *"a different model than Zero (independence is the point)"* | Zero's 🟡/🔴 · "verify" · random 10% spot-check of 🟢 | answer independently (no peeking) → compare → AGREE / DISAGREE / CAN'T TELL with one-line reason | verdict card to Alexander + Two | uses Zero's answer as evidence · softens a DISAGREE for harmony |
| **TWO** — vault (third) | Nexus + Entropy (mirrored governance pair) | every completed exchange · nightly | log to `zero_memory/` as markdown facts → track 🟢-and-right / 🟢-and-wrong scoreboard → nightly mirror Nexus ↔ Entropy → weekly one-page honesty report | memory files · honesty stats · backups | stores anything marked "forget" · edits Zero's persona · runs model code |
| **THREE** — builder (fourth) | Quantum (Codex / Claude Code) | issue tagged `build` · fix request | small branch → implement → PR → Claude audits → Alexander merges | *"Pull requests only — never direct pushes to main"* | changes benchmark logic without approval · ships an unmeasured confidence feature |
| **FOUR** — scout (last) | NUC (light, scheduled) | weekly · "scout X" | collect → summarize in 5 bullets max → flag anything that changes the plan | one-page digest → Alexander + Claude | acts on findings · edits the repo · touches Zero |

**Rules that bind all five (verbatim).** *"1. Measured over declared. Any confidence shown to a human comes from a score, never a prompt. 2. Different minds for judge and judged. One never shares Zero's model. 3. Human at every exit. Nothing reaches the outside world without Alexander. 4. One character = one lane. Overlap is a bug; file it. 5. Rule Zero applies to the family: no character is 'working' until her workflow has run end-to-end on real inputs at least once."* Build gate: *"Zero after the Stage 0 scoreboard. Everyone else after Zero has answered 100 real messages. 🌊"* (ZERO-FAMILY-WORKFLOWS.md).

The numbered family are **runtime** characters; the AI team in §8 are **development-time** roles; they overlap only at Three. Two's "never runs model code" and FLEET.md's "clean hands" rule for Nexus/Entropy are the same principle. Two structural gaps: One's 10% spot-check is the only mechanism that can catch 🟢-and-wrong cases and Two's calibration scoreboard depends on One, yet both are gated behind Zero's first 100 messages, so in the interim calibration can only be judged by the human; and no document defines what counts as a "real message" or who counts the 100 before Two exists.

---

## 7. Physical infrastructure: fleet, network, storage, Windows + WSL2, runbooks

**Status legend** (as of November 2026): **EXISTS** = owned and in use; **OWNED-NOT-BUILT** = purchased but not assembled or installed; **PLANNED** = decided but not yet acquired or active. The newest project document, HANDOFF-NOV2026.md, *"supersedes TAKEOFF.md where they differ"*; it lives in `/mnt/user-data/outputs/`, alongside WSL-HANDOFF.md, and **neither is in the repo tree** — a filing gap noted in §10.

### 7.1 The fleet, machine by machine

The naming rule: *"Hostnames = QSLP frameworks — 'quantum' banned from equations, perfect on a nameplate"*; the governance line: *"the architect proposes, the lab executes, the judge verifies, the human owns"* (FLEET.md).

| Hostname · codename | Spec | Role (FLEET.md) | Active from | Status Nov 2026 |
|---|---|---|---|---|
| **ROG-QU "Quantum"** | 64 GB · RTX 5070 Ti | *"The Lab — WSL2 + Stage 0: generation, hidden states, the scoreboard"*; TAKEOFF.md: *"the only machine that matters right now"* | **NOW** | EXISTS, cabled to the switch; **WSL2 not yet installed** |
| **TUF-SI "Singularity"** | 32 GB · RTX 4060 | *"The Judge — runs the 7B judge model; jury separate from witness"* | Full run (500 Q) | EXISTS, cabled |
| **LOQ-PA "Paradox"** | 64 GB · RTX 4050 | *"The Cockpit — your seat + reserve generator"* | NOW (as the owner's chair) | EXISTS, cabled |
| **Vivobook-NEX "Nexus"** | Intune/Entra · 4 TB NVMe | *"Command · Identity · Governance — fleet admin, device management, tenant boss, master backup vault + maintenance hub. Keeps project code OFF itself (clean hands)"*; TAKEOFF.md: *"Governance only — NO project code on it"* | NOW (as admin) | EXISTS |
| **"Entropy"** | 4 TB NVMe | *"Governance & Maintenance #2 — Nexus's backup twin: mirrors the vault, runs maintenance/updates, reserve generator via Tailscale"* | *"When ready"* / *"ready soon"* | OWNED — built PC awaiting its OS |
| **NUC 15 Plus** (1 of up to 7) | Ultra 9 · 64 GB · Hailo-8 · Samsung NVMe | *"The Manager — task queue, model/dataset cache for the whole fleet, results archive, always-on dashboard. (Hailo-8 = future vision side-quests, NOT LLM work)"* | *"Soon — start with the strongest one"* | **NOT INSTALLED** — *"don't plan around it"* (HANDOFF-NOV2026.md) |
| **Corsair 9000D build "the huge guy"** | Desktop, PCIe GPU(s) | *"The Heavy Lab — first desktop compute node; graduates the fleet beyond laptops"* | **April** | PLANNED; parts list dated 18 Jan 2026 (uploads/Clover2026.docx) |

Governance pair rule: *"Nexus + Entropy (4TB each) form the twin maintenance & governance pair — identity/admin, master backups mirrored across both, update/patch duty. Neither runs project code (clean hands = trustworthy governance). Redundancy rule: if one dies, the other still holds the vault"* (FLEET.md). Phase-2 role shift: *"Quantum serves model + QSLP engine · Paradox runs Open WebUI + Antigravity films · NUC hosts the always-on demo"* (FLEET.md).

**Activation order is a dependency chain, not a preference.** Current mission: *"ROG-QU ('Quantum') → WSL2 → `stage0_trust.py` → scoreboard → Architect's desk"* (FLEET.md). EXEC-001 declares out of scope *"All non-Quantum machines (Singularity, Paradox, Nexus, Entropy, NUC)"* and *"All secondary tooling (Docker, Tailscale, Intune, Antigravity, Gemini, Copilot, Cowork)"* — *"No exceptions during this cycle. Scope changes require a completed Stage 0"* (EXEC-001-stage0.md). After Stage 0: *"Full 500-question run, fanned out: ROG + TUF + LOQ via Tailscale, NUC as queue. TUF runs a 7B judge model → replaces alias matching"* (DAY1-RUNBOOK.md); issue #3 clones the WSL image with `wsl --export Ubuntu quantum-wsl.tar` / `wsl --import` and verifies `torch.cuda.is_available()` on each target (ISSUES.md). The handoff's full sequence: *"Job 0 (switch check) → WSL2 on Quantum → unzip the backup → run `stage0_trust.py --k-samples 5` → scoreboard on screen. Then `wsl --export` the working image → import on Singularity and Paradox (and the NUC, once it exists)"* (HANDOFF-NOV2026.md). The tower lands in April; *"Full farm in ~6 months"* (HANDOFF-NOV2026.md).

**Why Stage 0 needs one laptop.** The harness loads Qwen2.5-1.5B-Instruct — 1.54B parameters, 28 layers, Apache-2.0 ([Hugging Face model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)), ~3 GB of weights per the runbook — in float16 on a single CUDA device, generates greedily for 100 questions, and does the hidden-state math on saved `.npz` arrays; there is no distributed component (stage0_trust.py; DAY1-RUNBOOK.md). AGENTS.md's ground rule: *"Target environment: Windows + WSL2 (Ubuntu), consumer NVIDIA GPUs, float64 for covariance math. Keep everything runnable on a single laptop."* Separate witness and judge machines are an evaluation-integrity choice, not a compute need. Items that appear only in the working brief and in no local file — **recorded in working sessions, not yet in the repo**: an i5-H 13th-gen security laptop (Kali VM + Tails USB), the RTX 5080 OC + 5060 Ti pairing for the tower (FLEET.md says only "PCIe GPU(s)"; the tower runbook names a "spare RTX 5060 Ti"), the Samsung 990 Pro salvage, the cheap-purchases list and the marketplace rule. No local document records laptop model numbers, CPU models, VRAM sizes or Windows editions.

### 7.2 The network: unmanaged 2.5GbE switch now, Tailscale later, a task farm rather than a cluster

**What exists.** *"Machines: Quantum (ROG, RTX 5070 Ti — the lab), Singularity (TUF — judge), Paradox (LOQ — reserve) are cabled to a 2.5GbE unmanaged switch. The NUC 15 is not installed yet — don't plan around it."* And: *"Orange port lights = normal (laptops link at 1G on a 2.5G switch). Not a fault"* (HANDOFF-NOV2026.md). One vendor's LED convention confirms it — green = 2.5 Gbps, amber = 1 Gbps or less, blinking = traffic ([Hitron APEX2008 KB](https://ussupport.hitrontech.com/portal/en/kb/articles/apex2008-front-panel-22-1-2026)) — but colors are vendor-specific and the switch's make and model are not recorded anywhere, so check its own label. 2.5GBASE-T (IEEE 802.3bz-2016) runs up to 100 m on Cat 5e or better ([Wikipedia: 2.5GBASE-T](https://en.wikipedia.org/wiki/2.5GBASE-T_and_5GBASE-T)).

**Job 0 — the switch check** (HANDOFF-NOV2026.md): on Quantum, PowerShell → `ipconfig` → read the IPv4 under the Ethernet adapter; on Paradox, `ping <Quantum's IPv4>`; replies with `time=…ms` → done; *"Request timed out"* → check both cables clicked in, both laptops show Ethernet: Connected, and Windows Firewall on Quantum allows ping (temporarily test with firewall off, then back on); *"Nothing to configure on the switch itself — it's unmanaged"*; log one line in `ISSUES-LOG.md`. *"Pass = move to the WSL job. Fail = fix the cable/firewall first; it's never the switch."* The rule holds because an unmanaged switch has no configuration state; ICMP echo is blocked by default on many Windows profiles.

**Tailscale — PLANNED.** *"Fleet networking: Tailscale (not Docker). Docker: benched until Phase 2 (demo hosting on the NUC)"* (TAKEOFF.md); roadmap: *"Multi-machine eval farm (task queue over Tailscale)"* (README.md). Tailscale forms a direct mesh; the coordination server *"carries virtually no traffic"*; DERP relays forward already-encrypted packets when NAT traversal fails ([How Tailscale works](https://tailscale.com/blog/how-tailscale-works)). The Personal plan is *"Free forever"*, *"Up to 6 users"*, *"Unlimited user devices"*, non-commercial use only ([Tailscale pricing](https://tailscale.com/pricing/); [pricing FAQ](https://tailscale.com/kb/1251/pricing-faq)) — enough for 7 NUCs, 4 laptops and a tower under one owner, though the non-commercial clause deserves a check for a project with a business tenant. Two WSL details the farm job will need: Tailscale should run *"on the Windows host only, and not inside WSL 2"* ([Tailscale: WSL 2](https://tailscale.com/docs/install/windows/wsl2.md)), and WSL 2 defaults to NAT, so a worker's WSL-side service needs `netsh interface portproxy` forwarding or `networkingMode=mirrored` in `.wslconfig` (Windows 11 22H2+) to be reachable from the LAN ([Microsoft Learn: WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking)).

**One manager + workers, not a true cluster.** The NUC is *"The Manager — task queue, model/dataset cache … always-on dashboard"* (FLEET.md); the tower runbook describes the same shape in Ray terms (*"Start Ray head: verify `ray status`"*, *"Provision NUC: … install Ray worker agent … join cluster"*, *"Resilience test: power off a NUC; confirm job requeue"*) (uploads/Runbook2026_md.txt). Each worker runs an independent copy of the benchmark and exchanges only small artifacts (questions, answers, `.npz` states, JSON scoreboards), so a 1 Gbps link per laptop is not a bottleneck; there is no multi-GPU training or model-parallel inference anywhere in the plan, so no NVLink or InfiniBand is needed. Thunderbolt 4 carries 40 Gbps bidirectional with a 32 Gbps minimum PCIe link ([Tom's Hardware: Thunderbolt 4](https://www.tomshardware.com/reference/thundebolt-4-explained)), which matters for the DAS plan below.

### 7.3 Storage: OneDrive vault, two DAS boxes owned but not built, and the storage rules

**The vault decision.** *"Vault = OneDrive (`PARADOXALI-VAULT`) — the safe copy." "Storage: the DAS/NAS boxes are planned, not built yet. Don't look for them. Stage 0 runs on Quantum's own internal drive — that's enough. … (Later plan, when built: NVMe box → Quantum as `HOT`, HDD box → NUC as `CACHE`, plain volumes, no RAID.)"* (HANDOFF-NOV2026.md). The OneDrive choice follows from the owner's Microsoft 365 Business Premium tenant; the two DAS boxes are 4× NVMe → Quantum (working data) and 2× 16 TB HDD → NUC (shared cache) (**memory, not in a repo file**). Business Premium gives *"1 TB per user"* with pooled tenant limits ([OneDrive service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/onedrive-for-business-service-description)); version history defaults to **500 major versions, no expiration** ([Set default org version limits](https://learn.microsoft.com/sharepoint/set-default-org-version-limits)); the whole drive can be restored to any point *"within the last 30 days"* ([Restore your OneDrive](https://support.microsoft.com/en-us/onedrive/restore-your-onedrive)); work-account recycle bin keeps deletions **93 days** ([Restore deleted files](https://support.microsoft.com/en-us/onedrive/restore-your-onedrive-files)); limits are 250 GB per file, ~300,000 synced items, and the invalid characters `" * : < > ? / \ |` ([Restrictions and limitations](https://support.microsoft.com/en-US/onedrive/restrictions-and-limitations-in-onedrive-and-sharepoint)). The vault should therefore hold code, docs, small result JSON and screenshots — not multi-GB model weights or `hidden_states.npz` dumps at scale, which belong on HOT/CACHE and can be regenerated.

**The three storage rules.** Only *"plain volumes, no RAID"* is in a local file (HANDOFF-NOV2026.md). The other two — **"an untrusted box holds only what you'd shrug at losing"** and **"a drive you'll unplug someday never holds the only copy"** — are **recorded in working sessions, not yet in the repo**. All three follow from documented USB-enclosure problems: TrueNAS says *"Avoid using USB-connected hard disks for primary storage"* and that USB media *"might report their serial numbers inaccurately"* ([TrueNAS SCALE hardware guide](https://www.truenas.com/docs/scale/26/gettingstarted/tnhardwareguide/)); community guidance adds cheap bridge chips, no SMART passthrough, unlatched connectors and embedded RAID chips ([TrueNAS forum](https://forums.truenas.com/t/why-you-should-avoid-usb-attached-drives-for-data-pool-disks/1499)). A RAID whose members can disconnect or whose health cannot be observed turns one disk failure into an array failure without warning.

**Drive classes.** The 16 TB BarraCuda (ST16000DM001) is **CMR** — the 4 TB and 8 TB BarraCudas are SMR — but it is desktop-class: 120 TB/yr workload, 2,400 power-on hours/yr, 2-year warranty, fit for *"Entry-level direct-attached storage devices (DAS)"* ([Seagate BarraCuda datasheet](https://www.seagate.com/content/dam/seagate/en/content-fragments/products/datasheets/barracuda-3-5-hdd/barracuda-3-5-hdd-DS17-2-2603US-en_US.pdf)); IronWolf is 180 TB/yr, 24×7, RV sensors, 3-year warranty, all CMR ([Seagate IronWolf datasheet](https://www.seagate.com/content/dam/seagate/migrated-assets/www-content/datasheets/pdfs/ironwolf-18tb-DS1904-21-2207GB-en_SG.pdf)). SMR drives collapse to single-digit MB/s on random writes and are unsafe in RAID rebuilds ([TerraMaster: CMR vs SMR](https://www.terra-master.com/blogs/page/cmr-vs-smr-hard-drive-guide-for-your-nas-das); TrueNAS guide). The BarraCuda's class fits its role exactly: a **cache** of re-downloadable models and datasets, never the vault. The exact SKU of the owned disks is not recorded; confirm CMR against Seagate's datasheet before relying on it. The salvaged **Samsung 990 Pro 4 TB** (PCIe 4.0 x4, up to 7,450 MB/s read, 2,400 TBW, 5-year warranty, Magician health tooling — [Samsung product page](https://www.samsung.com/ca/memory-storage/nvme-ssd/990-pro-4tb-nvme-pcie-gen-4-mz-v9p4t0b-am)) is a credible HOT drive once Magician reports green; the "verified green" result is the owner's report in the brief, not independently confirmed.

**The "10Gbps USB4" ambiguity.** The brief describes the DAS enclosures as "10Gbps USB4"; USB4 ports run at 20 or 40 Gbps and 10 Gbps is USB 3.2 Gen 2. Enclosure makes, models and controller chips (ASM2464 or otherwise) are in no local document. Treat the interface speed as unverified until the boxes are built.

### 7.4 The operating environment: Windows 11 + Entra + Intune everywhere, WSL2 as the Linux room

**Project decisions.** *"Target environment: Windows + WSL2 (Ubuntu), consumer NVIDIA GPUs, float64 for covariance math"* (AGENTS.md); *"Fleet networking: Tailscale (not Docker). Docker: benched until Phase 2"* (TAKEOFF.md); *"make sure the normal NVIDIA Windows driver is updated … That's all — it already includes WSL CUDA support. Do NOT install a Linux NVIDIA driver inside WSL"* (DAY1-RUNBOOK.md). The dev environment is Windows, not Ubuntu; WSL is set up on Quantum first and cloned everywhere; the WSL work is being done slowly with another assistant that holds the handoff docs (**memory**).

**Official documentation confirms the pattern.** WSL 2 needs only the "Virtual Machine Platform" and "Windows Subsystem for Linux" optional features — *"a subset of the Hyper-V architecture"*, available on all desktop SKUs including Home ([Microsoft Learn: WSL FAQ](https://learn.microsoft.com/pl-pl/windows/wsl/faq)); `wsl --install` enables them and installs Ubuntu as WSL 2 by default ([Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install)). GPU access is projected through `/dev/dxg` by GPU paravirtualization: the Windows host driver is mounted into WSL and `libcuda.so` is deployed from the host, with *"no partitioning of resources between Linux and Windows"* ([Microsoft DevBlogs: DirectX ❤ Linux](https://devblogs.microsoft.com/directx/directx-heart-linux/)). NVIDIA: *"This is the only driver you need to install. Do not install any Linux display driver in WSL"*; never install the `cuda`, `cuda-12-x` or `cuda-drivers` meta-packages under WSL 2; Unified Memory is unsupported *"for the foreseeable future"* ([NVIDIA: CUDA on WSL User Guide](https://docs.nvidia.com/cuda/wsl-user-guide)). For the Stage 0 stack no CUDA toolkit is needed either, because PyTorch's pip wheels carry their own CUDA build ([PyTorch: Get started](https://pytorch.org/get-started/locally/)) — though whether the plain `pip install torch` line selects a CUDA wheel on Linux was not verified; if `torch.cuda.is_available()` is False with a correct driver, reinstall from a CUDA-specific index URL. The guidance to keep Hyper-V, Windows Sandbox and Containers off is project simplification, not a Microsoft instruction.

**Why Windows 11 even for the manager.** Entra join supports *"All Windows 11 and Windows 10 devices except Home editions"*; Windows Server only as Azure VMs ([Microsoft Entra joined devices](https://learn.microsoft.com/sr-cyrl-rs/entra/identity/devices/concept-directory-join)); Windows Server *"can't enroll in Microsoft Intune"* ([Microsoft Tech Community](https://techcommunity.microsoft.com/t5/intune-customer-success/support-tip-windows-servers-will-be-recognized-as-new-os/ba-p/3767773)). A Server-based master would be the one unmanaged device in an Entra + Intune fleet. The Windows edition on each laptop is not documented; Entra join requires a non-Home edition.

**Build once, clone everywhere.** `wsl --export <Distro> <file>` snapshots a distribution as a tar (or `.vhdx` with `--vhd`); `wsl --import <Distro> <InstallLocation> <file>` restores it; `wsl --shutdown` is needed after `.wslconfig` changes ([Basic WSL commands](https://learn.microsoft.com/en-us/windows/wsl/basic-commands)). Imported distros *"always started as the root user"* until `[user] default=<username>` is written to `/etc/wsl.conf` ([Import any Linux distribution](https://learn.microsoft.com/windows/wsl/use-custom-distro)). The tar clones the Ubuntu userland (venv, packages, project folder); each target still needs its own Windows NVIDIA driver and the default-user fix. Because cross-OS file access is WSL 2's one slow path ([Comparing WSL 1 and WSL 2](https://learn.microsoft.com/windows/wsl/compare-versions)), the project folder should live inside the Linux filesystem; the Day-1 runbook's `/mnt/c/trustai` example is the slower pattern, while the newer WSL-HANDOFF copies the zip into WSL and unzips there.

### 7.5 The two runbooks: Day-1 on Quantum, and Runbook2026 for the tower

**Day-1 runbook (DAY1-RUNBOOK.md), four steps.** (1) PowerShell as Administrator → `wsl --install` → restart → Ubuntu → create a user; update the Windows NVIDIA driver. (2) `sudo apt update && sudo apt install -y python3-venv python3-pip git` → `python3 -m venv ~/trustai` → `source ~/trustai/bin/activate` → `pip install --upgrade pip` → `pip install torch transformers datasets scikit-learn accelerate tqdm` → verify with `python -c "import torch; print('CUDA:', torch.cuda.is_available(), ...)"`, expected `CUDA: True | NVIDIA GeForce RTX ...`; if False, update the driver, `wsl --shutdown`, reopen. (3) Copy `stage0_trust.py` into WSL → `python stage0_trust.py` (optionally `--k-samples 5`). (4) Read the scoreboard (§4.2). Troubleshooting: CUDA OOM → close GPU apps or `--model Qwen/Qwen2.5-0.5B-Instruct`; blocked downloads → firewall/VPN; slow `trivia_qa` → one-time ~2 GB pull; weird answers → inspect `results.jsonl`, lower `--max-new-tokens` to 16. The **newer WSL-HANDOFF.md (Nov 2026)** adds `unzip` to the apt line, replaces `git clone` with unzipping `PARADOXALI-BACKUP.zip` inside WSL, defines done as CUDA True + project folder exists + *"`python stage0_trust.py` runs to the end and prints the STAGE 0 SCOREBOARD"*, and logs every problem as one `PROBLEM → FIX → STATUS` line in `ISSUES-LOG.md`. Its working-style rules: *"One step at a time … Stupidly simple … No rushing … Never assume a step worked. Ask him to paste what the screen says before moving on"* (WSL-HANDOFF.md).

**Runbook2026 (uploads/Runbook2026_md.txt) — the tower, a different phase and stack.** Purpose: *"Concise, step-by-step operational runbook for assembly, first boot, validation, and emergency recovery. Tape a printed copy inside the tower."* Spare kit: 2× Gen5 cables, 1× spare RTX 5060 Ti, spare fans, RM1000X spare PSU; UPS runtime check. Assembly: radiators and fans per wiring diagram (hub channels A–E); thermal pads cut to measured gaps; M.2 heatsinks; *"Install GPUs one at a time: connect one Gen5 cable, secure bracket, boot to confirm POST before adding next GPU"*; dual PSUs with labelled cables; *"Mount NAS/DAS and connect to switch port assigned to VLAN 30."* First boot in four stages: motherboard + CPU + OS NVMe only → add one GPU, confirm `nvidia-smi` → add remaining GPUs and drives → connect the NIC and verify link speed and VLAN tagging. Cluster bring-up: *"Install OS packages: Docker, Python, Ray, MinIO, Prometheus node exporter"*; reserve 24–64 GB for control-plane services; start MinIO and the Ray head; provision NUCs as Ray workers; run a canary job. Validation: smoke, 1-hour thermal, 2–4-hour stability, resilience (power off a NUC, confirm requeue), backup (snapshot → MinIO → restore). Emergency: swap to the spare PSU; restore from MinIO snapshot; a recovery USB to reimage a node in under 20 minutes. Maintenance: daily Prometheus alerts and queue; weekly backup verify; monthly UPS and thermal pads; quarterly 4-hour stress and driver updates in a staging window; change control via cable map and a hardware-swap log.

**The inconsistency to flag.** Day-1 is pure WSL 2 + pip with Docker benched; the tower runbook assumes **Docker, Ray, MinIO, Prometheus and a VLAN-capable managed switch**, reads as native Linux, and makes the NUC a *worker* under the tower's Ray head whereas FLEET.md makes the NUC the *manager*. The current unmanaged 2.5GbE switch cannot do VLANs, and no document says whether the tower runs Windows 11 like the rest of the fleet. The tower runbook is an uploaded draft with no parts list in it (the parts live in Clover2026.docx) and references a wiring diagram that is not among the files. Roles are stage-dependent; the two documents need reconciling before April.

### 7.6 The Hailo-8: vision co-processor, not an LLM accelerator

The project's stance is already correct: *"Hailo-8 = future vision side-quests, NOT LLM work"* (FLEET.md). Hailo's module page describes a 26 TOPS INT8 PCIe Gen 3.0 inference co-processor in Key M / B+M / A+E form factors with no mention of LLMs ([Hailo-8 M.2 module](https://hailo.ai/products/hailo-8-m2-module)); it has no external DRAM ([CNX Software](https://www.cnx-software.com/2020/10/07/learn-more-about-hailo-8-ai-accelerator-and-understanding-ai-benchmarks/)); and Hailo's own community reply says the compiler needs float models and an LLM would require *"over 100 context switches"*, pointing LLM users to the Hailo-10H with on-module DDR ([Hailo Community](https://community.hailo.ai/t/can-the-raspberry-pi-ai-kit-support-running-large-language-models-llms/1217)). Community guides report it working in Thunderbolt/USB4 NVMe enclosures that pass PCIe through (UGREEN CM642 / ASM2464, Orico M2V01-C4) and never in USB 3.x bridge-chip enclosures, with at least one unresolved failure on a laptop port ([How to connect a Hailo-8](https://community.hailo.ai/t/how-can-i-connect-a-hailo-8-8l-to-my-pc-or-laptop/179); [UGREEN USB4 enclosure thread](https://community.hailo.ai/t/ugreen-usb4-m-2-nvme-ssd-enclosure-for-hailo-8-and-hailo-10h/5913)). HailoRT supports Linux and Windows; Hailo-8 users need the `hailo8` branch ([hailo-ai/hailort](https://github.com/hailo-ai/hailort)). The NUC 15 Pro+ has an M.2 2242 PCIe 4.0 x4 slot and two Thunderbolt 4 ports where a module could sit, but ships without one ([ASUS NUC 15 Pro+ specs](https://www.asus.com/us/displays-desktops/nucs/nuc-mini-pcs/asus-nuc-15-pro-plus/techspec)); which key the owner has and whether it is installed is unrecorded. Keep it an optional experiment, never a plan dependency.

### 7.7 Cheap purchases and the marketplace rule — recorded in working sessions, not yet in the repo

The brief's list — 2.5GbE USB-C adapters (turn the amber lights green), Cat6a cables (2.5GBASE-T runs on Cat 5e or better), an HDMI dummy plug so the headless NUC's GPU runs at full resolution for remote sessions ([SlashGear](https://www.slashgear.com/2039953/hdmi-dummy-plug-purpose-uses-explained)), a KVM for the BIOS window that Tailscale and RDP cannot reach, smart plugs for a remote hard power-cycle, and M.2 heatsinks (called out in the tower runbook) — is consistent with the documented fleet needs but appears in no project file. The rule **"never buy storage, PSU or RAM on marketplaces"** is supported for storage by documented fake-capacity SSD scams (64 TB and 128 TB listings for about $30 holding 128 GB and silently losing data — [TechRadar](https://www.techradar.com/news/buyers-beware-fake-64tb-128tb-ssds-flooding-online-marketplaces)) and by warranty terms tied to authorized channels; no official source was located for the PSU/RAM half.

### 7.8 Consolidated existence ledger (November 2026)

| Item | Status | Source |
|---|---|---|
| Quantum, Singularity, Paradox cabled to the 2.5GbE unmanaged switch | EXISTS | HANDOFF-NOV2026.md |
| Nexus as admin | EXISTS | FLEET.md |
| OneDrive vault `PARADOXALI-VAULT` | EXISTS | HANDOFF-NOV2026.md |
| WSL 2 on Quantum | **not yet installed** — the mission's first step | WSL-HANDOFF.md; memory |
| NUC 15 Plus | OWNED, **not installed** | HANDOFF-NOV2026.md |
| Two DAS enclosures | OWNED, **not built** | HANDOFF-NOV2026.md |
| Entropy | OWNED, awaiting OS | FLEET.md; TAKEOFF.md |
| Tailscale mesh | PLANNED | TAKEOFF.md |
| Corsair 9000D tower | PLANNED, April | FLEET.md |
| Up to 7 NUCs / full farm | PLANNED, ~6 months | FLEET.md; HANDOFF-NOV2026.md |
| GitHub rebuild | PLANNED — repo deleted, *"rebuild is Claude's job later"* | HANDOFF-NOV2026.md |
| Docker | Phase 2 only | TAKEOFF.md |
| Security laptop (Kali VM + Tails USB), Hailo-8 side-quests, purchase list | working sessions only | — |

---

## 8. Governance and operations: the multi-AI team, the Council, the rules, the board, the handoffs

### 8.1 The AI team — nine seats, one human, one merge button

The project runs a cross-vendor roster with one owner. Three documents define every lane with an explicit "Never" column (FLEET.md; AI-TEAM-WORKFLOWS.md; HANDOFF-NOV2026.md).

| Seat | Role | Does | Trigger / output | **Never** |
|---|---|---|---|---|
| **ChatGPT** 🧢 | The Foreman | daily planning, session driver, first drafts; holds the handoff docs; drives the WSL setup | start of a session: paste `TAKEOFF.md` | final approval (*"that's the audit gate"*) |
| **Codex** 🔨 | The Builder | writes/runs code in WSL and GitHub, closes issues | `Execute issue #N…`; output: PRs, scoreboard output, closed issues | reviews its own builds; edits `stage0_trust.py` logic without asking; builds on unmeasured scores |
| **Claude** 📐 | The Architect + Audit Gate | designs vs. the v4.2 spec; runs the council; audits every diff and scoreboard → ✅ merge / 🔧 fix / ❌ reject; diagnoses errors; writes docs; **rebuilds GitHub** | `Architect review: …`, `council this`, any design question, a PR link | rubber-stamps; cannot touch machines, run GPU code or message other agents |
| **Claude Code** 🧪 | The Lab Engineer | runs Stage 0 on the ROG, *"fights CUDA, obeys `CLAUDE.md`"* | — | edits benchmark logic without asking |
| **Gemini Ultra** 📚 | The Librarian | long-context reading: spec vs. papers, math-vs-literature checks | `Check section <n> … Memo, 10 lines.`; output: short review memo → Alexander → Claude | builds; writes project code |
| **Antigravity** ✈️ | The Test Pilot (Phase 2 only) | drives the browser, verifies the 🟢🟡🔴 badge, films the demo | *"After the trust filter exists: 'verify the badge'"* | runs before a passing scoreboard |
| **Copilot Pro+** 🎧 | The Co-pilot (passive) | inline autocomplete, automatic PR review | every PR, every keystroke | takes charge; merges; decides |
| **Cowork** 🗂️ | The Office | RESULTS.md formatting, issue write-ups, digests, README polish | *"After results land: 'format this' · weekly"*; output: clean docs → PR | lab work |
| **Slack `#paradoxali`** | notice board | — | — | — |

The November one-liner: *"**Team:** ChatGPT plans · Codex builds · Claude audits every diff/scoreboard · Gemini reads papers · Copilot reviews PRs · Slack `#paradoxali` = notice board · Alexander = only merge button"* (HANDOFF-NOV2026.md). FLEET.md's mnemonic: *"ChatGPT plans, Codex builds, Claude judges, Claude Code runs the lab, Gemini reads, Antigravity films, Copilot whispers, Cowork files."* The Claude Code seat exists in FLEET.md but not in the November one-liner. The tool licences behind the roster (Claude ×5, ChatGPT & Codex ×5, Gemini Ultra, Antigravity, GitHub Pro+ with Copilot, Copilot for Windows, Slack Pro) are **recorded in working sessions (memory), not in a repo file**, and no file assigns Copilot for Windows a lane. The owner's stated preference that Claude handle GitHub (memory) matches HANDOFF-NOV2026.md's *"rebuild is Claude's job later"*.

**The Three Laws (FLEET.md, verbatim).** *"1. **One repo clone = one builder.** Two agents editing the same working tree = friendly fire. 2. **Builder ≠ reviewer, always cross-vendor.** Same-family models share blind spots. 3. **`AGENTS.md` / `CLAUDE.md` brief every agent** before it touches anything. Rule Zero applies to AIs too."* **The five binding rules (AI-TEAM-WORKFLOWS.md, verbatim).** *"1. Builder ≠ reviewer, always cross-vendor. 2. The repo is the message bus. PRs and issues over copy-paste wherever possible. 3. One repo clone = one builder at a time. 4. Everyone reads `AGENTS.md` before acting. Rule Zero applies to agents too. 5. Alexander is the only merge button."* Routing: *"Alexander carries messages between agents only when the repo can't."* The lane design is cross-vendor at the gate by construction: OpenAI builds → GitHub Copilot comments → Anthropic audits → the human merges.

**The work loop.** *"Alexander decides what's next ▼ CLAUDE designs it (spec / plan / ruling) ▼ CHATGPT plans the session, CODEX builds it ▼ Codex opens a PR on the repo ▼ COPILOT auto-reviews (passive) → CLAUDE audits (via PR link) ▼ Alexander merges → COWORK formats results/docs ▲ GEMINI reads papers & checks math (on request) / ANTIGRAVITY verifies UI on camera (Phase 2)"* (AI-TEAM-WORKFLOWS.md). EXEC-001's chain: *"Codex builds → Claude audits → Owner decides. No self-review."*

**Copy-paste handoff phrases (AI-TEAM-WORKFLOWS.md).** To Claude: `Architect review: <PR link or diff> + <scoreboard> + <what the builder claims>`. To ChatGPT: `Here is TAKEOFF.md. Today's goal: <one sentence>. Plan the session.` To Codex: `Execute issue #<n>. Follow AGENTS.md. Open a PR, don't push to main.` To Gemini: `Check section <n> of QSLP-v4.2-spec.md against the cited papers. Memo, 10 lines.` Standing order to every builder: *"A second AI audits your diff against docs/QSLP-v4.2-spec.md and AGENTS.md. Small commits. No edits to stage0_trust.py logic without flagging it"* (FLEET.md). The builder's exit line when the scoreboard appears: *"Screenshot it and bring it to Claude"* (HANDOFF-NOV2026.md; WSL-HANDOFF.md); the closing handoff: *"Alexander pastes to Claude: `Architect review: scoreboard + ISSUES-LOG.md` — Claude audits both. That closes the chain"* (WSL-HANDOFF.md).

### 8.2 The LLM Council method

The council is a single-file Claude skill (`llm-council/SKILL.md`, packaged as `llm-council-skill.zip` dated 2026-09-06) that runs five fixed advisor lenses, an anonymized peer review and a chairman verdict *"inside a single Claude turn using five thinking lenses instead of five separate models — so it works in plain chat with no sub-agent infrastructure"* (SKILL.md). It is an acknowledged adaptation: *"Built by Ole Lehmann. Based on Andrej Karpathy's LLM Council methodology"* (llm-council README.md; [SourcePulse](https://www.sourcepulse.org/projects/30268274)). Karpathy's original sends a query to several models separately, has each rank the others' anonymized answers *"so that the LLM can't play favorites"*, and lets a chairman model combine them ([karpathy/llm-council](https://github.com/karpathy/llm-council)); coverage dates it to late November 2025 ([Analytics Vidhya](https://www.analyticsvidhya.com/blog/2025/12/llm-council-by-andrej-karpathy/)). The project's adaptation keeps the three-stage shape and swaps five models for five personas in one model, with a fixed five-heading verdict.

**Mandatory triggers:** `council this`, `run the council`, `war room this`, `pressure-test this`, `stress-test this`, `debate this`; strong triggers for real trade-offs (`should I X or Y`, `which option`, `I'm torn between`); never for simple yes/no or factual lookups (SKILL.md). *"The council shines under genuine uncertainty with high stakes. If the user already knows the answer and just wants validation, the council will likely tell them what they don't want to hear. That's the point."*

| Advisor | Lens |
|---|---|
| **The Contrarian** | *"hunts for what's wrong, missing, or will fail. Assumes a fatal flaw exists and tries to find it."* |
| **The First Principles Thinker** | *"ignores the surface question, asks 'what are we actually trying to solve?'"* |
| **The Expansionist** | *"looks for upside everyone else misses."* |
| **The Outsider** | *"zero context about the user, field, or history. Reacts purely to what's in front of them."* |
| **The Executor** | *"cares only whether it can actually be done and the fastest path … 'OK but what do you do Monday morning?'"* |

*"Why these five: three natural tensions — Contrarian vs Expansionist (downside vs upside), First Principles vs Executor (rethink vs just do it), with the Outsider in the middle keeping everyone honest."* The six steps: frame the question neutrally (read `CLAUDE.md`, `AGENTS.md`, memory, recent transcripts; one clarifying question at most); five independent 150–300-word responses; anonymized peer review labelled A–E in random order asking which is strongest, which has the biggest blind spot, and what all five missed; chairman synthesis that *"may disagree with the majority … No hedging, no 'it depends'"*; the verdict in chat under fixed headings — **Where the Council Agrees / Where the Council Clashes / Blind Spots the Council Caught / The Recommendation / The One Thing to Do First**; optional transcript `council-transcript-[timestamp].md` (SKILL.md). The council is baked into the spec: every v4.2 section ends with a COUNCIL EXPLANATION block, and the README roadmap records *"v4.2 executable spec (corrected math, per-section council review)"*. *"Rule Zero. The council follows it"* (COUNCIL-AND-ZERO-EXPLAINED.md). Because "The One Thing to Do First" is mandatory, every documented council outcome collapses to the same next step: the Stage 0 scoreboard.

**Council verdicts on disk versus in working sessions.** Documented in files: *no fork — Open WebUI Filter plugin* (ZERO.md §5; ISSUES.md #5); *velocity trigger over covariance memory* and *EigenTrack as a contender* from the *"Nov 2026 council review of the field"* (HANDOFF-NOV2026.md, §3.4 above); the GitHub profile rule *"Don't fork big repos into your profile just to look busy"* (GITHUB-SETUP-GUIDE.md). **Recorded in working sessions, not yet in the repo:** the "Windows 11 over Windows Server" verdict (only the Windows 11 + WSL2 target and *"ROG-QU 'Quantum' (Windows 11…)"* are on disk — AGENTS.md; WSL-HANDOFF.md), the "don't buy more tools before a scoreboard" verdict (closest on disk: EXEC-001's scope freeze and TAKEOFF's steer-back order), and the choice of Open WebUI over a from-scratch app *as a verdict* (ZERO.md records only the outcome). No `council-transcript-*.md` file exists anywhere.

### 8.3 Working rules with the owner

Four rules recur verbatim across WORKING-RULES.md, HANDOFF-NOV2026.md and WSL-HANDOFF.md: **one step at a time** (*"Give one instruction, then stop and wait. Never dump several steps at once"*); **stupidly simple** (*"Short, scannable … No walls of text"*; TAKEOFF.md adds *"numbered 1-2-3, bold keywords"*); **no rushing** (*"There is no clock … If it takes three days, it takes three days"*); **never assume a step worked** (*"Ask him to paste what the screen says before moving on"*). A fifth: **WSL is ChatGPT's lane** — *"The WSL setup goes slowly with ChatGPT because it's familiar. Claude does not push WSL steps"* (WORKING-RULES.md). The rules are enforced structurally: Job 0 in the November handoff is written one command per message with an explicit "ask him to paste it" after each. The "drip, don't bombard" phrase from the working brief is not in any file; its substance is rule 1 applied to documents — hand a fresh assistant one file per message.

### 8.4 AGENTS.md — what every agent may and may not do

AGENTS.md (identical at the repo root and in `docs/`) opens with Rule Zero and the DO/DON'T lists (§1.1), then five ground rules: *"1. **Environment fixes: free.** Edits to `stage0_trust.py` logic: **ask the human first** … 2. **Honesty over polish.** … 3. **No 'quantum' inside equations or code.** … 4. **Baselines before contenders.** … 5. Target environment: Windows + WSL2 (Ubuntu), consumer NVIDIA GPUs, float64 for covariance math. Keep everything runnable on a single laptop."* Its mission line: *"Get Stage 0 running end-to-end and produce the AUROC scoreboard. That's it. Everything else waits for the numbers."* The same gate is restated in the spec (*"Beat the baseline or keep it labeled THEORY"*) and printed by the harness itself, which refuses to print an undefined AUROC (*"[fatal] all answers are one class"*). **`CLAUDE.md` is named in FLEET.md's Law 3 and in the Claude Code lane as a briefing file, but no `CLAUDE.md` exists in the repo or the backup zip** — only `AGENTS.md` does.

### 8.5 The issues workflow and the local stand-in

**ISSUES.md process.** *"1. One issue = one small job. Evening-sized. If it needs a weekend, split it. 2. Who opens: Alexander (or Claude drafts → Alexander pastes → or Codex creates on command). 3. Who executes: Codex — `Execute issue #N. Follow AGENTS.md. Open a PR, don't push to main.` 4. Who closes: GitHub, automatically — the PR description says `closes #N`. 5. Who merges: Alexander only, after Claude's audit."* Four labels only: `stage0` (Codex *"✅ run only — never edit benchmark logic"*), `build`, `docs`, `bug`. Board rules: blocked issues say so in the title; *"Every real problem becomes an issue — even solved ones … A living repo has closed issues"*; no feature issue may display a confidence score until a `stage0` issue has a passing scoreboard.

| # | Issue | Done when |
|---|---|---|
| 1 | Stage 0: mini-run on Quantum (100 Q) | *"scoreboard comment exists and Claude has audited it"* — **"#1 is the whole game"** |
| 2 | Stage 0: full run (500 Q, LLM-judge labels) | *"RESULTS.md has the table, wins and losses included"* |
| 3 | Clone the WSL environment to Singularity + Paradox | *"both machines run `stage0_trust.py --n 5` successfully"* (can run in parallel with #1) |
| 4 | Commit design docs to `docs/` | *"all files are in `docs/` and README links resolve"* (parallel with #1) |
| 5 | Trust filter for Open WebUI (blocked until #1 passes) | *"a real chat shows the badge from a measured score — Claude audit required before merge"* |
| 6 | RESULTS.md: publish scoreboard + honest notes | *"a stranger can read RESULTS.md and know exactly what was measured"* |

**EXEC-001-stage0.md** is the professional execution plan: objective *"Produce the Stage 0 AUROC scoreboard on ROG-QU ('Quantum')"*; six steps (owner installs WSL → owner installs Codex → owner pastes TAKEOFF.md and says "Execute the mission" → Codex sets up and runs → owner screenshots the scoreboard → Claude audits); escalation: environment error → Codex resolves; unresolvable → screenshot to the Architect; *"Codex proposes changing `stage0_trust.py` logic → **Halt** → Owner approval required"*; *"Next status update expected: scoreboard screenshot or escalated error."*

**ISSUES-LOG.md — the stand-in while GitHub is down.** *"Every real problem you hit becomes one line … `- [date] PROBLEM: <what broke> → FIX: <what solved it> → STATUS: closed` … When GitHub is rebuilt, these lines become real GitHub issues (opened and closed). Nothing is lost"* (WSL-HANDOFF.md; HANDOFF-NOV2026.md). No `ISSUES-LOG.md` and no `stage0_results/` directory exist on disk — consistent with zero runs.

"Done" is therefore defined at five nested, measurable levels: CUDA `True` → a printed STAGE 0 SCOREBOARD → a Claude-audited scoreboard comment (#1) → a RESULTS.md table with losses (#2/#6) → a badge in a real chat from a measured score (#5 / Zero v0.1).

### 8.6 The handoff-document chain

| Order | Document | Role |
|---|---|---|
| 1 | **TAKEOFF.md** | *"Paste this at the start of any ChatGPT/Codex session"*; names AGENTS.md, FLEET.md, the spec, DAY1-RUNBOOK.md |
| 2 | **WORKING-RULES.md** | the interaction contract (§8.3), reproduced inside both later handoffs |
| 3 | **WSL-HANDOFF.md** (outputs, Nov 2026) | *"For ChatGPT … Your job: get WSL2 working and the Stage 0 script running. Nothing else."* *"Chain: ChatGPT does the work → Claude reviews the result."* |
| 4 | **HANDOFF-NOV2026.md** (outputs, modified 2026-11-07) | *"supersedes TAKEOFF.md where they differ"*; *"For: ChatGPT / Codex · From: Claude (architect)"*; adds Job 0, the field review, the storage and GitHub status |
| 5 | **ISSUES.md** | what counts as done |
| 6 | **ZERO.md / ZERO-IDENTITY.md / ZERO-FAMILY-WORKFLOWS.md** | what not to build yet; *"Where everything lives"* index |

Issue #4 lists the docs to commit to `docs/`: FLEET.md, ZERO.md, ZERO-FAMILY-WORKFLOWS.md, AI-TEAM-WORKFLOWS.md, EXEC-001-stage0.md, TAKEOFF.md, ISSUES.md. The two November handoffs are the most recent project documents but live only in `/mnt/user-data/outputs/`, not in the repo copy or the backup zip; the PROFILE-README.md ("Theory is guilty until benchmarked … Council-driven decisions … Docs as code") and the memory-import instruction template (every entry needs verbatim evidence and a date, unknown dates are written "unknown", unverifiable instructions get "(source unverified)") also sit only in outputs.

### 8.7 Repository status, the backup, and the rebuild

The repo PARADOXALI/PARADOXALI (Apache-2.0, Rule Zero badge, Mermaid diagram) was first published in September 2026 and lost when the GitHub account was accidentally deleted in mid-September 2026 (**memory**; the handoffs confirm *"GitHub: deleted; rebuild is Claude's job later. No `git clone` — the project comes from `PARADOXALI-BACKUP.zip`"* — HANDOFF-NOV2026.md; WSL-HANDOFF.md). GitHub's documentation: *"Once your personal account has been deleted, GitHub cannot restore your content"* and *"Your username will be available for anyone to use after 90 days"* ([GitHub Docs: Deleting your personal account](https://docs.github.com/en/articles/deleting-your-user-account); [Personal account reference](https://docs.github.com/en/account-and-profile/reference/personal-account-reference)) — so the rebuild is necessarily from zero, and the `PARADOXALI` username becomes claimable by anyone around **mid-December 2026** (arithmetic on the rule and the memory-stated month; the exact deletion date is unrecorded).

**The backup is complete and verified.** `PARADOXALI-BACKUP.zip` holds 22 entries (20 files plus two directory entries), 100,399 bytes, every entry stamped 2026-09-16 07:33: RESULTS.md, README.md, LICENSE, .gitignore, AGENTS.md, stage0_trust.py, and in `docs/`: EXEC-001-stage0.md, AI-TEAM-WORKFLOWS.md, ZERO-IDENTITY.md, FLEET.md, WORKING-RULES.md, ZERO-FAMILY-WORKFLOWS.md, TAKEOFF.md, QSLP-v4.2-spec.md, ZERO.md, GITHUB-SETUP-GUIDE.md, AGENTS.md, DAY1-RUNBOOK.md, COUNCIL-AND-ZERO-EXPLAINED.md, ISSUES.md. The unpacked copy is byte-identical except for one character of the README quickstart URL (`PARADOXALI/PARADOXALI.git` in the repo copy versus `PARADOXALI/paradoxali.git` in the outputs copy). `.gitignore` excludes `stage0_results/`, `*.npz`, `*.jsonl`, venvs, `models/`, `*.gguf`, `*.safetensors`.

**The rebuild kit (GITHUB-SETUP-GUIDE.md).** New repository named `paradoxali`, public, no auto-README, Apache-2.0; first commit *"TRUST AI: Stage 0 harness + v4.2 spec + honest README"*; topics `llm hallucination-detection interpretability trustworthy-ai local-llm open-webui pytorch`; an empty RESULTS.md; a profile repo from PROFILE-README.md; tag `v0.1-stage0` after the full run. What NOT to do: *"Don't upload the raw AI-chat transcripts or the flawed v4.0 doc"*; *"Don't claim SOTA, 'quantum', or 'AGI-adjacent' anywhere. Your differentiator IS the honesty"*; no `stage0_results/` dumps or venvs; no vanity forks. A naming inconsistency to settle at rebuild: the governance files cite `PARADOXALI/PARADOXALI`, the setup guide and outputs README use lowercase `paradoxali`.

---

## 9. Status as of 7 November 2026

**The honest status line.** *"Status: THEORY. Nothing validated yet. Zero runs completed"* (TAKEOFF.md). *"Status: THEORY — unvalidated until Stage 0 passes"* (QSLP-v4.2-spec.md). RESULTS.md in its entirety: *"Scoreboard lands here after the Stage 0 full run. Wins AND losses."* Zero: *"Fully designed · not yet built · gated on the Stage 0 scoreboard"* (ZERO-IDENTITY.md). No `ISSUES-LOG.md`, no `stage0_results/`, no council transcripts exist on disk. **Every AUROC number in this document belongs to other people's papers on other models.**

| Item | Exists? | Source |
|---|---|---|
| v4.2 executable spec with per-section council review | **Yes** | README.md roadmap ✓ |
| Stage 0 harness (`stage0_trust.py`) with three baselines + EigenScore | **Yes — runnable, never run** | README.md; TAKEOFF.md |
| QSLP v4.2 engine code (BW memory, Tyler, trigger, gate) | **No** — 📐 specified, THEORY | README.md |
| Measured results / scoreboard | **None** | RESULTS.md |
| 2.5GbE unmanaged switch, three GPU laptops cabled | **Yes** | HANDOFF-NOV2026.md |
| Switch verified (Job 0 ping test) | **Not yet** | HANDOFF-NOV2026.md |
| WSL2 on Quantum | **Not yet** | WSL-HANDOFF.md; memory |
| NUC 15 Plus | Owned, **not installed** | HANDOFF-NOV2026.md |
| DAS boxes (NVMe + HDD) | Owned, **not built** | HANDOFF-NOV2026.md; memory |
| Entropy | Owned, awaiting OS | FLEET.md |
| OneDrive vault `PARADOXALI-VAULT` | **Yes** | HANDOFF-NOV2026.md |
| Tailscale mesh | Planned | TAKEOFF.md |
| Corsair 9000D tower | Planned, April | FLEET.md |
| GitHub repo | **Deleted**; backup zip complete (22 entries, 2026-09-16) | HANDOFF-NOV2026.md; PARADOXALI-BACKUP.zip |
| Open WebUI trust filter | Blocked until #1 passes | ISSUES.md |
| Zero v0.1 | Designed, not built | ZERO-IDENTITY.md |
| One–Four | Names reserved, code: none | ZERO.md |

**The one unfinished item every verdict ends at:** **WSL on Quantum → `stage0_trust.py` → scoreboard.** *"ROG-QU ('Quantum') → WSL2 → `stage0_trust.py` → scoreboard → Architect's desk"* (FLEET.md); *"Job 0 (switch check) → WSL2 on Quantum → unzip the backup → run `stage0_trust.py --k-samples 5` → scoreboard on screen"* (HANDOFF-NOV2026.md); *"Her first measured number. Stage 0 → scoreboard → Zero"* (ZERO-IDENTITY.md).

**The roadmap behind it, strictly serial behind issue #1:** mini-run on Quantum (100 Q) → `wsl --export` and clone to Singularity and Paradox (#3, parallel) → full 500-question run fanned over Tailscale with the 7B judge on Singularity replacing alias matching (#2) → contenders against the probe, reordered in November to test the velocity trigger first and add EigenTrack beside EigenScore, testing the covariance memory *"once, cheaply; cut them if they lose"* (HANDOFF-NOV2026.md) → RESULTS.md with wins and losses (#6) → Open WebUI Filter badge (#5) → Zero v0.1 → One after 100 real messages → Two → Three → Four. Phase 2 shifts roles: *"Quantum serves model + QSLP engine · Paradox runs Open WebUI + Antigravity films · NUC hosts the always-on demo"* (FLEET.md). The README's further items — RAG mode, the multi-machine eval farm, `pip install trustai` — are unchecked. The "~6 months" to the full farm and the April tower are plans, not dated commitments; no file mentions a Phase 3 or a custom app.

---

## 10. Open design questions and errata

Every gap, contradiction and correction the notes uncovered, grouped by area, each phrased as an action. Items marked **[WS]** exist only in working sessions and need to be written into the repo.

### 10.1 Mathematics (QSLP-v4.2-spec.md)

| # | Erratum / question | Action |
|---|---|---|
| M1 | **§1 "M # S" label is wrong.** The α = ½ midpoint of the closed form is the Bures-Wasserstein mean M ◇ S = ¼(M + S + (MS)^{1/2} + (SM)^{1/2}) ([Bhatia–Jain–Lim eq. 48](https://arxiv.org/pdf/1712.01504)), not the affine-invariant geometric mean M # S (their eq. 8). The equations are right; the label re-introduces the v4.0 conflation v4.1 removed. | Replace "matrix geometric mean / … M # S" with "Wasserstein mean M ◇ S"; add one line stating the two means differ. |
| M2 | §1 uses roots of non-symmetric products (MS)^{1/2}, (SM)^{1/2}; the §8 iterations target symmetric SPD roots. | State that implementations use the T-form, or compute (MS)^{1/2} = M^{1/2}(M^{1/2}SM^{1/2})^{1/2}M^{−1/2}. |
| M3 | §1 gives no α, no batch size for S, and no definition of a "step" (per token or per generation); "κ ≳ 50" is a project constant. | Add a parameters block to §1 with defaults and a note that κ = 50 is a choice to be tuned. |
| M4 | §2 never says which quantity Tyler's shape matrix C (tr C = p) replaces — S in §1, or only M̂ — nor the n-vs-p regime (n questions versus d ≈ 1536–4096). | Add a scale-convention paragraph linking §1, §2 and §3 (trace-normalize everything, or state where C enters). |
| M5 | v4.2 changed Tyler's iteration from raw x_i to unit-normalized s_i (matching [Chen–Wiesel–Hero](https://arxiv.org/pdf/1009.5331)) but the §10 changelog does not list it. | Add the line to the changelog. |
| M6 | §3: Δt is undefined; W₂² and KL are O(d³) per check, which conflicts with §9's per-token rule unless evaluated at checkpoints or in the Oja subspace; no burn-in for the 50-step window; no mapping from a trigger "fire" to 🟢/🟡/🔴. | Define Δt = 1 token, specify the checkpoint schedule and the burn-in, and defer thresholds to measured score distributions. |
| M7 | §4 applies ITI only when the trigger fires; the paper's ITI is always-on, so the gated variant is PARADOXALI's untested modification; "1024 candidate heads" is arithmetic, not a quotation. | Label the gated variant as a hypothesis; cite the head count as 32 × 32. |
| M8 | §5 "blocks 13–18 of 32" is a Llama-class rule; 2026 papers place Qwen2.5's best layers at 19–25 of 28 ([Aiersilan](https://www.alphaxiv.org/abs/2606.02628.md); [Lee et al.](https://arxiv.org/pdf/2608.28930)). | Re-derive the layer band per model family from a layer sweep in the full run. |
| M9 | §6 drops v4.1's "by a clear margin" and specifies no margin, confidence interval, minimum N or seed count for "beats". | Define the win criterion before the full run (e.g., bootstrap CI on AUROC difference, ≥ 3 seeds); the audit gate owns this. |
| M10 | §8 gives iteration counts but no stopping tolerance for Newton-Schulz / Denman-Beavers; "Higham 2008" is the book, not fetched. | Add tolerances; cite [Higham 1986](https://eprints.maths.manchester.ac.uk/368/) / [1997](https://eprints.maths.manchester.ac.uk/367/) alongside. |
| M11 | §9 timings ("seconds on CPU, sub-second on GPU") are expectations; no measurement exists. | Mark as expected; log real timings on the first run. |
| M12 | The spec's citation "EMNLP 2025 Findings audit ('Representation-based Broad Hallucination Detectors Fail…')" conflates two papers: Janiak et al., "The Illusion of Progress" (EMNLP 2025 **main**, [ACL Anthology](https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-main.1761.pdf)) and Dubanowska et al., "Representation-based Broad Hallucination Detectors Fail to Generalize OOD" (arXiv Sept 2025, [arXiv 2509.19372](https://arxiv.org/pdf/2509.19372)). | Fix the citation in Caveat 2 and §6/§7.7. |
| M13 | The v4.0 document is not on disk; the "flawed v4.0 doc" is known only through v4.1's changelog. | Keep it out of the repo (per GITHUB-SETUP-GUIDE.md) but archive it privately so the changelog remains auditable. |
| M14 | **The "QSLP Law"** one-liner (*"A model's internal geometry shifts before its words go wrong — and only a measurement can prove it"*) appears in no file. **[WS]** | Decide whether it is canonical; if so, write it into the spec header as hypothesis-plus-gate. |

### 10.2 Harness and Stage 0 protocol (stage0_trust.py, DAY1-RUNBOOK.md)

| # | Erratum / question | Action |
|---|---|---|
| H1 | **Layer-index convention differs from the spec.** `len(hidden_states)//2` on the L+1-entry tuple selects index 16 for a 32-layer model; the spec and INSIDE say layer 17 = int(L/2). | Pick one convention, document it in the spec and the docstring, and keep saving `layer` in `hidden_states.npz`. |
| H2 | Day-1 shortcuts versus spec §6: Qwen2.5-1.5B-Instruct (not GPT-2/Llama-3.2-1B/Phi-2); N = 100 (not ~500); alias matching (not an LLM judge); fixed C = 1.0 (not cross-validated); 5-fold (not 2-fold/80-20). All documented, none silent. | Keep as the mini-run protocol; the full-run issue (#2) must restore the §6 recipe. |
| H3 | `n_splits = min(5, n_wrong, n_right)` becomes 1 when a class has one member, and `StratifiedKFold` requires ≥ 2 → crash after generation. | Guard with the runbook's "raise `--n`" or a minimum-class check before generation. |
| H4 | Feature/label mismatch: the hidden state is taken at the last token of the whole generation (≤ 32 tokens), the label from the first line of decoded text. | Document it; consider extracting the state at the end of the first line. |
| H5 | No published probe reference point exists for Qwen2.5-1.5B, Llama-3.2-1B or Phi-2; Qwen2.5-1.5B's layer count (28, per the [model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)) and hidden size were not cross-checked in the harness. | Expect no literature comparison for the mini-run; add a 7B-class model (Qwen2.5-7B-Instruct, NF4) to the full run for comparability. |
| H6 | The harness lacks the controls 2025–2026 reviewers require: text-only TF-IDF control, Len/Mean-Len/Std-Len baselines, PR-AUC, bootstrap CIs, a cross-dataset transfer number, a live-generation corpus beside TriviaQA. | Add them to issue #2's definition of done (environment/tooling additions are "free"; benchmark-logic changes need owner approval). |
| H7 | The runbook's `/mnt/c/trustai` example is WSL 2's slow cross-OS path; WSL-HANDOFF unzips inside WSL. | Update DAY1-RUNBOOK.md to the in-WSL path. |
| H8 | Whether `pip install torch` on Linux selects a CUDA wheel by default was not verified. | Keep the CUDA-index reinstall as the documented fallback. |

### 10.3 Implications from the published field

| # | Finding | Action |
|---|---|---|
| F1 | **Trajectory velocity carried no class signal while direction did** (Mir 2025, p > 0.3, [arXiv 2510.04933](https://arxiv.org/abs/2510.04933)); EigenTrack's gain comes from spectral *level* features through a GRU, and no paper isolates a covariance-spectrum velocity AUROC. | Treat spec §3 as the central hypothesis to falsify; log W₂² per token on real generations before trusting any threshold (the Executor's own step). |
| F2 | On paired data the signal is one mean-shift direction; covariance probes (0.834, 0.773) lose to L2-LR (0.952) and whitening hurts (0.790) ([Lee et al.](https://arxiv.org/pdf/2608.28930)). | Expect §§1–2 to lose; the November reordering ("test once, cheaply; cut if they lose") is the right plan. |
| F3 | EigenScore scores 0.43–0.53 on paired data and 0.656 under an LLM judge — below a length heuristic. | The DAY1-RUNBOOK expectation "Below = expected" stands. |
| F4 | Honest badge wording: "likely" with stated coverage, scoped to confabulation/unfaithfulness, with a disclosed Type III blind spot ([Marín 2026](https://arxiv.org/html/2602.13224v2)). | Write the badge wording into ZERO.md's honesty contract and the Filter README. |
| F5 | The "0.77–0.86 OOD drop" figure in the brief is consistent with DRIFT and HaluBench bands but is not a quoted statistic. **[WS]** | Do not cite it as a number. |
| F6 | TruthX, NL-ITI, AURORA figures and HARP's layer choice are abstract-level only. | Treat as unverified until the full papers are read (a Gemini "Librarian" memo task). |

### 10.4 Zero and the platform

| # | Erratum / question | Action |
|---|---|---|
| Z1 | **Ollama's API does not expose hidden states** ([docs/api.md](https://fossies.org/linux/ollama/docs/api.md)); README and ZERO.md both draw "via Ollama → hidden states". | Choose among the three designs in §6.3 (transformers service via a Pipe preserves "same forward pass"); correct both diagrams. |
| Z2 | **A Filter outlet can label a finished answer but cannot make the same answer hedge**, yet honesty-contract rule 2 requires behavior change. | Decide between a two-step (score → behavior hint → regenerate) Filter flow and a Pipe that orchestrates generate → score → decide → stream. |
| Z3 | Open WebUI Functions cannot install packages ([Pipelines FAQ](https://docs.openwebui.com/pipelines/faq)); the detector must run as a separate service. | Specify the scoring service and its HTTP contract in issue #5. |
| Z4 | Whether an `outlet`-time `status` event attaches to the just-finished message is unconfirmed (`__message_id__` is not passed to `outlet()`). | Prototype before committing to the badge mechanism. |
| Z5 | 🟢/🟡/🔴 thresholds are undefined and cannot exist before a score distribution is measured; no acceptance test, prompt set or rubric exists for "changes her behavior on 🟡/🔴". | Write the acceptance test now (docs are allowed pre-scoreboard); set thresholds from the full-run distribution. |
| Z6 | How `zero_memory/` markdown facts enter context (inlet system message versus Open WebUI's own memory/RAG) is unspecified; the targeted Open WebUI version is unrecorded. | Add both to ZERO.md §5. |
| Z7 | GGUF-quantized hidden states (Ollama/llama.cpp) versus float transformers states are not known to be comparable. | A Rule Zero question for the full run if option 2 in §6.3 is chosen. |
| Z8 | "100 real messages" (the family gate) is undefined and nobody counts before Two exists; One's 10% spot-check and Two's 🟢-and-wrong scoreboard are both gated behind it. | Define "real message" and a manual tally; accept that interim calibration is human-judged. |
| Z9 | The platform comparison (LibreChat fallback, SillyTavern reference, GPT4All/LM Studio/Jan rejected, custom app later) is in no file. **[WS]** LM Studio does have per-message *input* hooks ([LM Studio plugins](https://lmstudio.ai/docs/typescript/plugins)); Jan's extension docs could not be located. | Commit a decision record to `docs/`; reword the LM Studio rejection to "no response-side hook; proprietary terms". |
| Z10 | Brand assets — the Zero Wave mark, hex badge colors, round/squircle/hexagon/octagon studies — are in no repo file. **[WS]** A "PARADOXALI Logo" design canvas (`canvas.json`, 2026-09-18, six boards including "Zero badge states") exists under `/mnt/user-data/outputs/artifacts/`, not in the repo. | Export the canvas to SVG/PNG plus a color-token file and commit under `docs/brand/`. |
| Z11 | `zero/persona.md`, `zero/trust_filter.py`, `zero_memory/` do not exist. | Expected (not built); the persona and memory README may be written now per the build gate. |

### 10.5 Infrastructure

| # | Erratum / question | Action |
|---|---|---|
| I1 | **Tower runbook assumptions conflict with the fleet standard.** Runbook2026 assumes Docker, Ray, MinIO, Prometheus, a VLAN-capable managed switch ("VLAN 30"), native Linux, and the NUC as a Ray *worker*; the fleet standard is Windows 11 + WSL2, Docker benched, an unmanaged switch, and the NUC as *manager*. The runbook references a wiring diagram that is not among the files and carries no parts list. | Reconcile before April: decide the tower's OS, whether VLANs (and a managed switch) are wanted, and the NUC's role per phase; attach the wiring diagram and the Clover2026 parts list. |
| I2 | **"10Gbps USB4" is internally ambiguous** — USB4 runs at 20/40 Gbps; 10 Gbps is USB 3.2 Gen 2. Enclosure makes, models and controller chips are unrecorded. | Record the enclosures' exact interface and controller when built; the Hailo-8 note shows why (PCIe pass-through only on ASM2464-class USB4). |
| I3 | Two of the three storage rules ("untrusted box holds only what you'd shrug at losing"; "a drive you'll unplug someday never holds the only copy") are in no file. **[WS]** | Add all three to FLEET.md or a `docs/STORAGE.md`. |
| I4 | Switch make/model, port count and LED convention are unrecorded; laptop NIC speeds (1 GbE implied by amber lights) are inferred. | Log the switch model in ISSUES-LOG.md at Job 0. |
| I5 | Tailscale: no ACL/tag plan; the Personal plan is non-commercial; it must run on the Windows host, not in WSL; WSL NAT needs `netsh` forwarding or mirrored mode for LAN reachability. | Write the farm networking note before issue #2. |
| I6 | The RTX 5080 OC + 5060 Ti pairing for the tower is in no file (FLEET.md: "PCIe GPU(s)"; the runbook names only a spare 5060 Ti). **[WS]** | Record the GPU plan in FLEET.md. |
| I7 | Laptop models, CPUs, VRAM sizes and Windows editions are unrecorded; Entra join needs a non-Home edition. | Add a hardware inventory table to FLEET.md. |
| I8 | The BarraCuda SKU is unrecorded (CMR status verified only for ST16000DM001); the Samsung 990 Pro "Magician green" result is the owner's report. **[WS]** | Record SKUs and the Magician report in the inventory. |
| I9 | "Hyper-V / Sandbox / Containers off" is project simplification, not a Microsoft instruction. | Label it as project guidance in the runbook. |
| I10 | Which Hailo-8 key the owner has and whether it is installed is unrecorded; enclosure support is community-reported only. | Keep as an optional experiment; record the module key. |
| I11 | The security laptop (Kali VM + Tails USB), the cheap-purchase list and the "never buy storage/PSU/RAM on marketplaces" rule are in no file; the PSU/RAM half of the rule is unsourced. **[WS]** | Add to FLEET.md if they are decisions. |
| I12 | Whether Business Premium OneDrive can be raised beyond 1 TB is unverified (the 5 TB note is on E3/E5 rows only). | Check tenant limits before the vault grows. |

### 10.6 Governance, documentation and repository

| # | Erratum / question | Action |
|---|---|---|
| G1 | **`CLAUDE.md` is referenced but missing.** FLEET.md's Law 3 and the Claude Code lane cite `AGENTS.md` / `CLAUDE.md`; only `AGENTS.md` exists in the repo and the backup. | Create `CLAUDE.md` (a pointer to AGENTS.md is enough) or drop the reference. |
| G2 | HANDOFF-NOV2026.md, WSL-HANDOFF.md, PROFILE-README.md, GITHUB-SETUP-GUIDE.md (outputs copy) and the memory-import template live only in `/mnt/user-data/outputs/`, not in the repo or the backup zip; HANDOFF supersedes TAKEOFF (unzip versus `git clone`). | Fold the November handoffs into `docs/` at rebuild and update TAKEOFF.md's quickstart. |
| G3 | README and the governance files link to `github.com/PARADOXALI/PARADOXALI`, which no longer exists; GITHUB-SETUP-GUIDE.md and the outputs README use lowercase `paradoxali`; the backup and repo copies differ by one character in the clone URL. | Settle the casing at rebuild and update every link. |
| G4 | GitHub cannot restore deleted content ([GitHub Docs](https://docs.github.com/en/articles/deleting-your-user-account)); the username becomes claimable after 90 days — around mid-December 2026 on the memory-stated deletion month. The exact deletion date and any support correspondence are unrecorded. | Rebuild from the zip; decide on the username before the hold expires. |
| G5 | Three council verdicts named in working sessions have no transcript on disk: "Windows 11 over Windows Server", "don't buy more tools before a scoreboard", and "Open WebUI over a from-scratch app" *as a verdict* (only the outcome is recorded). **[WS]** No `council-transcript-*.md` exists. | Save transcripts for significant verdicts (SKILL.md step 6) and commit them. |
| G6 | "Drip, don't bombard" is not in any file; its substance is WORKING-RULES rule 1. **[WS]** | Add one line to WORKING-RULES.md if wanted. |
| G7 | The Claude Code seat is in FLEET.md but absent from the November one-liner; Copilot for Windows has no lane. | Reconcile the roster in one place. |
| G8 | No file mentions a Phase 3 or a custom app after Open WebUI. **[WS]** | Record it in the roadmap only if it is a decision. |
| G9 | The memory-import template has never produced a completed output on disk. | Not urgent; note for the next cross-assistant handoff. |

### 10.7 Lineage and naming

| # | Gap | Action |
|---|---|---|
| L1 | No founding date for PARADOXALI, no record of who coined "Rule Zero" or when, no record of what triggered the "quantum" rule. | Add a short `docs/HISTORY.md` with dates (repo first published Sept 2026 per memory). |
| L2 | Clover is dated "2024" in the repo; the working brief places FRIDAY (Clover's predecessor) in 2025. Upload file metadata is a placeholder (2013-12-23). **[WS]** | Resolve the dates in HISTORY.md. |
| L3 | The Fusion AI architecture diagram is not in the uploads; the two Fusion AI .docx files contain only outline headings, so the "Guilt Engine → trust layer" ancestry cannot be quoted. **[WS]** | Locate the diagram and the full log, or drop the claim. |
| L4 | The classification of lineage artifacts as "foundations" versus "retired persona layer" comes from the working brief; the repo names only Clover. **[WS]** | State it in HISTORY.md if it is the owner's view. |
| L5 | ZERO.md's table says memory "stored in trust"; Clover's actual phrase is "preserved in belief" (ZERO-IDENTITY.md has it right). | Fix the ZERO.md cell. |
| L6 | "-ALI" in PARADOXALI is explained nowhere; no machine is named "Logic"; Nexus and Entropy are given roles but not meanings. | Optional one-liners in HISTORY.md. |
| L7 | The Eighteen Emotions file and the Paradox Compendium are not referenced by any repo document; the TRUST AI framing decision, the tagline lock, owned domains and the quiet-launch stance are memory-only. **[WS]** | Decide which belong in the repo. |

---

## Conclusion

The documents describe a project whose real asset is not the mathematics but the discipline around it. Every file — README, spec, agent brief, issue board, companion blueprint, fleet chart, handoff — converges on the same single gate, and the gate is written so that the AIs enforce it against the human's own enthusiasm. That is unusual and it is the reason the November 2026 field review could reorder the engine's priorities without any loss of face: Sections 1–2 were never promised, so demoting them costs nothing. The 2026 literature makes the discipline look prescient rather than cautious. A regularized linear probe on one mid layer is now the strongest known single detector on paired data, covariance-based alternatives lose to it, the only paper that measured trajectory velocity found no class signal, and three independent audits show that most reported gains came from label and benchmark artifacts. The probe is not merely "the bar"; on the current evidence it is the likely winner, and ZERO.md already plans for that outcome by shipping Zero on the probe with its AUROC printed in the README.

What the notes change, going forward, is where the risk sits. The mathematical errata are small and fixable (one mislabelled mean, one off-by-one layer index, missing constants). The structural questions are larger: the hidden states Zero needs cannot come from the Ollama API the diagrams draw, a Filter cannot make an answer hedge after the fact, and the harness lacks the controls that would make a win believable to a 2026 reviewer. None of these can be resolved by writing more documents, and the owner's own rules say so. The whole project is one `wsl --install` and one script run away from its first real number, and until that number exists the most valuable thing the team can do is exactly what the repo already says: nothing else.

---

## Sources

### Project files (repo copy at `/home/claude/project/PARADOXALI/`, identical to `PARADOXALI-BACKUP.zip`, 2026-09-16)
- README.md · RESULTS.md · AGENTS.md (root and docs/) · LICENSE · .gitignore · stage0_trust.py
- docs/QSLP-v4.2-spec.md · docs/TAKEOFF.md · docs/FLEET.md · docs/AI-TEAM-WORKFLOWS.md · docs/WORKING-RULES.md · docs/ISSUES.md · docs/EXEC-001-stage0.md · docs/DAY1-RUNBOOK.md · docs/GITHUB-SETUP-GUIDE.md · docs/ZERO.md · docs/ZERO-IDENTITY.md · docs/ZERO-FAMILY-WORKFLOWS.md · docs/COUNCIL-AND-ZERO-EXPLAINED.md
- `/home/claude/project/llm-council/SKILL.md` and README.md

### Project files in `/mnt/user-data/outputs/` (not in the repo)
- HANDOFF-NOV2026.md · WSL-HANDOFF.md · PROFILE-README.md · memory-import-instruction.md · QSLP-v4.1-corrected-spec.md · QSLP-v4.2-spec.pdf/.odt · PARADOXALI-BACKUP.zip · llm-council-skill.zip · artifacts/…/canvas.json

### Uploaded lineage files (`/mnt/user-data/uploads/`)
- OMNELINK_QSLP_MASTER_LAW.md · CLOVER_Memory_Core.md · Clover_Memory_Logic_Data.md · CORELEX_Genesis_Protocol-2.md · cloverone_thought_task_logend.txt · FRIDAY_Master_System_Prompt.docx · FRIDAY_Project_2_DATABASE_Prompt.docx · FRIDAY_Project_3_MARK_Prompt.docx · Fusion_AI_Chat_Log.docx · Fusion_AI_Complete_Log_English.docx · Clover2026.docx · Runbook2026_md.txt · Paradox_Compendium.md · __The_Eighteen_Human_Emotions_and_Constructs.txt · Feelings.txt · Negative_theology_md.txt · Full_theology_md.txt · _C___CODE.txt · All_Paradox_Simulations.csv

### Memory (user's memory store, labelled "memory" in the text)
- /areas/paradoxali.md; the preferences block

### Published mathematics
- Bhatia, Jain, Lim, *On the Bures–Wasserstein distance between positive definite matrices* — https://arxiv.org/abs/1712.01504v1 · https://arxiv.org/pdf/1712.01504
- Chen, Wiesel, Hero, *Robust shrinkage estimation of high-dimensional covariance matrices* — https://www.arxiv.org/abs/1009.5331 · https://arxiv.org/pdf/1009.5331
- Ledoit & Wolf 2004, *J. Multivariate Analysis* 88(2) — https://econpapers.repec.org/RePEc:eee:jmvana:v:88:y:2004:i:2:p:365-411
- Higham 1986, *Newton's method for the matrix square root* — https://eprints.maths.manchester.ac.uk/368/
- Higham 1997, *Stable iterations for the matrix square root* — https://eprints.maths.manchester.ac.uk/367/
- Manchester eprint 318 (matrix square-root iterations) — https://eprints.maths.manchester.ac.uk/318/01/36401.pdf
- Ye et al., *Network Deconvolution* — https://arxiv.org/pdf/1905.11926
- Peyré & Cuturi, *Computational Optimal Transport* — https://arxiv.org/pdf/1803.00567
- Petz & Ghinea, *Introduction to quantum Fisher information* — https://arxiv.org/pdf/1008.2417
- qig docs, Fisher information — https://qig.readthedocs.io/en/latest/_sources/theory/fisher_information.rst.txt

### Hallucination-detection literature (year in text)
- Li et al., ITI — https://arxiv.org/abs/2306.03341 · https://arxiv.org/html/2306.03341v6 · https://arxiv.org/pdf/2306.03341v6
- Chen et al., INSIDE/EigenScore — https://arxiv.org/abs/2402.03744 · https://arxiv.org/pdf/2402.03744
- Azaria & Mitchell, SAPLMA — https://arxiv.org/html/2304.13734v2
- Marks & Tegmark, *The Geometry of Truth* — https://arxiv.org/html/2310.06824v3
- Du et al., HaloScope — https://arxiv.org/html/2409.17504v1
- Kossen et al., SEPs — https://arxiv.org/html/2406.15927v1
- Farquhar et al., Nature 2024 — https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf · https://oatml.cs.ox.ac.uk/publications/202406_FarquharKossenKuhn_HallucinatingLLMs.html · https://oatml.cs.ox.ac.uk/blog/2024/06/19/detecting_hallucinations_2024.html
- Kuhn et al., ICLR 2023 — https://arxiv.org/pdf/2302.09664v2
- SelfCheckGPT — https://ar5iv.labs.arxiv.org/html/2303.08896
- Snyder et al., KDD '24 — https://arxiv.org/pdf/2312.14183
- Su et al., MIND — https://arxiv.org/html/2403.06448v2
- Panickssery et al., CAA — https://arxiv.org/html/2312.06681v4
- TruthX — https://arxiv.org/abs/2402.17811 · https://aclanthology.org/2024.acl-long.483 · https://huggingface.co/ICTNLP/TruthX
- NL-ITI — https://arxiv.org/abs/2403.18680v1
- Dasgupta et al., HalluShift — https://arxiv.org/html/2504.09482v1
- Zhang et al., ICR Probe — https://arxiv.org/pdf/2507.16488
- EigenTrack — https://arxiv.org/html/2509.15735v4
- Hu et al., HARP — https://arxiv.org/html/2509.11536v2 · https://iclr.cc/virtual/2026/poster/10009389
- Dubanowska et al., *Representation-based Broad Hallucination Detectors Fail to Generalize OOD* — https://arxiv.org/pdf/2509.19372
- Mir, *Layer-wise Semantic Dynamics* — https://arxiv.org/abs/2510.04933
- Janiak et al., *The Illusion of Progress*, EMNLP 2025 — https://aclanthology.org/anthology-files/pdf/emnlp/2025.emnlp-main.1761.pdf · https://aclanthology.org/2025.emnlp-main.1761/
- Bhatnagar et al., DRIFT — https://arxiv.org/abs/2601.14210
- Zeng et al., HalluGuard — https://arxiv.org/html/2601.18753v1
- Marín, *A Geometric Taxonomy of Hallucinations* — https://arxiv.org/html/2602.13224v2
- Phillips et al., *Entropy Alone is Insufficient* — https://arxiv.org/pdf/2603.21172 · https://arxiv.org/html/2603.21172v1
- Hussain & Kantarcioglu, PARALLAX — https://arxiv.org/html/2605.17028v1
- Aiersilan 2026 — https://www.alphaxiv.org/abs/2606.02628.md
- AURORA — https://www.emergentmind.com/papers/2606.29545 · https://arxiv.org/abs/2606.29545
- Mrykhin & Malykh, PEP — https://www.alphaxiv.org/abs/2608.08024
- Lee, Seo, Lim, *The Hallucination Signal Is a Mean Shift* — https://arxiv.org/pdf/2608.28930 · https://aiunderstanding.org/news/study-finds-a-single-mean-shift-dominates-llm-hallucination-detection
- TriviaQA dataset card — https://huggingface.co/datasets/mandarjoshi/trivia_qa/raw/fbee173b03cd6ab6ff763fd6c6456ad37b5d21d3/README.md
- Qwen2.5-1.5B-Instruct model card — https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Semantic-uncertainty reference code — https://www.sourcepulse.org/projects/1830397 · https://github.com/lorenzkuhn/semantic_uncertainty/blob/main/README.md

### Platform documentation
- Open WebUI: Functions — https://docs.openwebui.com/features/extensibility/plugin/functions.md · Filter — https://docs.openwebui.com/features/extensibility/plugin/functions/filter.md · Pipe — https://docs.openwebui.com/features/extensibility/plugin/functions/pipe.md · Events — https://docs.openwebui.com/features/extensibility/plugin/development/events.md · Plugin overview — https://docs.openwebui.com/features/extensibility/plugin.md · Pipelines FAQ — https://docs.openwebui.com/pipelines/faq · License — https://docs.openwebui.com/license/
- Ollama docs/api.md (mirror) — https://fossies.org/linux/ollama/docs/api.md
- Hugging Face Transformers, model outputs — https://huggingface.co/docs/transformers/main/main_classes/output
- vLLM, extract hidden states — https://docs.vllm.ai/en/latest/features/speculative_decoding/extract_hidden_states/
- LibreChat — https://librechat.ai/about · https://awesome.ecosyste.ms/projects/github.com%2Fdanny-avila%2Flibrechat
- SillyTavern — https://docs.sillytavern.app/for-contributors/writing-extensions · https://docs.sillytavern.app/extensions/ · https://awesome.ecosyste.ms/projects/github.com%2FSillyTavern%2FSillyTavern
- GPT4All Python SDK — https://docs.gpt4all.io/gpt4all_python/ref.html
- LM Studio plugins — https://lmstudio.ai/docs/typescript/plugins · https://lmstudio.ai/docs/typescript/plugins/prompt-preprocessor · https://lmstudio.ai/terms
- Jan — https://docs.jan.ai/

### Infrastructure documentation
- Microsoft Learn: Install WSL — https://learn.microsoft.com/en-us/windows/wsl/install · Manual install — https://learn.microsoft.com/en-us/windows/wsl/install-manual · WSL FAQ — https://learn.microsoft.com/pl-pl/windows/wsl/faq · Comparing WSL 1 and 2 — https://learn.microsoft.com/windows/wsl/compare-versions · Basic commands — https://learn.microsoft.com/en-us/windows/wsl/basic-commands · Import a distro — https://learn.microsoft.com/windows/wsl/use-custom-distro · WSL networking — https://learn.microsoft.com/en-us/windows/wsl/networking · GPU compute — https://learn.microsoft.com/ar-sa/windows/wsl/tutorials/gpu-compute
- Microsoft DevBlogs, DirectX ❤ Linux — https://devblogs.microsoft.com/directx/directx-heart-linux/
- NVIDIA CUDA on WSL User Guide — https://docs.nvidia.com/cuda/wsl-user-guide
- PyTorch, get started — https://pytorch.org/get-started/locally/
- Microsoft Entra joined devices — https://learn.microsoft.com/sr-cyrl-rs/entra/identity/devices/concept-directory-join · Intune supported OS — https://learn.microsoft.com/ar-sa/intune/supported-devices-browsers · Windows Server and Intune — https://techcommunity.microsoft.com/t5/intune-customer-success/support-tip-windows-servers-will-be-recognized-as-new-os/ba-p/3767773 · WSL2 on Windows Server 2022 — https://techcommunity.microsoft.com/blog/itopstalkblog/wsl2-now-available-on-windows-server-2022/3447570
- Tailscale: how it works — https://tailscale.com/blog/how-tailscale-works · pricing — https://tailscale.com/pricing/ · pricing FAQ — https://tailscale.com/kb/1251/pricing-faq · Windows install — https://tailscale.com/kb/1022/install-windows · WSL 2 — https://tailscale.com/docs/install/windows/wsl2.md
- Hitron APEX2008 LED convention — https://ussupport.hitrontech.com/portal/en/kb/articles/apex2008-front-panel-22-1-2026 · 2.5GBASE-T — https://en.wikipedia.org/wiki/2.5GBASE-T_and_5GBASE-T · Thunderbolt 4 — https://www.tomshardware.com/reference/thundebolt-4-explained
- OneDrive: service description — https://learn.microsoft.com/en-us/office365/servicedescriptions/onedrive-for-business-service-description · version limits — https://learn.microsoft.com/sharepoint/set-default-org-version-limits · https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits · restore — https://support.microsoft.com/en-us/onedrive/restore-your-onedrive · https://support.microsoft.com/en-us/onedrive/restore-your-onedrive-files · restrictions — https://support.microsoft.com/en-US/onedrive/restrictions-and-limitations-in-onedrive-and-sharepoint
- TrueNAS SCALE hardware guide — https://www.truenas.com/docs/scale/26/gettingstarted/tnhardwareguide/ · TrueNAS forum on USB drives — https://forums.truenas.com/t/why-you-should-avoid-usb-attached-drives-for-data-pool-disks/1499 · TerraMaster CMR vs SMR — https://www.terra-master.com/blogs/page/cmr-vs-smr-hard-drive-guide-for-your-nas-das
- Seagate BarraCuda datasheet — https://www.seagate.com/content/dam/seagate/en/content-fragments/products/datasheets/barracuda-3-5-hdd/barracuda-3-5-hdd-DS17-2-2603US-en_US.pdf · IronWolf datasheet — https://www.seagate.com/content/dam/seagate/migrated-assets/www-content/datasheets/pdfs/ironwolf-18tb-DS1904-21-2207GB-en_SG.pdf · Samsung 990 PRO 4TB — https://www.samsung.com/ca/memory-storage/nvme-ssd/990-pro-4tb-nvme-pcie-gen-4-mz-v9p4t0b-am
- TechRadar, fake SSDs — https://www.techradar.com/news/buyers-beware-fake-64tb-128tb-ssds-flooding-online-marketplaces · SlashGear, HDMI dummy plug — https://www.slashgear.com/2039953/hdmi-dummy-plug-purpose-uses-explained
- Corsair 9000D review — https://techpowerup.com/review/corsair-9000d-rgb-airflow · RTX 5080 — https://marketplace.nvidia.com/en-gb/consumer/graphics-cards/nvidia-geforce-rtx-5080 · https://techpowerup.com/gpu-specs/geforce-rtx-5080.c4217 · Kali virtualization — https://www.kali.org/docs/virtualization/ · Tails — https://tails.net/about
- Hailo-8 module — https://hailo.ai/products/hailo-8-m2-module · CNX Software — https://www.cnx-software.com/2020/10/07/learn-more-about-hailo-8-ai-accelerator-and-understanding-ai-benchmarks/ · https://cnx-software.com/?p=80969 · Hailo community: LLMs — https://community.hailo.ai/t/can-the-raspberry-pi-ai-kit-support-running-large-language-models-llms/1217 · connecting to a PC — https://community.hailo.ai/t/how-can-i-connect-a-hailo-8-8l-to-my-pc-or-laptop/179 · UGREEN USB4 enclosure — https://community.hailo.ai/t/ugreen-usb4-m-2-nvme-ssd-enclosure-for-hailo-8-and-hailo-10h/5913 · HailoRT — https://github.com/hailo-ai/hailort · ASUS NUC 15 Pro+ — https://www.asus.com/us/displays-desktops/nucs/nuc-mini-pcs/asus-nuc-15-pro-plus/techspec

### Governance and method sources
- karpathy/llm-council — https://github.com/karpathy/llm-council · Ole Lehmann's skill listing — https://www.sourcepulse.org/projects/30268274 · coverage: https://www.analyticsvidhya.com/blog/2025/12/llm-council-by-andrej-karpathy/ · https://medium.com/@nisarg.nargund/andrej-karpathys-llm-council-fully-explained-5251bdc9a95f
- GitHub Docs: deleting your personal account — https://docs.github.com/en/articles/deleting-your-user-account · personal account reference — https://docs.github.com/en/account-and-profile/reference/personal-account-reference · docs source — https://github.com/github/docs/blob/main/content/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-your-personal-account/deleting-your-personal-account.md
- New World Encyclopedia, Negative (Apophatic) Theology — https://www.newworldencyclopedia.org/entry/Negative_Theology_(Apophatic_Theology)
