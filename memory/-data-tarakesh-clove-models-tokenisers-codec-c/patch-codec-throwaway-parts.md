---
name: patch-codec-throwaway-parts
description: Patch codec bottleneck exists only to stop trivial decoder reconstruction (squeeze + noise); it and the next-patch predictor are discarded after codec training
metadata:
  node_type: memory
  type: project
  originSessionId: a3ee8fd0-43c7-4fcc-82b8-a99d0b14ffd9
  modified: 2026-09-24T09:28:36.168Z
---

The patch codec's bottleneck (1536→384→64→1536 Bridge + train-only noise) exists only to keep the decoder from reconstructing trivially: it squeezes and noises the decoder's input. It has nothing to do with encoder design — never use its capacity as an argument about what the encoder should or shouldn't encode. It and the next-patch predictor are both throwaway, discarded after codec training; the LLM later takes the bottleneck's slot (joint codec+LLM training is a separate project). What survives: encoder, length planner, slot decoder.

**Why:** the user stated both points explicitly (2026-09-24), correcting me when I argued encoder context would "spend bottleneck capacity".
**How to apply:** judge encoder choices (e.g. `context_patches`) on what the LLM needs from the patch embedding, not on bottleneck size; keep the bottleneck and predictor separable in checkpoints and exports. The spec lives in `new arch.md`.
