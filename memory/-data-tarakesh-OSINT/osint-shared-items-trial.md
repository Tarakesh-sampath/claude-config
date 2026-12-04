---
name: osint-shared-items-trial
description: "State of taking social-media methods into news-media (items 10/5/9/2 adopted, item 3 registry v0, open cross-day problem)"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ec0cd03-56f4-42c2-bdcd-3f97d181f737
  modified: 2026-10-28T05:28:21.171Z
---

/data/tarakesh/OSINT has two repos for one goal (global event monitoring): `news-media` (uv, newsmetrics, Gemma) and
`social-media/MetricsCritique` (pip venv, stats_v2, cuML). On 2026-10-27 the user approved using in news-media:
item 10 (collection effort + window), 5 (stats_v2 trends + FDR alerts), 9 (restatement audit), 2 (bge-m3 cosine in
the event pair scorer). Item 3 (entity keys): build the list from our own text, seeded with the social gazetteer;
the user maintains `data/entities/registry_v0.jsonl` later. Items 6 (encoder/NLI gate) and 15 (cuML) are deferred
until these results set the direction. Item 8 (CAMEO) is dropped: news does not use it.

Parked by the user (resume later, after the cross-day direction): stream tags per EVENT, not per article (political, economic, cyber, terror, + new territory stream from D06); each tagged stream's fields and index are computed for the event (news `ISSUES.md` #8).

"Laya" = the user's name for the System 1 model: a fast trained event-check model that scores (current-day event
bucket, earlier event bucket) pairs from 0 (different) to 1 (same event / follow-up); Gemma is the slow teacher until
Laya exists. User's linking plan (2026-10-28): per current-day bucket, last 5 days of buckets -> hybrid ANN + BM25 ->
rerank -> top 10-20 -> Laya score -> probabilities -> HMM event-world model; link top 1-2. Scorer must be trained on
cross-date candidates.

Core open problem the user named: the day n-1 event bucket is not properly linked to day n, so trend/continuity
metrics are unreliable in both repos. Cross-day scorer needs a human cross-day gold set (news `ISSUES.md` #6), not
yet approved. Nothing is committed; the user commits.

**Why:** keeps the next session from re-deriving the decisions and re-running the trials.
**How to apply:** findings and numbers are in `news-media/docs/shared_methods_from_social.md`; trial scripts in
`/data/tarakesh/.claude_scripts/osint/`. Gemma server: container `sglang_gemma4_26b_a4b` on port 11501 (model
`gemma-4-26b`); the `.env` endpoint 11506 was down. Related: [[no-gkg-entity-keys]]
