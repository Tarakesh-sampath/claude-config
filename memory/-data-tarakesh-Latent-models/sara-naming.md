---
name: sara-naming
description: SARA stage-1 part names — encoder / middle / decoder boundaries as Tarakesh defines them
metadata:
  node_type: memory
  type: project
  originSessionId: 3a93d993-24b7-4ad4-a467-6fd903437470
  modified: 2026-12-01T11:08:41.517Z
---

Tarakesh's names for SARA (project at /data/tarakesh/Latent_models/SARA), set 2026-12-01:
- **Encoder**: token ids → shared 768 table (MLM 15%) → position → 6 sandwich blocks → two channel maps (→1536)
  → attention pool → 2-layer MLP 1536→3072→1536 + RMSNorm. Output: 1536 per patch.
- **Middle**: 1536 → 384 → 128 (mu with parameter-free RMSNorm, logvar, z = mu + σ·eps, dropout) → 128 → 768 → 1536.
  In stage 1 this is a stand-in; later the middle LLM replaces it.
- **Decoder**: everything after the middle's 1536 output (AR over the patch's tokens, 5 causal blocks at 1536,
  layer 6 = two 768 channels + attention pool + 2-layer MLP + tied table).

Related: [[build-what-is-asked]].
