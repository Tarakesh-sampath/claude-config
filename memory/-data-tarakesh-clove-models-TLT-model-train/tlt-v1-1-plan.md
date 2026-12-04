---
name: tlt-v1-1-plan
description: "v1.1 = v1 (10B run) continued from its halfway checkpoint with GLAT + JEPA alignment only; folder, branch, switch steps"
metadata:
  node_type: memory
  type: project
  originSessionId: 040ccb08-2df2-4619-a660-58edffc9eaba
  modified: 2026-11-14T19:44:32.585Z
---

Agreed 2026-11-14/15: v2 is on hold (its ideas were right but tested too early). v1 runs to its halfway checkpoint
`TLT_model_train/checkpoints/tlt_10b/step_0019499.pt` (ETA about 7:13 PM IST, 16 Nov 2026), then stops; v1.1 continues from it.

- v1.1 folder `/data/tarakesh/clove_models/TLT_v1_1`, branch `v1.1` (commit c487598, not pushed), config `cfg/train_v1_1.yaml`.
- Additions only: GLAT (+ 1/t weight, lambda 0.5 -> 0.3 over v1.1's steps) for next_ce and reconstruction; JEPA-style
  alignment z_p -> e_{p+1}, arm a (detached), weight 0.1 ramped over 2,000 steps. Fresh MLflow run `tlt-v1.1` (new_run).
- The user decides when v1 stops: the stop-watcher was removed on request (15 Nov). Only an in-session notify-only check
  remains for step_0019499.pt; the milestone copier keeps a full copy of it in `checkpoints/tlt_10b_milestones/`
  ([[resumable-milestone-checkpoints]]), so v1.1 can start from it even after v1's keep_last deletes the original.
  Nothing starts v1.1 automatically.
- Before starting v1.1: run the offline eval (eval_full.py, all slots hidden) on step_0019499.pt as v1's baseline; GLAT
  changes what the logged next_ce measures, so v1/v1.1 compare only through the offline eval. Watch recon_ok (~99.9%),
  next_ce trend, align_cos rising from ~0.12. Ask the user before starting v1.1 (their rule: commit before training).
- latent-GLAT is noted for a later fine-tune, not now.

Related: [[tlt-stage1-shared-space-plan]], [[no-code-edits-during-live-run]].

Update 2026-11-16 (user approved): v1.1 is now a NEW run from step_0019499.pt via `train.init_from` (weights + data-stream
positions; fresh optimizer, steps from 0, own LR schedule; mixer token counts reset; new sources start at their first row;
`tracking.new_run` removed). Think convention changed: `<think>` only when a turn has reasoning (template), the loader strips
empty pairs from old caches (no rebuild: a rebuild breaks the saved positions). Serving: `--thinking auto|on|off`, request
fields enable_thinking / reasoning_effort. Planned new data: PleIAs/SYNTH (tasks incl. constrained writing with avoid_letter
kept; response_language dropped via `drop_rules`; reasoning into <think> where present) and FineWiki (method undecided:
recommended page_id not in the 2023 dump). STILL TO DECIDE with the user: steps, lr, warmup, SYNTH tasks/shares, FineWiki
method, downloads. Committed on branch v1.1 as 5ff96a9 (16 Nov 2026, not pushed). Arm b (align_detach: false) exists as a switch with a test, but no run or config uses it.

Update 2026-11-16 ~10:15 PM IST: review-fixes merged + review bugs fixed (e0a40ed); run settings decided by the user and
committed: old 18 sources only, 20,000 steps (math_code unread data lasts ~20,300 steps), lr 1.6e-4, warmup 500, cosine;
SYNTH + FineWiki go into the NEXT run from v1.1's end. v1 stopped by the user after step 19,540. Baseline offline eval of
step_0019499 (clean held-out rows, 8 steps/group): TLT_v1_1/logs/eval_v1_step_0019499.log. Smoke run: 36.2 GiB peak,
~12.5k tok/s (GLAT costs ~13% vs v1), resume exact. Serving "thinking off" on v1 weights goes off-topic (v1 always
starts with <think>); recheck on v1.1 checkpoints.

Update 2026-11-17 ~10:10 AM IST: v1.1's held-out eval was flat/slightly worse over steps 250-2000 (next_ce 1.324 -> 1.341;
mlm, len too) while the weighted align term grew 0.05 -> 0.51 (next_ce ~0.94). User approved a CONTROL run:
`cfg/train_v1_1_noalign.yaml` (lambda_align 0, commit 26ea1d2), checkpoints/tlt_v1_1_noalign, MLflow tlt-v1.1-noalign,
log logs/tlt_v1_1_noalign.log. Same start/seed -> same batches (verified steps 0-20). Run 2,000 steps (~8:50 PM IST), then
compare with `/data/tarakesh/.claude_scripts/TLT_model_train/compare_runs.py logs/tlt_v1_1.log logs/tlt_v1_1_noalign.log`.
If no-align clearly better -> it continues as the main run; if the same -> resume tlt-v1.1 from step_0002249.pt
(--resume latest) and look at the fresh optimizer instead. Plain GLAT runs in both; latent GLAT is not built.

Update 2026-11-28 (CLOSED): v1.1 stopped at step 2,390 (to start the control); the noalign control stopped at step 70 for
the user's GPU work. Result: align_cos 0.12 -> 0.43, held-out next_ce with every slot hidden flat (1.32-1.34): alignment
does not fix 1-pass decoding. Branch v1.1 pushed (f8c0398) with docs/results.md; worktree folder TLT_v1_1 removed;
checkpoints and logs on the NAS (/mnt/rnd/experiments/tarakesh/clove_models/TLT_v1_1/). Next plan: [[tlt-next-experiments]].
