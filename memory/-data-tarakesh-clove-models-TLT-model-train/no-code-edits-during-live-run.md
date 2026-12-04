---
name: no-code-edits-during-live-run
description: Do not edit the TLT repo code while a training run is live; check for a running run and ask first
metadata:
  node_type: memory
  type: feedback
  originSessionId: 040ccb08-2df2-4619-a660-58edffc9eaba
  modified: 2026-11-13T08:50:42.664Z
---

Before changing code in `/data/tarakesh/clove_models/TLT_model_train`, check whether a training run (e.g. the 10B run,
`scripts/train.py --cfg cfg/train_10b.yaml`) is running, and if so, do not edit; ask the user first.

**Why:** On 2026-11-13 the user restarted the 10B run mid-conversation and then had me revert a code change I had made
for stage-1 experiments, saying not to change the code while that run is going (a resume would pick up the changed code).

**How to apply:** `pgrep -af scripts/train.py` before any edit to `tlt/`, `scripts/`, or configs used by a live run.
Experiments go in the separate workspace `/data/tarakesh/clove_models/TLT_stage1` (branch `stage1-shared-space`), never in TLT_model_train while the 10B run is live. Related: [[tlt-stage1-shared-space-plan]].
