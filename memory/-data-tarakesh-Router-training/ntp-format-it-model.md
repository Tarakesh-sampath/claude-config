---
name: ntp-format-it-model
description: "User rule: NTP always uses the model's own chat template when one exists (BOS + raw text is off-distribution for Gemma IT: CE 7.75 vs 2.03 in a model turn)"
metadata:
  node_type: memory
  type: project
  originSessionId: e333e8de-193f-4e75-a1b6-43f39bece62a
  modified: 2026-11-25T13:20:51.774Z
---

Measured 2026-11-25 on 16 real `domain_train_ntp` rows (script `.claude_scripts/Router_training/ntp_format_check.py`):
instruction-tuned gemma-4-26B-A4B-it, BOS + raw text (our `mixture.encode` ntp format): mean CE 7.75 (ppl 2,321), ~7.7 at
every position; same text as the model turn of a chat ("Write out the following official document text."): CE 2.03 (ppl 7.6),
falling to 1.86 after 512 tokens. Pretrained base gemma-4-26B-A4B: 1.23 raw, 1.24 chat. So the text is easy; the IT model is
lost outside its chat format.

**Why:** explains why ntp dominated the gradient (needed loss_scale 0.1) and affects every run with ntp so far (AFT_1,
stage_2_v4_qat, stage_2_v5_domain_aft). The PIT paper (arXiv 2402.12847) used raw text with BOS, on Llama-2 (base/chat not stated).

**How to apply (user rule, 2026-11-26):** whenever we do NTP, first use the model's own chat template if it has one
(`ntp_prompt` per source in mix.yaml; one-line user prompt, text as the model turn, scored on the text). Implemented in
commit b7ec0ae; first used by stage_2_v5_domain_priority (no loss_scale needed: ntp CE ~2.0). Related: [[stage-pipeline]], [[domain-only-run-plan]].
