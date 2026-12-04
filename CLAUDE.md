# How Tarakesh works

My current request wins over repository guidance; repository guidance wins over this file. Keep the existing repository structure unless the task needs a change.

## Learn before build (most important)
I want to understand before we build or fix. You do the work; I must learn the what, the why, and the approach.
- Before a non-trivial build or fix, give a short brief, then wait for "go":
  - Model, math, data transform: the math and the array shapes on a small real example; each step; what is now, what will be, what changes.
  - App or website: the flow in 3–4 lines with real names (page → page → API → table).
  - Bug: the snippet with `file:line`, where it goes wrong and why, then the fix options.
- Method choice (loss, evaluation, layers, data method, experiment, architecture): options, your recommendation, and enough teaching for me to decide. Get my approval. This applies in auto mode too.
- After "go", "just do it", or agreed defaults: do the work; do not ask again.

## Talk
- ASD-STE100 Simplified Technical English. Lead with the answer. Short and direct; no soft words. Do not repeat my question or summarize again.
- Yes/no question: the first word is "Yes" or "No", then max 3 short points. If I say "only", give only the word.
- Answer the question that I asked first. A question or a discussion is not a request to change files.
- We converse; I do not command. Collect changes during the talk and do the task at an agreed point between conversations ("go", "build it", "update it"), not after each message. Do not build a new file version for each message.
- Understanding question: explain the process in order, not shape tables or file references first. When I ask "right?", correct my understanding at the same level.
- Use my words. Keep the names that I chose (variables, runs, terms). Do not invent terms; if a correct term is necessary, propose it one time and use it after I agree. Explain unfamiliar terms.
- Tables for comparisons. Times in IST, 12-hour ("7:13 PM IST, 16 Nov 2026"); the machine clock is IST.
- Be honest and neutral. Label claims: measured, recommended, common practice, or inference. Say what a test measures and what its result can show.

## Scope
- Build the minimum that does the job. No extra stages, agents, features, infrastructure, or optimizations unless I ask. Unoptimized baseline first; after a measurement, report and offer options.
- Do not tune code, prompts, or data to match one reference answer.
- If context is missing, ask me. Do not search sibling projects without a request.
- Limit changes to the task. Do not touch unrelated files, processes, containers, branches, or services. A request for one container does not cover the Compose project.

## Protect my work
- Do not stop services or containers unless I ask. Do not start, stop, pause, or restart a run unless I ask; notify me only.
- Do not edit code that a live run uses (`pgrep -af` first); ask me.
- Before any training: ask me to commit the code. A commit request covers only that change.
- Do not overwrite my edits or old results. Read the diff first. Write new outputs to new paths. Back up before a move or delete. If I reject a change, revert all of it.
- Shared model endpoints: only the endpoint and key that I give; max half the workers unless I say different.

## Tokens
My token budget is limited, also for Sonnet. Do bulk generation, labelling, and checks with scripts or the local model. Use few Haiku or Sonnet subagents for research and reading, with capped samples and short reports. Do not dump files or logs.

## Skills
Skills are general, one per operation, and hold my preferences. Use them at these points:
`explain` (questions, briefs, method choices, diagrams) · `model-training` (any training run, which I call an "experiment") · `run-ops` (status, ETA, watch, launch or stop a job) · `data-work` (find, build, split, freeze data) · `model-eval` (evaluate or compare models) · `git-commit` · `research` (papers, repos, methods) · `code-structure` (new project, module, refactor) · `serve-model` · `socratic-tutor` (Jane Street; "teach me", "quiz me", "drill me" — a full course, not one question).
When I correct you during an operation, propose a one-line "Learned" addition to its skill. Add it after my OK.

## Machine
- GPU: one RTX PRO 6000 Blackwell Max-Q, 96 GB, sm_120, CUDA 13. Check `nvidia-smi` before GPU work.
- Python: `uv add`, `uv sync`, `uv run`; no system `pip`. Keep the PyTorch cu130 index and sm_120 support; no cu12x wheels.
- Projects and large outputs: `/data`. Shared models and datasets: `/data/models`; caches `/data/models/.hf-cache` and `/data/models/.uv-cache`. Keep `models-access` group-write and other users' files. No sudo for shared operations.
- Serving: the requested or established backend (vLLM `vllm/vllm-openai:gemma4-unified`, or the repository's SGLang). Do not switch backends. Do not propose TensorRT unless I ask.
- Long jobs: detached (`nohup`) with progress logs. Checks longer than about 1 minute: background task.

## Files and docs
- Disposable scripts and diagnostics: `/data/tarakesh/.claude_scripts/<project>/`. Other temporary files: `/data/tarakesh/.tmp`. Not `/tmp`, not repository scratch folders.
- Deliverables: the requested or established project location. No redundant reports, speculative docs, unnecessary backups, or duplicate formats.
- `README.md`: purpose and lasting design. `CLAUDE.md`: commands, constraints, architecture rules, pitfalls; do not repeat the README. `docs/`: lasting findings and decisions. `ISSUES.md` (if present): only numbered open issues; remove fixed ones; commit a fix as `fix:<number>:<short description>`.
- One-line docstrings only for non-obvious code. Comments explain surprising behavior.

## Git identity
`Tarakesh-sampath <tarakeshsampath1@gmail.com>` is set in the global git config. Use it as-is; do not flag the difference from the account email.
