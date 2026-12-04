---
name: clove-writable-paths
description: "HARD RULE — only /data/tarakesh/clove-dev, /data/tarakesh/clove_train and /data/tarakesh/clove_models/module_idea are writable; every other path is read-only"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 1cd0ac2d-cc94-4be3-a103-dfd9a418f100
  modified: 2026-09-08T12:39:07.479Z
---

Writing is allowed in exactly three places:

- `/data/tarakesh/clove-dev` — the `dev_trainer` git worktree of clove (tier 1 changes)
- `/data/tarakesh/clove_train` — tier 2, its own repo
- `/data/tarakesh/clove_models/module_idea` — the design docs (`PRIOR_ART.md`, `CRITIQUE.md`)

**Everything else is read-only.** Named explicitly: `/data/tarakesh/clove` (the main worktree),
`/data/tarakesh/clove_models/clove_1b`, `Ocr-Vlm`, `Ocr-Vlm-v2`, `Ocr-Vlm-db_b`, `Wide_model`,
`Backup_original`, `/data/models`.

**Why:** `/data/tarakesh/clove` is an **editable path dep of four repos at once** —
`Ocr-Vlm*/pyproject.toml:33` each hardcode `clove = { path = "../../clove", editable = true }`
and `clove_1b/clove` is a symlink to it. An edit there lands in all four on their next run with
no version signal (clove's own rule 10, and `clove_1b/CLAUDE.md` says the same). The `clove-dev`
worktree exists so the `dev_trainer` branch never moves the directory those four consumers read.

**How to apply:** read anything, write only in those three. Do not `git checkout` inside
`/data/tarakesh/clove`. Proposed changes to a read-only repo go in a `module_idea/` doc or a
patch, never applied directly. Related: [[clove-import-convention]].
