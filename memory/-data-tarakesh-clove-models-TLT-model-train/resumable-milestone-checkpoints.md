---
name: resumable-milestone-checkpoints
description: "The user wants full, resumable checkpoints kept at intervals so any experiment can branch or resume from earlier steps"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 040ccb08-2df2-4619-a660-58edffc9eaba
  modified: 2026-11-14T19:44:25.325Z
---

Keep FULL checkpoints (model + optimizer + step + data-stream state + MLflow id), not weights-only, at regular intervals for
every long run, so the user can resume or branch an experiment from earlier steps. Rolling `keep_last` alone is not enough.

**Why:** 2026-11-15 the user found that v1's `keep_last: 2` had already deleted every earlier checkpoint, and said they want to
resume from any step to experiment (e.g. resume v1 itself, or branch v1.1 from a past step).

**How to apply:** at the start of a long run, plan the interval with the disk budget (one TLT checkpoint is 7.39 GB; every 250
steps of a 39k-step run needs about 835 GB) and say what fits. For v1 a copier keeps every 3,000 steps + step 19,499 + the last
step in `TLT_model_train/checkpoints/tlt_10b_milestones/` (`/data/tarakesh/.claude_scripts/TLT_model_train/milestone_copier.sh`,
log `logs/milestone_copier.log`); it ends when v1 stops and must be restarted with v1. Check a copy against its source once.
Related: [[tlt-v1-1-plan]].
