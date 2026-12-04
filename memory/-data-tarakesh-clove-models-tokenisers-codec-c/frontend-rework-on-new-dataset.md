---
name: frontend-rework-on-new-dataset
description: "Version D front end: no entropy model; deterministic word patches from the tokenizer, max_patch_len 16"
metadata:
  node_type: memory
  type: project
  originSessionId: 96f84f86-cd78-4499-9fc9-38e55839362e
  modified: 2026-10-16T06:49:41.354Z
---

Decided 2026-10-16 for codec version D: the entropy patcher is removed from the pipeline entirely.
Patches are deterministic word patches from the tokenizer (leading-space / after-whitespace / BOS
starts a patch; punctuation and digits stay with the preceding word), `max_patch_len: 16` fixed —
longer strings (~0.016% of words, mostly URLs) split into several patches. Tokenizer:
`final_tokenizer` (V=29968, `<s>`=1). The user will supply a new, cleaner corpus for D training.

**Why:** the user's view — entropy patching was needed for bytes; tokens already carry word units.
**How to apply:** don't propose patcher retraining, θ calibration or entropy caches for D. Prefer
computing patch ids in the loader over u64 boundary cache files (disk is tight). Related:
[[codec-d-design]], [[patch-codec-throwaway-parts]]
