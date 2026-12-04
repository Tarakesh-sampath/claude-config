---
name: gpu-xid8-lockup
description: "28 Nov 2026 AFT-3 crash = driver RC watchdog Xid 8 (GPU locked 7 s), not our kernels; long queues use 15M checkpoints + auto-resume (user OK)"
metadata:
  node_type: memory
  type: project
  originSessionId: e333e8de-193f-4e75-a1b6-43f39bece62a
  modified: 2026-11-28T07:54:18.061Z
---

28 Nov 2026, 11:02 AM IST: testbench run g3_aft3 died in an eval with CUDA_ERROR_LAUNCH_TIMEOUT. Kernel journal (user ran
sudo): `NVRM: RC watchdog: GPU is probably locked! Notify Timeout Seconds: 7` + `Xid 8, name=python` (our process).
H1 profile of the same eval: longest kernel 7.3 ms (bf16 GEMM), Flex < 1.3 ms, so not a slow kernel of ours; the same
eval passed in AFT-1/AFT-2. Cause left open: one-time GPU/driver lock-up (driver 595.99) or a rare kernel hang.
It is the driver's RC watchdog, not the Xorg display watchdog (removing Xorg would not help).

**How to apply:** long queues checkpoint every 15M tokens and auto-resume from the newest checkpoint (max 3 retries per
run; user approved this for the AFT-3/AFT-4 queue). If Xid 8 repeats, compare time/phase/pid: same place = kernel,
random = GPU/driver; then the user checks the GPU with the admin. Related: [[method-test-gemma3-4b]].
