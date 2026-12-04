---
name: tlt-stage1-shared-space-plan
description: "The agreed stage-1 design for TLT (shared word-embedding space, 30% word damage, held-out clean patches) and its workspace"
metadata:
  node_type: memory
  type: project
  originSessionId: 040ccb08-2df2-4619-a660-58edffc9eaba
  modified: 2026-11-13T11:02:46.910Z
---

Goal (user, 2026-11-13): encoder output and decoder input live in ONE word-embedding space (like a VAE latent), so the
encoder + decoder + planner can later be frozen and any middle LLM plugged in. The middle is a normal causal
next-word (word-patch) LLM; its z[i] must land close to the clean patch embedding e[i+1].

Stage-1 design agreed (to build in workspace `/data/tarakesh/clove_models/TLT_stage1`, branch `stage1-shared-space`,
started from the cleaned `tlt-10b-run` commit; the 10B run's folder TLT_model_train must not be edited):
- 14-layer middle (~0.39B), width 1536.
- Damage: 30% of the words per row; inside a picked word each token masked with chance 50%, at least one; mask only;
  words holding a special token are never picked.
- The INPUT ROW is the damaged row. Held-out CLEAN PATCHES: only the damaged words, encoded again from their clean tokens
  as a small pre-batch (the encoder is patch-local, so an undamaged word's embedding from the input row is already clean).
  User asked NOT to call this a "clean row" — say "input row" and "held-out clean patches".
- Losses: next_ce (decoder on z), reconstruction from the clean patch embedding + random noise (VAE-like), reconstruction
  from the damaged patch (damaged words that keep a real token), MLM on masked tokens, planner on z (next length) and on
  the clean patch embedding (its own length), JEPA alignment z_p vs clean e_{p+1}: two arms (a) detached, (b) not detached.
- Experiments share the GPU with the 10B run (slows it ~11% per smoke arm).

Updates later on 2026-11-13 (this is "v2", one experiment against v1 = the 10B run):
- Damage only words of 2+ tokens: word_prob 0.4 of them, token_prob 0.5, at least one masked AND one kept; k = 0.
- One reconstruction input per word: undamaged = clean + noise (up to 1.0 x rms); damaged = its damaged embedding.
- Middle: the ORIGINAL 30-layer 1B (825.9M), not 14 layers. Add a 30-layer baseline arm.
- Decoder hidden slots by GLAT over the whole row (pass 1 all hidden no-grad, d = wrong tokens, reveal lambda*d random
  tokens, lambda linear 0.5 -> 0.3), for next_ce AND reconstruction.
- User insisted: the masked-diffusion 1/t loss weight per word (t = hidden share of the word; max weight 16); also log
  the unweighted CE and the GLAT metric (wrong tokens per word, exact-word rate in pass 1).
- Arms: v2a (alignment target detached), v2b (not detached), 30-layer baseline. Papers in TLT_stage1/ref/papers.

Related: [[no-code-edits-during-live-run]].
