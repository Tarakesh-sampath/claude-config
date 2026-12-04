---
name: research
description: Find, read, and assess papers, repositories, methods, and models — a wide scan of options, or a deep teardown of one item (real novelty, load-bearing parts, evidence quality, reproduction path). Use for "read the paper", "find papers on", "is there a method for", "how does X actually work", "does the code match the paper", "is this claim true", "can we reproduce it here". Dataset search: data-work. Repository overview: onboard.
---

# research — scan or teardown

Read the referenced material before acting on it. For large reading, use Haiku
or Sonnet subagents and return short findings. Use primary sources.

## Evidence labels
`[stated]` paper/README/author claim · `[observed]` verified in code, artifact,
test, or run · `[inferred]` derived from evidence · `[unknown]` cannot be
determined · `[external]` from an outside primary source. Never present an
inference as observed. Report conflicts between sources.

## Mode 1 — scan (many items)
- Search papers, official repositories, and model cards.
- Return a fit table: item, what it does, evidence (measured where), licence
  and availability, feasibility on one 96 GB GPU, fit to our goal, risk.
- Recommend max 2–3 items for a deep read. Do not download or run without a
  request.

## Mode 2 — teardown (one item)
Gather first:
- **Repository:** entry points, call chain, config, data formats, environment,
  tests, output contracts. Run the smallest safe check that tests a real claim.
- **Paper:** equations, figures, tables, captions, footnotes, appendices.
  Trace load-bearing borrowed methods to their source.
- **Paper + code:** map each claim to code before judging parity; look for
  different equations, defaults, preprocessing, prompts, filters, seeds,
  datasets, and unreleased assets.

Then use only the phases the question needs:
1. **Frame:** prior problem, core claim, evidence boundary.
2. **Inventory:** data, representation, method, training, evaluation; mark
   each novel, borrowed, standard, or incidental.
3. **Teardown:** load-bearing parts at reimplementation detail — interfaces,
   shapes, math, failure modes, cost. Use the `explain` formats.
4. **Cohesion:** dependencies, one input traced to output, the load-bearing
   wall, the first useful ablation.
5. **Evidence:** metrics, baselines, data separation, seeds, variance, leakage.
6. **Reconstruct:** available vs missing pieces; shortest path to a run;
   remaining path to claimed parity.

Reproducibility grade: **A** rebuildable from released artifacts · **B**
bounded substitution needed · **C** core idea testable, important parts absent
· **D** load-bearing assets unavailable.

## Local reproduction
Check local models, datasets, environments, and the GPU before proposing
downloads or runs. Translate multi-GPU recipes into a single-96-GB plan
(gradient accumulation, LoRA, fewer tokens, a smaller model of the same family)
and say what evidence the smaller run loses. Use `serve-model` for endpoints and
`newenv` for environments. Gated or unreleased weights are blockers.

For layer importance, block expansion, depth upscaling, and CPT/IFT work, check
the scoring function, scored tokens, hooked layer output, and initialization of
added capacity first.

## Output
Lead with the real novelty, the load-bearing wall, the evidence verdict, and
the grade. Name exact files, symbols, equations, figures, and commands. Keep it
in chat unless a report is requested; then write
`/data/tarakesh/re_reports/<slug>.md` using `references/report-schemas.md`.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
