---
name: data-work
description: Any data work for ML — find and assess datasets, add data to a mix, count tokens, build, clean, relabel, deduplicate, sample, split, freeze, and deliver. Use for "dataset", "corpus", "find a dataset", "is there any online dataset", "add to the mix", "token count", "dedupe", "duplicates", "stratified sample", "class imbalance", "split", "freeze the ids", "gold set", "relabel", "parquet", "v1/v2 of the data".
---

# data-work — what we always check for data

## Find
- Licence (open source) and reputation of the source; how up to date it is.
- Check the local copies first (`/data/models`, `/data/models/.hf-cache`, the
  project `data/`) before a download.
- If another team has a gold set, compare against it.
- Report a fit table: source, licence, rows, tokens, language, date, fit, risk.
  Download only after Tarakesh picks.

## Build
- Token count per source and per group before mixing; mean and p99 length.
- Duplicates: exact hash first, then near-duplicates. Decide per goal whether
  duplicates matter — an architecture test can accept them; Q&A, math, and
  eval data cannot. Check duplicates across splits after the split.
- Stratified sample: check the per-class counts after each sample; report
  class imbalance.
- Relabel with the local LLM in batches; verify against the old labels;
  spot-check a capped sample.
- Hand-check 10–15 random rows; show them to Tarakesh before the full run.
- Malformed rows: fix with logged, deterministic rules; run a small test again.
- Generated Q&A: answers stand alone (no "according to the text"); no question
  needs hidden context.
- Use an order (hardest first, oldest first) only when Tarakesh asks for one.
- Never invent missing answers, labels, citations, or metadata.

## Split and freeze
- Choose a split unit that prevents leakage (document, source, time, entity),
  not single rows.
- Freeze the IDs first; build the files from the frozen IDs.
- Keep eval items out of training; check after the split.
- Version the data (v1, v2, v3) and write what changed.
- Back up the current dataset before a change; old content goes to
  `old_version/`.

## Pipeline
Stages that rerun independently: ingest (with provenance) → repair →
normalize → validate → dedup → label → split → emit. Keep source inputs
immutable and separate from generated stages. Conservation check:
`input = emitted + rejected + merged_duplicates`.

## Deliver
- Format: JSONL for records that Tarakesh reads or labels; parquet with a
  loader for large training data.
- Before a large run: the budget (tokens, LLM calls, time) and the plan.
- Report: usable for its purpose or not; counts (source, output, rejected,
  duplicates, per split, per class); leakage result; path; rerun command.
  Machine-readable stats beside the data; no prose report unless asked.
- Ask before deleting anything.

## Mistakes not to repeat
- Claimed a stratified sample, but class counts stayed uneven → check the
  per-class counts after each sample.
- Used token counts for a word-length filter → use the unit Tarakesh names.
- Generated answers cited the source ("according to") → answers stand alone.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
