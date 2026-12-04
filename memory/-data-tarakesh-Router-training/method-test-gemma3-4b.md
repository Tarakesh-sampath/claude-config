---
name: method-test-gemma3-4b
description: "Decided 2026-11-26 - prove which AFT loss variant works on Gemma-3-4B-it (dense, same mix) before applying to Gemma 4; 6 arms; FP8 QAT is the standard for all runs"
metadata:
  node_type: memory
  type: project
  originSessionId: e333e8de-193f-4e75-a1b6-43f39bece62a
  modified: 2026-11-26T09:37:00.511Z
---

Decided 2026-11-26. Gemma 4 knows too much for benchmarks to show learning or loss, so the method is tested on
**google/gemma-3-4b-it** (user accepts the gated license), same domain mix (ntp chat-wrapped + qa + prime + hard + abbrev),
same fixed sample for every arm, then the winner is applied to Gemma 4.

Standard from now on: **FP8 QAT-aware training for every run.**

Arms: FT-1 CE QA only; FT-2 CE QA + NTP; AFT-1 focal g2 + DFT; AFT-2 attention x focal g2 + DFT;
AFT-3 attention x focal g2, no loss on other tokens, divided by contributing tokens; AFT-4 focal g2, no other, same norm.

Goal (user's words, keep in view): learn domain terms/knowledge so it generalizes without collapsing onto one
over-peaked answer, and keep earlier abilities. Eval: judged domain QA, sampled answers (agreement), general benchmarks
vs base, KL drift on general text, token distribution.

**Why:** user is time-limited; ~2 days estimated. Related: [[ntp-format-it-model]], [[domain-only-run-plan]].
