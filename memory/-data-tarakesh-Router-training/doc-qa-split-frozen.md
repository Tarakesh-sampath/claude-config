---
name: doc-qa-split-frozen
description: The document-Q&A split (hard / prime / domain + domain chunk groups) was frozen 2026-10-07 in Documents/Sections/split
metadata:
  node_type: memory
  type: project
  originSessionId: bcf872fa-201b-420e-ab98-deca5dd634d4
  modified: 2026-10-07T14:02:30.364Z
---

Frozen 2026-10-07 in `Documents/Sections/split/` (read-only files, `SHA256SUMS`, generating scripts in `scripts/`):
- Filter: `ok=1`, drop `source_gain < 0` (`modality_flip`: `< -0.5`, since its question already contains the answer, so gain ~0).
- Bands are per-task percentiles: hard = closed>=.8, open>=.8, gain>=.5; medium = closed .4-.8; else easy.
- Whole-document allocation by miner x band greedy: hard (800 balanced, floor 5/miner), prime_train/prime_eval (2K hard + 20K medium targets, 10% eval), domain_train/domain_eval (2% eval). Docs over 300 rows stay in domain_train.
- domain_train chunks split by task only: closed_qa 1/3, single_ctx and chain 40/60 of the rest (single vs multi-turn turns 52.7:47.3, user accepted). NTP = every closed_qa chunk.

**Why:** the user said to freeze these ids; do not regenerate or rebalance unless asked.
**How to apply:** build templates from these files. On 2026-10-07 the user closed every open point as "not a problem": the hard set over target, Prime's easy rows, NTP size, and the mislabelled or duplicate documents. Do not re-raise them. Prime is closed-book only, with no context examples (user decision, 2026-10-07).

Added 2026-10-09 (separate, frozen split untouched): `Documents/Sections/split_hard/hard_ids.csv` — from domain_train hard band, task-stratified (floors 2/5, largest remainder), ranked by `hardness` = mean per-task pct of nll_closed/nll_open/source_gain, interleaved by rank: `domain_hard_eval` 1,000 (held out of all domain_train QA rows; chunk text still trained) and `domain_train_hard` 5,000 (closed-book CE replay; also stay in their own format). `data/docqa/` was regenerated with score lists + NTP labels + these two subsets; previous export kept in `data/docqa_v1/`.
