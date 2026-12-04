---
name: router-kl-stage-layerwise
description: "Planned router phase after a bias-on AFT stage: layer-wise (teacher-forced) KL fit of a no-bias router to the biased router, experts+LoRA frozen"
metadata:
  node_type: memory
  type: project
  originSessionId: 93178564-f9bb-4e3c-9b7a-2170ca8f96a4
  modified: 2026-11-18T09:52:34.165Z
---

Decided 2026-11-18 (user): after an AFT stage run with a router bias on (router weights fixed, experts+LoRA train), a second
"router phase" freezes experts and LoRA and trains only the router so the router WITHOUT bias matches the router WITH bias.
The user chose the **layer-wise** variant: per layer, teacher = softmax(proj(h) + b), student = softmax(proj'(h)), same input h
from the frozen biased model, KL summed over layers; no second full-model pass. End-to-end KL was the rejected alternative.

**Why:** experts were trained under biased routing; dropping b at export would mismatch them, and serving engines have no router
bias (SGLang Gemma4Router.proj is built with quant_config=None, no bias).

**How to apply:** nothing is built yet. Needs first: the bias stage itself (bias added to logits before softmax so the student can
copy it; DeepSeek selection-only variant cannot be copied). Check after the fit: per-layer top-k agreement on held-out tokens, then
end-to-end eval (topk_overlap, switch_rate, loss/*) of no-bias vs biased model. Related: [[aft-next-runs]].

**Update 2026-11-18 (user):** order is QAT priming + QAT fine-tune first. Later the user benchmarks with and without the router bias; if the loss change is minimal the bias is dropped and this KL stage is skipped. Fallback to KL: patch SGLang's router to read the bias instead.
