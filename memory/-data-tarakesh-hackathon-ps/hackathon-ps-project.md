---
name: hackathon-ps-project
description: "Hackathon PS project goals and constraints (24h, teams of two, AI tools allowed, intermediate level, public data, hidden eval)"
metadata:
  node_type: memory
  type: project
  originSessionId: 522ecb53-10ac-4800-8ee4-7a99271b3188
  modified: 2026-11-16T07:56:32.213Z
---

13 SIH-format problem statements across 6 domains for a 24-hour hackathon, teams of two, students may use AI tools. Agreed constraints (2026-11-15):
- Difficulty: intermediate at most; core outcomes reachable by an average team in ~12 h.
- Datasets must come from public sources; organizers may transform/generate from them.
- Not anti-cheat: cheating is caught from proofs (commit history, logs, demo).
- Pattern agreed for PS-02, PS-08, PS-09: teams fetch public data themselves; organizers keep a hidden eval set and run team pipelines on it.
- Eval sets (hidden keys) made by Sonnet/Haiku agents; normal/team-facing generated sets made by local Gemma (vLLM) given real public context.
- Repo: private GitHub Tarakesh-sampath/hackathon-ps; data/ is gitignored.
- PS-05 uses AVE (HF mirror UnFaZeD07/AVE-Dataset), not LLP: YouTube bot-blocked this machine and ~37% of LLP clips are dead (decided 2026-11-15).
- 2026-11-16 data decisions: PS-13 hidden/practice = CORD-v2 receipts + FUNSD forms (all SROIE overlaps Find it again); PS-08 review text not redistributed (teams run a download/build script); PS-08 hidden F1 uses team labels as-is; PS-05 stream 5 min; PS-12 practice keys without cluster columns.
- Scoring is done by human judges (decided 2026-11-16). Score formulas/scripts are only aids; do not spend effort tuning formulas. Focus on PS applicability, dataset quality, and what judges should check during validation.
- PS-11 run model (2026-11-16): organizer hosts ONE portal server on their machine; teams' agents hit it over LAN from their own laptops; per-team isolated runs, hidden tasks unlocked by organizer, judge dashboard for human scoring. Organizer bundle: /data/tarakesh/hackathon_ps11_bundle; zips in hackathon_ps/dist/.
- PS-06: the mixed d/m/Y and m/d/Y dates in `D.O.A` (resolvable via the `month year` column) stay unfixed and unhinted; the user wants students to solve it (decided 2026-11-15).

**Why:** the user wants students tested on thinking and building under pressure, not on hard research.
**How to apply:** keep proposals at intermediate scope; design every PS with an explicit hidden eval set. See [[confirm-before-editing-ps-docs]].
