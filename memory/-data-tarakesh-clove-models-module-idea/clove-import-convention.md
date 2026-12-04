---
name: clove-import-convention
description: clove imports come from the package that names the operation (from clove.nn.norm import RMSNorm, from clove.embed import PatchEmbed) — no ancestor re-exports
metadata:
  type: project
---

Decided 2026-09-08 for `/data/tarakesh/clove` (tier 1 of the clove stack): the **package that names the
operation owns its symbols**. Canonical imports are `from clove.nn.norm import RMSNorm`, `from clove.nn.ffn
import SwiGLU`, `from clove.nn.attention import GroupedQueryAttention`, `from clove.nn.rope import
RotaryEmbedding`, `from clove.nn.masking import build_causal_mask`, `from clove.nn.ops import
scatter_image_tokens`. No re-export at `clove/nn/__init__.py`, none at `clove/__init__.py`
(which today is `__all__ = ["__version__"]` and stays that way).

**Why:** clove's CLAUDE.md rule 4 ("`__init__.py` is the API") currently re-exports every public
symbol twice and calls that "the standing cost of this layout". This decision removes the
duplication instead of adding a third layer of it — a moved file then breaks one import loudly
rather than resolving through a stale re-export. Rule 4 needs rewording: the *owning* package's
`__init__.py` is the API, not every ancestor's.

The owner is the package that **names the operation**, not the deepest directory. `clove.embed`
owns `PatchEmbed` (`from clove.embed import PatchEmbed`) — `patch/` is a package only because it
hit rule 6's promote-at-2-members threshold, and promotion for size does not transfer ownership.
Same logic makes `clove.nn.norm` the owner of `RMSNorm` over `rms.py`. `clove.embed` is the only
two-deep case in the tree today.

**How to apply:** never suggest `import clove; clove.RMSNorm` or `from clove.nn import RMSNorm`.
Consumers trade one flat 11-name import (`Ocr-Vlm-v2/model/modeling_layout.py:36-47`) for ~6
subpackage imports — that cost is accepted.

Context in [[clove-three-tier-plan]].
