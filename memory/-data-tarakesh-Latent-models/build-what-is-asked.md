---
name: build-what-is-asked
description: "SARA design work — build the user's architecture as described; papers (CALM, H-Net) give ideas only; suggest alternatives only when asked"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3a93d993-24b7-4ad4-a467-6fd903437470
  modified: 2026-12-01T11:08:37.561Z
---

Build the architecture Tarakesh describes. Do not reshape it toward the CALM paper (or any paper), do not add
"mirror" parts, channel maps, position schemes or other components he did not ask for. Suggest alternatives only
when he asks. When a needed detail is missing, ask a neutral question with no recommendation.

**Why:** On 2026-12-01 I added unrequested decoder parts (two channel maps on the token input, sinusoid position
instead of RoPE, an exact encoder mirror) and kept recommending CALM's design; he said "aid to my request and create
what I want and only suggest when I ask".

**How to apply:** Use his component names (see [[sara-naming]]). Before building, list only his confirmed parts;
for a gap, ask "how should X work?" without proposing an answer unless he asks for options.
