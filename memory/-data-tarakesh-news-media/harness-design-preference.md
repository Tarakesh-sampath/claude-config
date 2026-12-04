---
name: harness-design-preference
description: "News-metrics harness must be a minimal yukta agent loop (Gemma 26B with tools); Claude is the critic, no critic agent"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2d79904b-8417-4124-9446-c637fb87f56b
  modified: 2026-10-22T06:23:42.616Z
---

The extraction harness is an agentic loop written in yukta: a Gemma 26B agent extracts and calls tools that validate and calculate the metrics. Claude critiques the results; do not add a critic agent. The loop does only its job — no extra stages, agents or features.

**Why:** User stopped a broader design (critic agent, gates, registry extras) on 2026-10-22: "the loop will only do what it is supposed to do, nothing more."

**How to apply:** Keep the yukta loop to frame/extract → tool checks → metric tools → output. Decided issues: Claude refines the skill directly; new problems or method choices go to the user first. Do not change run config (limits, temperature) without asking. Related: [[news-db-access]].
