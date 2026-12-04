---
name: mlflow-tracking-endpoint
description: MLflow tracking server URI used for experiment logging on this machine
metadata: 
  node_type: memory
  type: reference
  originSessionId: d5415add-b378-4e18-b8db-74bdb140579d
  modified: 2026-09-23T20:03:14.700Z
---

MLflow tracking server: `http://192.168.200.29:5000`

Set as `mlflow_tracking_uri` in run configs, or via `MLFLOW_TRACKING_URI`. Training runs
should log params, per-step losses, and eval metrics here in addition to the local
`logs/*.log` file.

Verify the server is reachable before assuming a run is being tracked — a silently
unreachable URI makes MLflow calls fail late or hang rather than erroring up front.
