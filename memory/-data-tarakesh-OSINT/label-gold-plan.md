---
name: label-gold-plan
description: "Classifier-label gold (news-media): 20k stratified sample, Gemma verify, fan-out Claude review, Laya path cascade"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ec0cd03-56f4-42c2-bdcd-3f97d181f737
  modified: 2026-10-29T05:40:11.739Z
---

User decisions 2026-10-28 for the taxonomy-label gold set (news-media, `cfg/label_gold.yaml`, `data/labels/`):

- Sample: max 20k articles, stratified domain x confidence band, includes rejected (<0.8) and D00 articles.
- Gemma VERIFIES the classifier label (taxonomy names as meaning), not blind labelling.
- Claude reviews instead of the user: fan-out agents over all Gemma-changed rows + 1,000 agreed rows.
- Laya classifier = path cascade: domain (10) -> topic (<=7) -> category (<=6) -> sub-topic (<=6), because Laya's
  choice budget (192-256 tokens, server max 100 options) fails above ~20 options. The user first wanted 4 flat parallel calls.
- Gemma server (port 11501, shared) concurrency: the user changed it several times (32 -> 8 -> 16 -> 8 -> 32 -> 8)
  and settled on 8 workers; do not raise it without asking.

- 2026-10-29: reviewers = Sonnet agents on title + lead (600 chars, same text as the event pipeline; user rule).
  Scope policy: ordinary_crime, business_market, local_admin -> D00; accident_disaster kept as reviewed.
  Unreviewed agreed D01-D09 rows were reviewed too (chunks 076-083).

- 2026-11-03: user asked for the train set stratified on the CORRECTED labels. `data/labels/laya_v1` is only a D00
  downsample (in-scope at natural counts, D00 capped at 1,400, 35 per classifier stratum); NOT stratified by corrected
  domain/topic. True stratification (cap N per domain, round robin by sub-topic) awaits the user's N. v0 kept.
- 2026-11-03 round 2 (user): >= 1000 rows per domain over all splits (floor 800), only days before 10-10 walking back
  from 10-09; an orca (`scripts/label_orca.py`, `cfg/label_gold_r2.yaml`) selects only classifier D01-D09 strata of
  domains below target, Gemma batches of 500, Sonnet review chunks of 100 in parallel, only Gemma-D01..D09 rows reviewed
  (+5% control); must support pause / resume / stop. Gemma workers for the orca: user set 16 (2026-11-03; 32 gave
  only +15% speed). News DB host moved to 10.10.180.241 (`.env`).
- 2026-11-03 round 2 complete (all D01-D09 >= 1000, exact dedupe only: user accepts). Laya v2 (user): 1000 rows per
  domain incl. D00, split 800/100/100 BY ROWS (not by days, user rule), stratified by sub-topic (D00 by classifier
  stratum) -> `data/labels/laya_v2`, `scripts/build_laya_balanced.py`.
- 2026-11-03 Laya v3 (user): title + 4000 chars, laya-multilingual, laya-train defaults (RLCD, 4 ep, eff. batch 64),
  run from the Laya repo via PYTHONPATH in the news-media env; checkpoint `checkpoints/laya_tax_v3` (val acc 0.40 ->
  0.85, choice temperature on the 5.0 clamp). Logged to MLflow 192.168.200.29:5000 exp `laya-taxonomy` (user wants
  MLflow logging for runs). Laya repo pulled to 0565524a after the run.
- 2026-11-04 round 3 (user): Laya (laya_tax_v3) labels an unused classifier pool (72k), Gemma (server port 11507,
  model gemma-4-26b-lite60) checks, accept when full labels agree (most-confident-first order: 80% -> 22% accepted).
  `data/labels/laya_v4` = train 17,827 (1800/domain, D06 1627) + v3 val/test unchanged. Not trained yet.

**Why:** classifier (A0r) puts off-topic news in D01-D09 with high confidence; its own dev/test labels have the same errors.
**How to apply:** v2 splits by rows (user, 2026-11-03), v0/v1 split by day; D00 is one class in scoring. See [[osint-shared-items-trial]].
