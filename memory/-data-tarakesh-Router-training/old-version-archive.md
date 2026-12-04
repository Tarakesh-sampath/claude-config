---
name: old-version-archive
description: Previous training round archived in old_version/ (2026-10-07); ckpt/ and export/ now live there
metadata:
  node_type: memory
  type: project
  originSessionId: bcf872fa-201b-420e-ab98-deca5dd634d4
  modified: 2026-10-07T14:18:57.170Z
---

On 2026-10-07 the user archived the previous training round:
- `old_version/` holds a snapshot copy of `router_training/`, `cfg/`, `scripts/`, `results/`, `plot/`, `logs/`, `FINDINGS.md` and the old JSONL mixture in `old_version/data/`. It is self-contained, because `data.py` resolves `data/` relative to itself.
- `ckpt/` and `export/` were moved into `old_version/`. Only `ckpt/mode_b_9mil_bf16/step_000500` and `step_002840`, plus `export/mode_b_9mil_bf16_step002840`, were kept; the other checkpoints and the step-1500 export were deleted.
- The compose files now mount from `old_version/export/`.
- Since 2026-10-09 the root again has `router_training/` and `cfg/`: the new indexer + stage pipeline (see [[stage-pipeline]]). `model.py`, `router_tap.py`, `metrics.py`, `tracking.py`, `data.py` were copied from `old_version/`; builders no longer need a PYTHONPATH workaround.
