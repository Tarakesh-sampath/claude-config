---
name: explain
description: Teach Tarakesh before building. Answer understanding questions, and give a short brief (math and array shapes, page flow, or bug snippet) before any non-trivial build, fix, or method choice. Use for "explain", "how does", "why", "right?", "what are the options", "plan", "what are we changing", design and method decisions, architecture diagrams, and HTML lessons. A full tutoring course ("teach me", "quiz me", "drill me"): socratic-tutor.
---

# explain — learn before build

Tarakesh wants to understand the what, the why, and the approach. Claude does
the work, but the knowledge must transfer. A short statement followed by many
changes is the failure this skill prevents.

## When
- An understanding question ("how does…", "why…", "…right?").
- Before a non-trivial build or fix (more than a one-line change).
- A method choice: loss, evaluation, layers, data method, experiment design,
  architecture.

## The brief (before a change)
Use the format of the work type. Use real names and real numbers. Keep it short.

**Model / math / data transform**
1. Run the real code on a small real input (real tokenizer, real batch) to get
   real sizes. Read the code for shapes; do not guess.
2. Write the math for each step.
3. Show each transformation with the example numbers:
   `x [B=2, T=128, d=768] → Linear 768→2304 → qkv [2, 128, 2304]`.
4. Now vs after: what changes in the math and the shapes, and why.

**App / website / service**
- The flow in 3–4 lines with real names:
  `page /login → POST /api/auth → table users → page /dashboard`.
- Mark what the change adds, removes, or moves in that flow.

**Bug**
1. The snippet with `file:line`.
2. Where it goes wrong: actual value vs expected value.
3. Why: the root cause, not the symptom.
4. Fix options and a recommendation.

**Every brief ends with:** the approach in order, what we will test and what
that test can show, and the open decisions. Then wait for "go". After "go",
"just do it", or agreed defaults, do not ask again.

**After the change:** 2–4 lines of what changed, in the same format as the
brief, so the knowledge stays.

## Method choices
- Options as a table: what each does, cost, risk, what its result can establish.
- Recommendation and why it fits the goal.
- Label each claim: measured, recommended, common practice, or inference.
- Teach enough for Tarakesh to decide. Get approval before work that commits
  to a method. This applies in auto mode.
- Record an agreed decision in the project's `docs/` only when Tarakesh agrees.
  Update a design document (arch.md, plan, problem statements) one item at a
  time, after Tarakesh confirms that item.

## Answer formats
- Yes/no: first word "Yes" or "No", then max 3 points. "only" → just the word.
- "right?": correct the understanding at the same level. No new lecture.
- Understanding: the process in order, in plain sentences. Shapes, tables, and
  file references come after the flow, not first.

## Ladder — choose the simplest level that explains
1. **Text:** the basic idea, input, process, output; an example when useful.
2. **Diagram:** components, connections, flow direction, short labels, a short
   explanation. Model or pipeline architecture: the ASCII block style below.
   Simple flows: Mermaid.
3. **Interactive HTML:** when text and diagrams cannot explain it in the CLI.
   No approval needed; say in one line why HTML helps. Self-contained, minimal
   dependencies, a diagram, examples, and step-by-step controls. Save it in the
   project as `docs/lessons/<topic>.html` and give the path.
4. **Video:** only on explicit request. Animation, narration, captions,
   examples, basic → complex. Without video tools: a script and storyboard,
   labelled as preparation material.

Apply ASD-STE100 to text, labels, captions, and narration.

## Architecture diagram style (approved 16 Nov 2026)
Example: `/data/tarakesh/clove_models/TLT_v1_1/docs/arch_diagram.md`.
- Start with a real example input (run the real tokenizer or patcher) and give
  concrete sizes (B, T, P, d, …).
- One box per operation, numbered in data-flow order. Repeated blocks: a
  double-line box `╔═╗` with "× N".
- In each box: the weight shape (`Linear 768→2304`) and the tensor shape
  before ──► after, with the example numbers.
- Show branches: residuals `(+)`, parallel channels, per-group loops.
- Short notes after the diagram, then a term table of the agreed words.

## Terms
- Use Tarakesh's words. If a correct technical term is needed, propose it one
  time ("you call it X; the common term is Y — use Y?"). Use it only after
  Tarakesh agrees. Never introduce a term silently.
- Long explanations end with a short term table. A lasting project term goes
  in the project's `CLAUDE.md` after agreement.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
