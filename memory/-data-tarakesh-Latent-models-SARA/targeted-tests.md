---
name: targeted-tests
description: "After a change, run only the tests of the changed components, not the full suite; no redundant per-case tests"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e3e98024-e73a-4e10-af5d-7cd68ce44742
  modified: 2026-12-03T04:38:57.559Z
---

Run only the tests that cover the changed components (unit tests of the changed module, plus integration tests only when the change crosses modules). Do not run tests of components the change does not touch. Do not add separate tests for cases another test already checks.

**Why:** Tarakesh said (2026-12-03) the full 3-minute suite after each small fix wastes time, and many individual tests repeat the same behavior.

**How to apply:** pick tests with the change → tests map in the repo's CLAUDE.md; full suite only when Tarakesh asks or before a training run. New tests follow unit vs integration principles: one test per behavior, parametrize instead of near-copies.
