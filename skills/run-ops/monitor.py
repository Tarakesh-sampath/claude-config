#!/usr/bin/env python3
"""Silent-until-failure training run monitor.

Polls a log file (+ optionally a PID or docker container) and per-GPU nvidia-smi.
Prints nothing while the run is healthy. Exits when something happens:

  exit 0  -> run completed cleanly
  exit 1  -> failure detected (OOM / NaN loss / traceback / NCCL error / process died)
  exit 2  -> stall (log silent for --stall-min while the process is still alive)

On exit it prints a summary: reason, last per-GPU stats, and the log tail.
Designed to be launched with Claude Code's run_in_background so Claude is
re-invoked only when this exits.

Usage:
  monitor.py --log <path> [--pid <pid>] [--container <name>]
             [--stall-min 20] [--poll-sec 60] [--done-marker "=== DONE"]
"""
import argparse, os, re, subprocess, sys, time

FAIL_PATTERNS = [
    r"CUDA out of memory", r"OutOfMemoryError", r"torch\.OutOfMemoryError",
    r"NCCL (error|timeout|watchdog)", r"Watchdog caught collective operation timeout",
    r"^Traceback \(most recent call last\)", r"RuntimeError", r"AssertionError",
    r"Segmentation fault", r"Killed$", r"exitcode\s*[:=]\s*-?[1-9]",
    r"loss\s*[:=]?\s*(nan|inf)", r"\bnan\b.{0,20}loss", r"Loss became (nan|inf)",
]
FAIL_RE = re.compile("|".join(FAIL_PATTERNS), re.IGNORECASE | re.MULTILINE)


def sh(cmd):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception:
        return ""


def gpu_snapshot():
    out = sh("nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu,temperature.gpu "
             "--format=csv,noheader")
    return out or "(nvidia-smi unavailable)"


def proc_alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def container_state(name):
    return sh(f"docker inspect -f '{{{{.State.Status}}}} {{{{.State.ExitCode}}}}' {name} 2>/dev/null")


def tail(path, n=40):
    return sh(f"tail -n {n} {path!r}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--pid", type=int)
    ap.add_argument("--container")
    ap.add_argument("--stall-min", type=float, default=20)
    ap.add_argument("--poll-sec", type=float, default=60)
    ap.add_argument("--done-marker", default="=== DONE")
    a = ap.parse_args()

    scanned = 0  # bytes of log already scanned for failure patterns
    last_growth = time.time()

    def finish(code, reason):
        print(f"RESULT: {reason}")
        print(f"LOG: {a.log}")
        print("--- per-GPU ---")
        print(gpu_snapshot())
        print("--- log tail ---")
        print(tail(a.log))
        sys.exit(code)

    while True:
        time.sleep(a.poll_sec)

        # scan only newly appended log content
        try:
            size = os.path.getsize(a.log)
        except OSError:
            size = 0
        if size > scanned:
            with open(a.log, errors="replace") as f:
                f.seek(scanned)
                new = f.read()
            scanned = size
            last_growth = time.time()
            m = FAIL_RE.search(new)
            if m:
                finish(1, f"FAILURE pattern in log: {m.group(0)!r}")
        elif size < scanned:  # log rotated/truncated
            scanned = 0

        # process / container liveness
        alive = True
        if a.pid is not None:
            alive = proc_alive(a.pid)
        elif a.container:
            st = container_state(a.container)
            alive = st.startswith("running")
            if not alive:
                if st.endswith(" 0") and a.done_marker in tail(a.log, 200):
                    finish(0, f"COMPLETED: container exited 0, done-marker found")
                finish(1, f"FAILURE: container state '{st or 'gone'}'")

        if a.pid is not None and not alive:
            if a.done_marker in tail(a.log, 200):
                finish(0, "COMPLETED: process exited, done-marker found")
            finish(1, f"FAILURE: pid {a.pid} died without done-marker")

        # completion marker while still running (sequential drivers print it per stage;
        # only trust it if the process is gone — otherwise keep watching)
        if a.pid is None and not a.container and a.done_marker in tail(a.log, 5):
            finish(0, "COMPLETED: done-marker at end of log")

        # stall
        if (time.time() - last_growth) > a.stall_min * 60:
            finish(2, f"STALL: log silent for {a.stall_min:g} min (process still alive)")


if __name__ == "__main__":
    main()
