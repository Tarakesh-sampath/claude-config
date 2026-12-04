---
name: codec-d-design
description: Codec D work moved to /data/tarakesh/clove_models/TLT_model_train; read its CLAUDE.md and docs/ before continuing
metadata:
  node_type: memory
  type: project
  originSessionId: 96f84f86-cd78-4499-9fc9-38e55839362e
  modified: 2026-11-12T04:31:58.164Z
---

The version-D patch codec (768 table, patch-local encoder, two channel maps -> 1536 pool, clove-1b-sized middle,
length planner, cross-attention slot decoder) is now built as its own repo, **TLT_model_train**
(`/data/tarakesh/clove_models/TLT_model_train`, github.com/Tarakesh-sampath/TLT_model_train, private). The codec-D worktree
(`tokenisers_codec_d`) only holds the old codec-C code; do not extend it. In TLT_model_train, `CLAUDE.md` has commands, rules,
gotchas and the current state; `docs/arch.md` is the user's design text (keep it as is), `docs/implementation.md` the as-built
notes, `docs/data.md` the data plan and token counts.

**Why:** the user asked (2026-11-12) to move the TLT conversation into its folder and continue there.
**How to apply:** for any TLT question or change, work in that folder and follow its CLAUDE.md; never overwrite docs/arch.md
(the user objected when a rewrite replaced it). Related: [[frontend-rework-on-new-dataset]]
