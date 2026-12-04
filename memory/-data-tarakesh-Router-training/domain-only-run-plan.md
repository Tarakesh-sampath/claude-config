---
name: domain-only-run-plan
description: Planned run after the QAT stage 2: tune on domain data only (no general half) plus a stabiliser, to prove abilities are preserved; recorded in docs/aft_next_runs.md
metadata:
  type: project
---

User plan (2026-11-19): the run after the current QAT stage 2 (`stage_2_v4_qat`) uses domain data only, no general/replay
half, so preservation of existing abilities can be proven with "something to stabilise it" (stabiliser not chosen; candidates
in the doc: router bias, layer-wise router KL, ESFT-style expert selection, rank dropout, fp32 adapter).

**Why:** with a 50% general half the run cannot show if the method or the replay preserved the abilities.
**How to apply:** full note with evidence, candidates and open points is the last section of `docs/aft_next_runs.md`
("Domain-only run"). Ask the user for the open points before configuring (method-choice rule). A domain-only run without a
stabiliser is the missing control. Related: [[aft-next-runs]], [[router-kl-stage-layerwise]].
