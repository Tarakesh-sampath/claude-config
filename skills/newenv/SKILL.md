---
name: newenv
description: Bootstrap or repair a uv-managed Python environment for an ML project on this CUDA 13/sm_120 machine. Use when the user asks to create a project environment, add PyTorch, repair uv sync, or diagnose a CUDA/PyTorch compatibility failure. Preserve an existing pyproject and lockfile; verify the installed runtime instead of assuming a version.
---

# newenv — uv environment bootstrap

Inspect `pyproject.toml`, `uv.lock`, and `.python-version` before changing
anything. Preserve existing dependency groups and indexes.

For a new Python project:

```sh
uv init --python 3.12
uv add torch
uv sync
```

PyTorch must resolve from an explicit cu130 index. Reuse the current
`[tool.uv.sources]` and `[[tool.uv.index]]` pattern from
`/data/tarakesh/Router_training/pyproject.toml`; do not copy an old torch
version pin merely because another repository uses it.

After syncing, verify the actual environment:

```sh
uv run python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available()); print(torch.cuda.get_device_capability() if torch.cuda.is_available() else None)"
```

Report the resolved torch version, CUDA runtime, and device capability. Add
optional CUDA extensions only when the project needs them and a compatible
sm_120/CUDA 13 build exists. Never fall back silently to a cu12x wheel.

Use `HF_HOME=/data/models/.hf-cache` for model downloads. Mention `HF_TOKEN`
when authentication or rate limits require it, but never print or write a token
without an explicit request.
