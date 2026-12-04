---
name: spinnaker-board-access
description: "How the user reaches the SpiNNaker2 board (SpiNNcloud Jupyter, frame_1_3b) and the run workflow"
metadata:
  node_type: memory
  type: project
  originSessionId: f3853000-2654-4b60-9bcb-c8029478bb49
  modified: 2026-11-06T03:53:32.433Z
---

The SpiNNaker2 board is not reachable from this machine (10.10.180.48). The user runs code on a SpiNNcloud-hosted Jupyter server (user `lab_usr`, Python 3.12.3, folder `~/examples/snn/comp_check`) and copies executed notebooks back into `/data/tarakesh/py-spinnaker/`.

Board: one 48-chip board, `hardware.SpiNNcloud48NodeBoard(machine_name="frame_1_3b", eth_ip="192.168.2.5")` (also via `hardware_config.HARDWARE_CONFIG`). 7104 app PEs = 48 x 148. The server has an ARM toolchain (kernels build there).

**Why:** All hardware tests are prepared here and run by the user; results come back as notebooks/JSON.
**How to apply:** Ship a zip of the s2-llm project + a notebook that uses `HARDWARE_CONFIG`; dry-run notebooks locally with the fake backend in `s2-llm/tests` before shipping. See [[s2llm-phase1-results]].
