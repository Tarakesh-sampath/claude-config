---
name: aft1-serving
description: "AFT_1 served by serve/docker-compose.yml service aft1 (port 11523, key AFT1_API_KEY); bf16 weights only, no torch compile"
metadata:
  node_type: memory
  type: project
  originSessionId: d54a6f4a-714e-47ea-b254-fa3b3a805273
  modified: 2026-10-15T08:28:52.518Z
---

AFT_1 (`export/stage_2_v3_final`) is served by service `aft1` in `serve/docker-compose.yml`: container `tarakesh_router_aft1`, port 11523 (0.0.0.0), model name `aft1`, key `AFT1_API_KEY` in `serve/.env`. bf16 weights, fp8_e4m3 KV, deterministic, thinking off by default like the reference (enable per request). Set up 2026-10-15.

**Why:** online `--quantization=fp8` destroys the merged LoRA delta (user agreed on 2026-10-15 to keep bf16). `--enable-torch-compile` (copied from model_docker's 26B service) made every decode step return NaN logits (`<pad>` after the first token) on this image/sm_120; removing it fixed decode.
**How to apply:** do not add fp8 weight quantization or torch compile back to merged-export services without re-testing decode output. Related: [[aft-1-naming]], [[benchmarks-run-by-someone-else]].
