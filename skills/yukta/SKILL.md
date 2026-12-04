---
name: yukta
description: Design, implement, debug, or review workflows and multi-agent processing pipelines built with the local yukta module. Use whenever the user names yukta or wants a Yukta ecosystem involving agents, tools, memory, teams, routing, orchestration, execution context, tracing, or reusable processing stages. Read only the relevant API sections from the bundled complete reference.
---

# Yukta — workflow and agent-system builder

Use Yukta as the orchestration core; do not recreate its agent, tool, memory,
team, or runtime machinery in application scripts.

The full API manual is in `references/complete-reference.md`. Locate its
headings first and read only the sections required by the task. Use
`references/pattern_templates.py` when a concrete pipeline skeleton is useful.

## Start from the real environment

1. Inspect the current project's `pyproject.toml`, existing ecosystem files,
   and installed Yukta source/version.
2. Identify the input, required stages, concurrency, shared state, failure
   policy, human decisions, and final artifact.
3. Reuse existing agents, tools, skills, teams, and configuration before adding
   new ones.
4. Keep consumer-specific prompts, model choices, paths, and thresholds in
   configuration rather than Yukta primitives.

Follow the `code-structure` skill for project layout and the global CLAUDE.md for temporary files.
Adapt any `/tmp` path shown in the retained manual to
`/data/tarakesh/.claude_scripts/<project>/`.

## Choose the smallest orchestration pattern

- **Sequential:** later stages require earlier outputs.
- **Parallel:** tasks are independent and results can be joined.
- **Conditional routing:** input properties select a worker or branch.
- **Flat team:** peers collaborate without a permanent coordinator.
- **Hierarchical team:** a leader assigns bounded work and synthesizes reports.
- **Multi-stage:** plan, execute, validate, and report have separate contracts.
- **Memory-connected:** later runs need explicit persisted context.
- **Hybrid:** use only when the task genuinely combines these needs.

Prefer a direct function or ordinary script when no agent decision is required.
Do not introduce a team merely to parallelize deterministic functions.

## Read the relevant reference sections

- Agents, tools, permissions, memory, chat, or clients: sections 1–4.
- Ecosystem YAML and bootstrap layout: section 5.
- Pipeline selection and examples: sections 6–7.
- Errors, logging, tracing, compilation, and indexing: sections 8–11.
- Recipes and fluent builders: sections 12–13.
- Automatic team design and scoped execution: sections 14–15.
- Signals, run observability, activity tracing, and lifecycle: sections 16–19.

Verify names and signatures against the installed source when the local module
differs from the reference. Do not guess an API from a nearby example.

## Build

- Give each stage a clear input and output contract.
- Put reusable mechanisms in the core package and pipeline configuration under
  `cfg/`; keep launch scripts thin.
- Grant each agent and tool only the permissions required for its task.
- Use explicit timeouts, bounded retries, and terminal failure states.
- Persist only state that a later stage or resumed run actually needs.
- Keep credentials in the environment; never place them in ecosystem YAML,
  prompts, logs, or memory.
- Use execution context for per-agent working directories and environment.
- Add tracing and a run registry when the pipeline is long-running or needs
  post-run diagnosis.

## Verify

Validate the ecosystem before a production run. Test the smallest representative
input first, including one failure path and any routing boundary. Confirm:

- every referenced agent, tool, skill, team, and model resolves;
- permissions allow required actions and deny unintended ones;
- sequential data contracts and parallel result joins are correct;
- retries cannot duplicate irreversible work;
- logs and traces identify the failing stage;
- the final artifact is written to the configured project path.

Report the chosen pattern, dependency order, exact run command, validation
result, artifact paths, and any remaining external requirement.
