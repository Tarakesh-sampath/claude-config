---
name: run-ops
description: Status and control of any running job — training, generation, labelling, evaluation, build, or model container. Use for "progress", "status", "ETA", "is it done", "how long", "watch it", "tell me when it finishes", "notify me", "pause", "stop", "resume", "relaunch", "concurrency", and to launch a long job detached. Notify only; stop or restart only on an explicit command.
---

# run-ops — running jobs

## Status report (one-shot)
Answer with one compact table. Times in IST, 12-hour.

| Field | Source |
|---|---|
| Alive | PID or container state (`pgrep -af`, `docker ps`) |
| Progress | step / total (or rows / total), % |
| Rate | recent steps/s or tokens/s from the last log lines |
| ETA | remaining ÷ recent rate → finish time ("7:13 PM IST") |
| Signals | latest loss, grad norm, LR (training); error count (generation) |
| GPU | `nvidia-smi` memory and utilization |
| Last checkpoint | step, path, time |
| Problems | errors, stall (log age), NaN, OOM |

Read only the end of logs (`tail`, new lines). Never dump a whole log.

## Launch (only when asked)
- Check `nvidia-smi` first. Never evict another run.
- Long jobs: detached with `nohup` or `setsid`, logging to a file, so an SSH
  close does not kill them. Claude background tasks end with the session; use
  them only for tests and checks of a few minutes.
- Report: command, PID, log path, completion marker.

## Watch (when asked)
- Use `Monitor` or `/loop` on the log and PID. Interval: 5 min default;
  1–2 min for short jobs; 10–20 min for multi-hour jobs.
- Each tick: process state, new log lines only, step/loss/rate, log age, GPU.
- Quiet while healthy. Notify on completion, failure, stall, and the
  milestones Tarakesh asked for (for example each checkpoint).
- Stop the watcher when the job ends or Tarakesh says. No orphan loops.
- Fallback: `~/.claude/skills/run-ops/monitor.py` as a visible background task.

## Control
- Watching permits observation and notification only.
- Stop, pause, restart, resume, config change, kill, cleanup: only on an
  explicit command for that job.
- Shared endpoints: max half the workers unless Tarakesh says different; lower
  concurrency when asked.

## Terminal states
- **Failure:** the first actionable error, the log path, the rank for
  OOM/NaN/NCCL. Give a restart command; do not run it.
- **Stall:** how long the log is unchanged; whether the process and GPU are
  active. Slow is not stalled.
- **Completion:** runtime, final step or metric, artifact paths.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
