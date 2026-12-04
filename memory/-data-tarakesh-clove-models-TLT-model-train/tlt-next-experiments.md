---
name: tlt-next-experiments
description: "Planned TLT experiments (28 Nov 2026) after the v1/v1.1 findings - exp1 TLT_10b baseline, exp2 joint TLT + CALM energy loss, exp3 staged codec (noisy, then frozen) + NTP/wordNTP + CALM on the LLM"
metadata:
  node_type: memory
  type: project
  originSessionId: 040ccb08-2df2-4619-a660-58edffc9eaba
  modified: 2026-11-28T07:11:31.762Z
---

Agreed direction 28 Nov 2026 (user's plan, open points not decided yet):
- **exp 1:** the TLT_10b run (v1) as the baseline.
- **exp 2:** same TLT (MLM, reconstruction, NTP/wordNTP) plus a CALM energy-score loss on the LLM, all trained together.
- **exp 3:** encoder + decoder trained first with z + sigma*noise, where the user wants the noise taken from the (still untrained) LLM tower output; after a token limit estimated from the v1 logs, freeze encoder+decoder, then NTP/wordNTP + CALM loss train the LLM only.

Why: v1 showed the parallel decoder mixes candidate words in 1 pass (art 0.38 / m 0.38 -> "artificing"); per-slot NTP trains the LLM toward the average (blur); InfoNCE alignment (v1.1) raised cos 0.12->0.43 with no decoding gain. CALM (arXiv 2510.27688) samples the next vector with an energy head and decodes it with a noise-robust 1-pass autoencoder (99.9% at sigma~0.3).
User's research direction: keep a PARALLEL decoder (1-2 passes); the decoder is a codec map (embedding + count -> tokens) trained by reconstruction; the LLM must learn to choose.

How to apply: open decisions to raise in the brief - exp1 = reuse v1 step_0019499 (5.1B tokens) or rerun; meaning of the user's term "wordNTP"; LLM-output-as-noise vs Gaussian/VAE noise (leak/scale risk); target stop-grad in exp2; equal tokens + clean held-out eval for all; 1-pass/noisy reconstruction measurement on v1 first. Reports: /data/tarakesh/.tmp/research_{latent_losses,nat_multimodality,parallel_decoder}.md, Fast BLT text in /data/tarakesh/.tmp/fastblt_paper/.
Related: [[tlt-v1-1-plan]], [[resumable-milestone-checkpoints]].
