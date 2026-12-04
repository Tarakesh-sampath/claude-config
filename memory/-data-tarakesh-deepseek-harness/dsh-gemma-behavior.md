---
name: dsh-gemma-behavior
description: "Observed Gemma-in-dsh behaviors that affect long tasks (unclosed goals, snippet-only answers)"
metadata:
  node_type: memory
  type: project
  originSessionId: 9f4abdec-50bf-4f35-a15b-a9c60bca8259
  modified: 2026-11-16T11:21:39.179Z
---

Observed 2026-11-16 (single runs, not measured rates):
- Gemma calls `create_goal` unprompted and does not close it; `goal-round-driver` then queues rounds (default cap 256). Headless exits 1 when shutdown aborts that round.
- Gemma answers research questions from `web_search` snippets and does not open sources, because tool-web guidance makes fetching optional and each search result ends with "Cite the relevant URLs above…".

**Why:** these drive cost and answer quality in long or research tasks.
**How to apply:** lower `maxGoalRounds` for long-task tests; a global `$DSH_HOME/AGENTS.md` rule to open sources was proposed but not yet approved. Related: [[dsh-evaluation-setup]].
