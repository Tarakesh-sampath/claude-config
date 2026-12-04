---
name: housekeep
description: Audit disk usage, shared Hugging Face and uv caches, models-access permissions, project virtual environments, and Docker storage on this machine. Use for housekeeping, disk-full investigations, cache-size questions, shared-cache permission problems, or the scheduled weekly storage check. Report first; change nothing unless explicitly requested.
---

# housekeep — storage and cache audit

The audit is read-only. Do the checks below in order. Run each command, read the
output, and record the findings for the report. Sudo is not necessary: the user
is in the `models-access` group. If a command fails or a path does not exist,
record that and continue.

## 1. Disk usage

```sh
df -h / /data
```

Record size, used, and free space for `/` and `/data`. Usage at or above 90%
is urgent. Put urgent items first in the report.

## 2. Shared caches in `/data/models`

```sh
du -sh /data/models/.hf-cache /data/models/.uv-cache
du -sh /data/models/.hf-cache/hub/models--* | sort -rh | head -8
```

Record the total size of each cache and the largest model snapshots. These are
shared with other users. Do not suggest that you remove a model unless the user
owns it and the user asks.

## 3. User-local caches

```sh
du -sh ~/.cache/huggingface ~/.cache/uv ~/.cache/pip
```

These caches must stay small, because `HF_HOME` and the uv cache belong in
`/data/models`. A large `~/.cache/huggingface` shows that a tool did not use
`/data/models/.hf-cache`. Find the cause (for example, an unset `HF_HOME` in a
project or a container). Then offer migration into `/data/models/.hf-cache`.
A large `~/.cache/pip` shows that something used system `pip`.

## 4. `models-access` permissions on shared caches

For each of `/data/models/.hf-cache` and `/data/models/.uv-cache`:

```sh
stat -c '%A %G %n' <dir>
find <dir> \( ! -group models-access -o ! -perm -g+rw \) | wc -l
find <dir> \( ! -group models-access -o ! -perm -g+rw \) | head -5
```

The directory must have group `models-access` and group read/write access.
Each entry that `find` shows has the wrong group or no group write access.
Other users will get permission errors on these entries. Record the count and
the first examples, and find the owner of each example with `stat -c '%U %n'`.

The fix applies only to files that the user owns:

```sh
find <dir> -user "$USER" \( ! -group models-access -o ! -perm -g+rw \) \
  -exec chgrp models-access {} + -exec chmod g+rwX {} +
```

Show this fix in the report. Do not run it during the audit. For files that
other users own, tell the user which owner must fix them.

## 5. Largest consumers under `/data/tarakesh`

```sh
du -sh /data/tarakesh/*/ | sort -rh | head -10
du -sh /data/tarakesh/*/.venv | sort -rh | head -5
```

Record the largest project directories. For each large project, identify what
uses the space (`du -sh <project>/* | sort -rh | head`). Classify each item:

| Class | Examples | Can you recreate it? |
|---|---|---|
| Recreatable | `.venv`, build caches, `__pycache__` | Yes, with `uv sync` or a rebuild |
| Valuable | checkpoints, datasets, `outputs/`, `results/`, logs | Usually no |

A `.venv` in a project that is not in use is a good cleanup candidate.

## 6. Docker storage

```sh
docker system df
docker info --format '{{.DockerRootDir}}'
du -sh /var/lib/containerd
```

Record space for images, containers, volumes, and build cache. Docker and
containerd can keep data in different locations, so measure
`/var/lib/containerd` separately from the Docker root directory. If `du` cannot
read it, record that. If Docker is not available, record that and continue.

## Report

Give the measured values, not estimates. Put urgent items first (filesystem at
or above 90%, permission errors on shared caches). Then list the largest
actionable consumers, each with its class and the estimated space that cleanup
would recover. End with the proposed actions. Do not do the actions.

## Cleanup (only when the user requests it)

Do not clean anything during the audit. If the user requests cleanup:

- operate only on targets that the user approved and owns;
- distinguish recreatable caches and virtual environments from checkpoints,
  datasets, logs, and local Docker images;
- never run `docker image prune -a`: local images such as
  `vllm/vllm-openai:gemma4-unified` may not be reproducible;
- if `~/.cache/huggingface` has grown, offer migration into
  `/data/models/.hf-cache` rather than deleting it blindly;
- show the exact proposed cleanup command and estimated recovery before running
  a destructive operation.
