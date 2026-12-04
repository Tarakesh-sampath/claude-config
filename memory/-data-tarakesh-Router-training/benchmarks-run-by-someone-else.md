---
name: benchmarks-run-by-someone-else
description: "Do not start BenchBench (or any benchmark) runs; another person runs them. Claude's part is export + serving."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 80feebb8-9ca0-4211-9ac5-c5c84c545442
  modified: 2026-10-12T04:45:56.740Z
---

Do not start any benchmarking run (BenchBench run_bench, judge scoring, compare). A separate person handles benchmarks.

**Why:** the user said so on 2026-10-12 after I started a base bf16 gate run myself (stopped it partway; partial results in BenchBench/results/base_bf16_gate).
**How to apply:** for "benchmark this checkpoint", do the export (`router_training/export_merged.py`) and serving (`Router_training/serve/docker-compose.yml`, keyed via serve/.env), verify the endpoint, then hand over endpoint + model name + where the key lives. Related: [[stage-pipeline]].
