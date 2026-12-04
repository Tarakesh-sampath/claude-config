---
name: model-eval
description: Evaluate one model or compare models, checkpoints, runs, or variants with Tarakesh's usual checklist. Use for "eval", "bench", "score", "judge", "KL divergence", "compare with the base", "loss curves", "is it improving", "A vs B", "rollouts", "temperature", "latency", "TTFT", "throughput", and any judgement of a trained model.
---

# model-eval — what Tarakesh checks in a model

Before an eval, say what each test measures and what its result can and cannot
show. A new eval method is a method choice: brief it with `explain` first.

## Checklist

| Group | Check |
|---|---|
| Quality | score vs the base model on the same benchmark; spread (min, max, p99) |
| Judge | validity and calibration on labelled answers before scoring; continuous 0–1 scale unless told |
| Drift from base | KL vs base, both directions, per task set |
| Curves | loss curves across runs; train vs eval gap; eval trend over checkpoints; step-0 eval as the start point |
| Speed and cost | latency, TTFT, throughput (tokens/s), memory |
| Fair comparison | the same protocol, prompts, data slice, and token budget for every candidate, the base included; the full variant grid vs the baseline; leakage from training data |
| Sampling | sampled rollouts at more than one temperature (for example 2 rollouts × 4 temperatures), not greedy only — unless the benchmark is log-likelihood scored |
| Inspection | samples for Tarakesh to hand-read; the generation and judge prompts |

## How
- Two passes: save the model responses to JSON; judge them in a second pass.
- Use the repository's eval scripts when they exist. Serve with `serve-model`.
- Run benchmarks only when Tarakesh asks. In some projects another person owns
  the benchmarks — check the project memory.
- Long evals: `run-ops` for status and ETA.

## Report
- Numbers first: one table, candidates as columns, metrics as rows, base
  model included.
- Then what each test holds: items, instructions, judge prompt.
- Mark any comparison that is not controlled.
- No soft words. State the verdict plainly. Label measured vs inference.

## Mistakes not to repeat
- Ran greedy only when sampled rollouts were asked → several temperatures.
- Restricted the judge to four bins → any value from 0 to 1.
- Skipped the step-0 eval → eval before training, logged to MLflow.
- Ran the judge when the generator was meant → confirm the component first.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
