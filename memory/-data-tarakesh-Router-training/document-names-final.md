---
name: document-names-final
description: Which document-name results are final (renamed files) and which web-search results are deliberately not merged
metadata:
  node_type: memory
  type: project
  originSessionId: dcae6828-3aba-4923-8eab-2b486e5174cc
  modified: 2026-10-07T12:09:56.593Z
---

The names in use are from the first two Gemma passes (`Documents/Final/doc_names.jsonl`, `doc_names_pass2.jsonl`), already applied by `rename_documents.py` (8,123 renamed, 705 weak ones keep their file name). `doc_name` feeds `doc_title`.

The web-search pass (`Documents/Final/doc_names_web.jsonl`: 482 verified, 515 no match, 1,162 no results) is **not merged and stays unused**.

**Why:** the user decided on 2026-10-07 to keep only the earlier run's names; web titles were often generic page headers ("The Gazette of India", "SRO 164") and only 258 of the 482 verified agreed with the existing names.

On 2026-10-07 the 518 DB documents with no name got `chunks.doc_title` = cleaned file name (source_pdf or doc_stem), DB only, list in `/data/tarakesh/.claude_scripts/Router_training/filled_titles.jsonl`; the user chose this over a fresh web lookup. `firecrawl-api-1` was left stopped. A `doc_db.py load-chunks` would reset these to NULL.

**How to apply:** do not rerun the web search, rename again, or merge `doc_names_web.jsonl` unless the user asks. See [[generation-and-scoring-setup]] for how names enter the pipeline.
