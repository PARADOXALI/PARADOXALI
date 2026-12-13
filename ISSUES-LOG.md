# ISSUES-LOG.md — real problems on the way to the scoreboard

One line per problem. Format:

`- [YYYY-MM-DD] MACHINE · PROBLEM: … → FIX: … → STATUS: open | closed`

Rules: log only things that actually broke (not plans), keep the fix reproducible, close it when it's closed. GitHub Issues #1–#3 track the open jobs; this file tracks what went wrong while doing them.

---

- [2026-09] GitHub · PROBLEM: account accidentally deleted mid-September, repo presumed lost → FIX: deletion never completed; account recovered 11 Dec 2026, repo intact (1 commit, 7 files); backup zip kept as safety copy → STATUS: closed
- [2026-11] Ollama · PROBLEM: the Ollama API exposes no hidden states, so the detector cannot read a model served by Ollama → FIX (planned): run the model through `transformers` (Stage 0 does), and/or score answers with a separate observer model (Oct 2026 papers) → STATUS: open
- [2026-12-11] GitHub · PROBLEM: Claude's workspace could not push or open issues (sandbox proxy blocks repos not linked through the Claude GitHub App; a PAT was refused too) → FIX: Claude GitHub App installed on `paradoxali` (13 Dec); commit #3 and issues #1–#3 went through without any token → STATUS: closed
