---
name: aft-next-runs
description: "Planned follow-ups to AFT_1 (AFT_2/AFT_3/OPD data runs + M1-M4 loss variations) are recorded in docs/aft_next_runs.md"
metadata:
  node_type: memory
  type: project
  originSessionId: d54a6f4a-714e-47ea-b254-fa3b3a805273
  modified: 2026-10-15T09:07:44.909Z
---

The user's plan after AFT_1 (stated 2026-10-15) lives in `docs/aft_next_runs.md`: AFT_2 (closed-book Q&A + abbrev, no NTP), AFT_3 (same rows with context, answer-only loss), OPD (KL from no-LoRA teacher with context to LoRA student without). Same domain rows by row count for AFT_2/AFT_3; abbrev + general identical.

Added 2026-10-26 (motivation: AFT_1 lost some reasoning): loss variations M1 router-preservation/balance loss with the router frozen (inspired by DeepSeek-V3's small seq-wise balance loss), M2 syntactic smoothing (`syntactic-smoothing/` clone; user said "semantic"), M3 focal gamma=2/3 on AFT priority tokens, M4 Tversky alpha+beta=0.5 replacing DFT on non-priority tokens.

**Why:** the user wants to isolate the effect of each dataset part.
**How to apply:** read that doc before configuring any of these runs; its "open points" need the user's answers first (method-choice rule). Related: [[aft-1-naming]], [[stage-pipeline]].
