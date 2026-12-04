---
name: stage-pipeline
description: "State of the indexer -> stage 1 -> stage 2 training pipeline as of 2026-10-10, stage-1 loss comparison, and the open raw-chunk loss decision"
metadata:
  node_type: memory
  type: project
  originSessionId: 80feebb8-9ca0-4211-9ac5-c5c84c545442
  modified: 2026-10-10T18:02:20.473Z
---

As of 2026-10-10 the indexer (`ckpt/indexer_v1/final`, step 3783, stopped at plateau) and three stage-1 variants are done; stage 2 has not started.
- Stage 1 variants, identical except the loss: `stage1_prime` (DFT), `stage1_prime_hybrid` (indexer-guided DFT Hybrid), `stage1_prime_ce` (plain CE). Results in `docs/stage1_dft_report.md`.
- Outcome: same top-1 gain for all three. DFT raises CE and grows the p<0.01 tail; CE gets the lowest CE but flattens (mean p below base) and drifts general sets 2-3x more than hybrid, with noisy grad norm (p90 3.5). On 2026-10-10 the user chose to continue the hybrid stage-1 LoRA unmerged in stage 2 (`cfg/stage2.yaml` `init_from: ckpt/stage1_prime_hybrid/final`). A bf16 merge was rejected: it loses 20-43% of the stage-1 delta norm (34-51% of changed elements round to 0) and would make `base_reference()` mean the stage-1 model.
- The user benchmarks base/DFT/hybrid/CE in BenchBench (`/data/tarakesh/BenchBench`) themselves with their own SGLang composes; BenchBench now has sampled (`decoding.n_samples`) and `mode: loglik` runs.
- Loss mapping chosen for stage 2: domain closed/single/chain and the instruction bucket use dft_hybrid; ntp and hard replay use CE; math/code/gk/conversation use DFT.
- 2026-10-11 ntp smoke result: dft_hybrid + `indexer.empty_source: bos` + `loss_scale: 0.1` cuts ntp-step grad norm to median ~0.5 (CE: 33); reproduced in a repeat run (`_r2`). Grad-norm spikes on steps WITHOUT ntp (0.7-2.6, also in plain-CE run A at 8.4) are not data or code: on fixed weights step 3 is 0.236 in 6 repeats, but +-4e-8 weight noise gives 0.21-1.27. The extra gradient sits on a few tokens and jumps 100-3000x inside the backward of sliding-attention layers 8 and 7 (attention-input path), then lands only in LoRA of layers 0-6. Same with the SDPA math kernel (spike moves to another seed), so not a kernel bug; k/v pre-norm sizes are normal. Diagnostics: `.claude_scripts/Router_training/grad_repeat.py`, `kv_rms.py`.
- Open decision (unanswered): raw chunks score CE 5-6.5 as raw text on the IT model vs 1.0-1.6 as an assistant turn, so plain-CE ntp gives CE ~9 and grad norms 8-51 in stage 2.

**Why:** these choices are not visible from the code alone and are needed when the user resumes.
**How to apply:** check `docs/stage1_dft_report.md` and `docs/indexer_findings.md` before changing the loss, the mix or stage 2's init. Related: [[doc-qa-split-frozen]].
