---
name: onboard
description: Understand and explain an unfamiliar repository: its purpose, entry points, real call chain, configuration, data flow, tests, and exact run commands. Use when the user says to read, inspect, analyze, onboard, or give the gist of a repository. Create or rewrite CLAUDE.md only when the user explicitly requests repository guidance.
---

# onboard — repository comprehension

Read the applicable global instructions and existing repository guidance first.
Inspect `git status` without disturbing user changes.

For a small repository, read it directly. For a large repository, split
independent exploration across agents when available: entry points and call
chain; configuration and data formats; environment, tests, and run commands.

Return:

1. what the repository actually does;
2. the core package and its responsibility boundaries;
3. the real input-to-output call chain;
4. the configuration and artifact locations;
5. exact setup, test, and run commands;
6. broken, stale, or surprising findings, clearly marked as observed or
   unverified.

Run the smallest safe check that materially validates the explanation. Do not
install large dependencies, download models, or start expensive jobs merely to
complete an overview.

Do not create documentation by default. When the user asks for `CLAUDE.md`,
write only repository-specific commands, architecture constraints, and gotchas.
Keep durable project explanation in `README.md`; do not duplicate it. Follow
the project and architecture defaults in the `code-structure` skill.
