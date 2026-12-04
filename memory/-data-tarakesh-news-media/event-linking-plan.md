---
name: event-linking-plan
description: User decisions (2026-10-23) for grouping same-event mentions within a day and linking events across days
metadata:
  node_type: memory
  type: project
  originSessionId: 2d79904b-8417-4124-9446-c637fb87f56b
  modified: 2026-10-23T11:50:00.657Z
---

Next exploration after metric extraction 2.2 (pushed to private repo Tarakesh-sampath/news-entity-extract):
(1) within one day, group all mentions of the same event; (2) link the same event across days. GDELT event IDs
are NOT used (user: "assuming we dont care about the gdelt id").

Decisions so far:
- Signals: A exact/near duplicates, B embedding similarity, C event signature (type, place, actors, date,
  numbers). Importance C > B > A (user); execution order A -> B -> C (A cheap dedup, B candidate pairs, C on candidates).
- Same-event score from a learned feature-based model ("conditional decision model", e.g. gradient-boosted trees
  or logistic regression), not an LLM at run time. Needs labelled pairs; LLM may label once offline as teacher.
  User also mentioned "laya" — meaning not yet clarified.
- Metric per event group: confidence = directness (attribution + certainty fields); only the top 2 articles of a
  group feed the metric (user, 2026-10-23). Proposed defaults awaiting confirmation: small source-only call on all
  members, tie-break by later publication then longer text, per-field value from the higher-ranked article that
  reports it, counts from the later report.

- 5 stages (user, 2026-10-23): 1 exact/near-duplicate filter (hash, SimHash, MinHash); 2 event extraction (who,
  what, where, when, type, identifiers; one document can give several event records); 3 candidate retrieval
  (time + geography + entities + vectors + BM25, ParadeDB possible); 4 same-event verification (pairwise
  classification, consistency checks, confidence); 5 persistent clusters (stable event ID, reports, timeline).
  Within a day: expanding vector clusters (seed-and-expand with signature gate, end-of-day consolidation).
- Agentic harness wanted: agents (adjudicator, curator, labeller, auditor) do the manual validation; user
  monitors from the top with an escalation queue. Ladder: code rules -> feature scorer -> Laya System-1 model
  (convaiinnovations/laya, multilingual mmBERT checkpoint; must be fine-tuned + calibrated) -> Gemma agent -> user.
- System-1 input: an "event card" (signature + event summary + key-points paragraph), kept under 8k tokens;
  check on a sample that decisions hold with full texts (8,192). Long model vllm-sr/mmbert-32k-yarn only
  optional (base MLM encoder, needs fine-tuning). User handles GPU memory.
- The coreference gold / training set is built by us (Claude drafts, user checks), split by event.

- LLM only at necessary points (user, 2026-10-23); no Laya model yet, so Gemma does all 4: (1) unclear-band
  same-event decision, (2) cross-day / large-event join check, (3) event card (extraction + summary) once an event
  has 2 articles, (5) end-of-day large-event split check (reasoning, curator agent). (4) templates = code rule
  (ticker/company in title differs -> different event). Decisions (1, 2) move to Laya later.
- Phase A replay (21-22 Oct, 82,415 articles, no LLM): mechanism works, 25 s/hour; chaining into giant events
  (template stock notes, one situation with several events); fixes planned: seed comparison, template rule,
  stricter threshold. Plan: smoke run with LLM + metrics on the same 2 days, compare, then a full week.

Open: definition of "same event" vs "update" vs "follow-up" (typed cross-day links); a coreference gold set
(one day, e.g. terror bucket ~4.6k articles; drafted by Claude, checked by user; pair P/R and B³).

**Why:** a full day is ~42,600 articles; per-article extraction (23 s, 8 parallel) would need ~34 h, so grouping
must come before extraction. **How to apply:** design the event pipeline around these decisions; ask the user
before changing any of them. See [[harness-design-preference]].
