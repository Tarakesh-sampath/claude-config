---
name: model-training
description: Any model training run — Tarakesh calls each one an "experiment" — from plan to smoke test, launch, resume, or branch. Use for "start training", "new run", "smoke", "smoke test", "A/B", "arm a / arm b", "pilot", "warmup", "resume from checkpoint", "branch from step N", "token budget", "VRAM fit", loss or optimizer changes, and any training config.
---

# model-training — what we always settle for a run

## Before the run: the checklist
Settle each row, or mark it "same as <run>". Show it as one table before launch.

| Item | What to settle |
|---|---|
| Goal | what this run must show; the one variable changed; the control; the deciding metric |
| Run identity | new run or resume; run name; config `cfg/<run>.yaml`; output and checkpoint paths; other runs stay untouched |
| Data mix | sources, tokens per source and group, mix rules, warmup data (details: `data-work`) |
| Objective | loss terms and weights; follow the stage spec exactly — add nothing |
| Optimizer | optimizer, LR, schedule, warmup steps |
| Batch | micro-batch tokens, grad accumulation, effective batch = micro × accum × world size |
| Budget | total tokens, steps, measured step time, ETA in IST |
| Fit | stage order; peak VRAM vs 96 GB; other GPU users (`nvidia-smi`); free disk |
| Checkpoints | full and resumable (model + optimizer + step + data-stream state + MLflow id); interval vs disk budget; milestone copies so any step can be resumed or branched — `keep_last` alone is not enough |
| Logging | progress lines for ETA; MLflow run and metric grouping; grad norm |
| Baseline | step-0 eval, logged to MLflow |
| Git | ask Tarakesh to commit the code; commit only this run's files (`git-commit`) |

Check label alignment, loss masking, trainable parameter count, precision
boundaries, and resume semantics before the first long run of a new setup.

## Run ladder — use the smallest rung that answers the risk
1. config and import validation
2. one batch forward
3. forward + backward + optimizer step
4. smoke: reaches logging, eval, and checkpoint save
5. resume from the smoke checkpoint
6. pilot: long enough for stable throughput and memory
7. full run

A/B smoke: the same data slice, seed, window, and token budget for each arm.
Report a comparison that is not controlled. Smoke configs and files are
temporary: keep them out of the run's commit.

## Measure (from the pilot)
Peak VRAM, step time, tokens/s, loss components, grad norm, data wait,
checkpoint size and save time, tokens per step. ETA from steady-state
throughput (exclude warmup); show the arithmetic.

## Launch
- Only on an explicit "go". One change at a time.
- Detached so an SSH close does not kill it:
  `nohup uv run … > logs/<run>.log 2>&1 &`. Then hand over to `run-ops`.
- Report the exact command, config path, log path, checkpoint path, and
  completion marker.

## During and after
- Status, ETA, watching, pause, stop: `run-ops`. Notify only; Tarakesh decides
  when to stop.
- Do not edit code that the live run uses. New experiments go in a separate
  workspace or branch.
- Never restart after a failure. Find the first actionable cause, propose the
  minimal change, and wait for approval.
- After the run: `model-eval` (base comparison, KL, curves).

## Mistakes not to repeat
- Resumed the old run when a new run was asked → new run name; old run unchanged.
- Added NTP when the stage spec said DFT only → follow the stage spec exactly.
- Skipped the step-0 eval → log it before training.
- `keep_last: 2` deleted every earlier checkpoint → plan milestone checkpoints.
- Committed smoke and stage-1 files with the run → commit only this run's files.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
