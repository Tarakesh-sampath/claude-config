---
name: s2llm-phase1-results
description: Measured SpiNNaker2 one-chip limits (2026-11-06) for the SmolLM-135M int8 plan
metadata:
  node_type: memory
  type: project
  originSessionId: f3853000-2654-4b60-9bcb-c8029478bb49
  modified: 2026-11-06T03:53:37.829Z
---

Phase 1 hardware run on frame_1_3b chip (0,0), 2026-11-06 (executed notebook: `/data/tarakesh/py-spinnaker/hw_bench.ipynb`):
- PE clock 300 MHz; TC2 1 MHz timer and DWT agree.
- MLA int8 matmul correct for all SmolLM shapes; 46.4–49.4 MAC/cycle of 64 (73–77%), ~14–14.8 GMAC/s per PE, scales linearly to 148 PEs.
- DRAM: 1 PE max ~476 MB/s (64 KB chunks). Each LPDDR4 interface ~1.6 GB/s (saturates at ~16 PEs); both interfaces ~3.2 GB/s per chip, so 25.6 Gbit/s is per chip.
- Weight-streamed matmul: DMA 88–98% of time; one-chip decode bound ~24 tok/s for 134.5 MB of int8 weights.
- Open issue: any DRAM test with all 148 PEs ends with every PE still RUNNING (0xB0000002); 64 PEs work. MLA-only with 148 PEs works.

**Why:** These numbers drive the design choice between DRAM streaming on one chip and spreading weights across the 48 chips.
**How to apply:** Use them as the measured baseline; do not re-derive from papers. See [[spinnaker-board-access]].
