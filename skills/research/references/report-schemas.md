# Report schemas

Field-by-field tables for a full reverse-engineering report. Load when producing
one; a focused teardown doesn't need this file.

## Phase 2 — component inventory

One row per component, grouped by layer.

| Field | Meaning |
|---|---|
| Name | Component, module, method, dataset, process, or interface |
| Role | The job it performs in the whole |
| Layer | data / representation / method / training or execution / eval / deployment |
| Type | novel / borrowed / standard / incidental |
| Origin | Specific source, file, symbol, or prior work |
| Evidence | `[stated]` `[observed]` `[inferred]` `[unknown]` `[external]` |
| Substitutable? | Alternative, and expected cost of substituting it |
| Criticality | load-bearing / supporting / optional / cosmetic |

Close with: which one or two layers hold the actual innovation.

## Phase 3 — per-component teardown

For each load-bearing or novel component:

- **Mechanism** — internal operation at reimplementation detail.
- **In/out** — shapes, dtypes, formats, units, ranges, invariants.
- **Rationale** — why this rather than the obvious alternative.
- **Preconditions** — what must be true for it to work.
- **Failure modes** — hard failure, graceful degradation, silent misbehaviour.
- **Cost** — compute, VRAM, storage, latency, data, labour, money.
- **Evidence** — equation, figure, table, `file.py:symbol`, test, or run output.
- **Confidence** — high/medium/low + what would resolve the doubt.

## Paper ↔ code map

| Paper claim or component | Implementation location | Status | Notes |
|---|---|---|---|
| Claim, equation, algorithm, data step, experiment | `file.py:symbol`, config key, script, or **absent** | verified / partial / divergent / missing / unknown | Exact discrepancy and its consequence |

Status meanings: **verified** implementation and evidence match · **partial** only
part of the claim is represented · **divergent** implementation materially differs
· **missing** no corresponding artifact found · **unknown** access insufficient to
decide.

Hunt specifically for: equations that differ from code; undocumented pre/post-
processing; defaults differing from reported experiments; omitted training or eval
paths; unreleased data, checkpoints, prompts, seeds, filters; improvements added
after publication; dead or never-exercised code paths; results not regenerable
from the release.

Traceability sets worth building when several artifacts are supplied: claims →
equations/figures/tables; methods → files/classes/configs; experiments →
scripts/datasets/checkpoints/seeds; results → the exact command that regenerates
them; missing evidence → consequence for confidence.

## Phase 6a — starting resource inventory

- **Data** — sources, sizes, formats, licences, collection process, access difficulty.
- **Compute** — hardware class, count, VRAM, wall-clock, cost. Then the local
  verdict: fits in 96 GB as-is / needs accumulation, FSDP-on-one, LoRA, or a
  smaller sibling model / infeasible here.
- **Prior work** — papers, methods, checkpoints, libraries, datasets, **versions**.
- **Knowledge** — concepts and engineering skills assumed.
- **People** — team size, specialist roles, annotation and ops effort.
- **Access-gated** — proprietary, licensed, private, rate-limited, region-locked.
- **Operational** — accounts, credentials, services, storage, network, safety review.

Flag the real barriers, not the obvious technical ones.

## Phase 6b (forward) — milestones in dependency order

| Field | Content |
|---|---|
| Objective | What exists after this step that didn't before |
| Actions | Concrete implementation or research work |
| Inputs | Required artifacts and prerequisites |
| Deliverables | Files, models, services, datasets, decisions produced |
| Verification | Independently checkable success criterion |
| Effort | Rough time, people, compute, cost |
| Risk | Likely failure and the fallback |
| Decisions | Alternatives, tradeoffs, expected consequences |

Note where the real development order likely differed from the published
narrative — papers optimise exposition, reconstruction optimises build order.

## Phase 6b (gap-closing) — for a repo or half-finished implementation

**What is present** — inventory only what was inspected or successfully run,
split into: complete and working / present but unverified / stubbed or incomplete
/ expected but absent.

**What is missing**

| Missing item | Why needed | Why absent | Recovery | Effort | Severity |
|---|---|---|---|---|---|
| Asset, code path, config, data, weight, service, knowledge | Functional role | unpublished / gitignored / licensed / too large / link rot / deliberate / unknown | obtain, recreate, substitute, or bypass | estimate | blocker / degrading / cosmetic |

**Environment and rot** — dependency and runtime version constraints; deprecated
or removed APIs; platform and hardware assumptions (CUDA arch, wheel availability
— see the sm_120 rule in SKILL.md); stale containers and lockfiles; broken data
and model links; unpinned transitive deps; implicit env vars and external
services; nondeterminism and seed handling.

**Documentation divergence** — what the code does that the docs omit; what the
docs promise that the code lacks; commands that don't work as written; defaults
that change behaviour; experimental settings unavailable from the release.

**Execution ladder** — (1) shortest path to a first successful end-to-end run;
(2) every remaining gap between that run and the published result.

## Phase 6c — critical path

The minimum viable reproduction that tests the core claim; what can be deferred,
stubbed, simulated, substituted, or bought; where modern tooling makes it cheaper
than the original; the fastest falsification experiment; and the point after which
more work buys sharply less evidence.

## Operating principles

1. Decompose before judging.
2. Every component has a reason — ask what breaks if it's removed.
3. Separate essential from incidental (load-bearing / supporting / convenience /
   legacy / taste).
4. Keep claims, observations, and inference in different buckets.
5. Name unknowns — missing hyperparameters, undisclosed data, inaccessible
   weights, ambiguous equations, dead links are **findings**, not gaps in effort.
6. Reconstruct honestly — the path must be executable and explicit about what's
   inaccessible.
7. Follow dependencies, not narrative order.
8. Spend depth where novelty lives; one line on standard components.
9. Verify before asserting — inspected code and a successful run beat the README.
10. Stop recursion at standard practice — one level into an unfamiliar
    load-bearing sub-artifact, not indefinitely.
