---
name: code-structure
description: Project layout, architecture rules, and code style for Tarakesh's repositories. Use when creating a new project, package, or module, adding a model variant, reorganizing or refactoring a package, moving responsibilities between modules, or retiring abstractions.
---

# code-structure

## New project layout — create only the folders that are needed
- `cfg/`: YAML run and experiment configuration.
- `<package>/` or `src/<package>/`: reusable code.
- `scripts/`: thin launchers, converters, maintenance tools.
- `data/`: datasets and dataset-building assets (JSONL records; parquet for
  large training data).
- `tests/`: behavior and architecture tests.
- `docs/`: lasting findings and decisions; `docs/lessons/` for HTML lessons.
- `logs/`: runtime logs.
- `outputs/`, `results/`, `plot/`, or `checkpoints/`: generated artifacts —
  follow the repository's naming.
Keep logs and generated results outside the package.

## Architecture — reusable mechanism vs project policy
1. Reusable units take explicit inputs, not application-wide configuration.
2. The runtime layer supplies configuration and shared assembly, training,
   data loading, checkpointing, generation, and export.
3. The consumer owns topology, architecture values, datasets, run
   configuration, and entry points.
- The core never imports consumer code or silently chooses consumer policy.
- Entry points are thin: load config, construct the consumer, call the core.
- Model logic, losses, data processing, and training live in the reusable
  package. Experiment values live in config.
- Add an abstraction only for a real need. One implementation → direct code.

## Variants
Competing variants (codec A vs B, AR vs NAR decoder) get their own files:
model, data shaping, training loop, config, launcher. Share only what is truly
common and unchanged. No mode flag that selects variant behavior inside one
file — such flags collect dead branches, and one variant silently changes the
other.

## Names and style
- Keep the names Tarakesh chose. If a file on disk uses another name, keep
  Tarakesh's name and report the conflict.
- One-line docstrings for non-obvious modules or functions. No Args/Returns/
  Raises boilerplate, usage examples, or section banners. Comments explain
  surprising behavior.

## Refactor procedure
1. **Target:** what the core owns; what stays consumer policy; who owns
   config, topology, data, training, inference, persistence; allowed
   dependency directions; public imports; abstractions to keep or retire.
2. **Brief** with `explain`: the present → target ownership map with real
   modules and one consumer flow from config to output. Wait for "go".
3. **Order:** contracts and config → core units → runtime assembly → one real
   consumer → boundary tests → other consumers → removal of old paths → docs.
4. **Implement in scope:** no shims, registries, flags, or placeholder modules
   without a real consumer. Do not leave two competing paths. Delete old
   modules only when Tarakesh authorized it and tests show the new path works.
5. **Verify:** focused tests, then the full suite. Boundary tests for import
   direction and ownership. One real consumer end to end; for models also
   state-dict keys, save/load, parity, gradients. Search for stale imports,
   names, config fields, and docs. Report the actual test counts.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
