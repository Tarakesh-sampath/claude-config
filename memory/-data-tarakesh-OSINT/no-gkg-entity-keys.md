---
name: no-gkg-entity-keys
description: "News-media entity/keyword keys must come from our own text extraction and a maintained list, never from GDELT GKG"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8ec0cd03-56f4-42c2-bdcd-3f97d181f737
  modified: 2026-10-27T08:54:50.912Z
---

Do not take entity keys (persons, orgs, places, keywords) for news-media from GDELT GKG (`raw.gdelt_gkg`, `gkg.*` in OpenSearch). Keys must be extracted from the article text by our own pipeline and matched against a keyword/entity list that the project maintains.

**Why:** user decision 2026-10-27, after a trial showed GKG keys helped cross-day event linking (AUC 0.83 -> 0.87 over bge-m3 cosine); the user wants control of the key source, not a dependency on GKG.

**How to apply:** when proposing or testing entity keys (item 3 of the social->news sharing list), use text extraction (gazetteer match, local NER as candidate generator, or LLM) plus a curated registry; treat the GKG-based trial result as not transferable until re-tested with text-extracted keys. Related: [[osint-shared-items-trial]]
