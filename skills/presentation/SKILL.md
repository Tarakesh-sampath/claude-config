---
name: presentation
description: Tarakesh's preferences for any presentation work — a slide deck plus its Word document. Use for "ppt", "slides", "deck", "presentation", "make it a ppt", "present this", "status deck", "update the slide", and any request that turns findings, plans or project status into slides. File mechanics come from the pptx and docx skills; this skill decides content, structure and design.
---

# presentation — deck for talking, document for details

The deliverable is always a pair:

1. **Deck (.pptx)** — for presenting, not for displaying data. It holds only
   the key points; Tarakesh talks the details from those keys.
2. **Word document (.docx)** — holds every detail. Build it from one Markdown
   source file kept in the project (Markdown → .docx), so both stay in sync.
   Every content slide ends with a small pointer: "Details: <name>.docx".

Local files only. No Artifact, Claude Docs or web page unless he asks.

## Deck size and flow
- **8–9 slides in total.** If content does not fit, move it to the document;
  do not add slides.
- Flow: Title → Our goal (one sentence + one card per group) → status overview
  of all groups → content slides by group → Next steps.
- No section-divider slides when they push the count past 9.

## Content on a slide
- **Plain points, not tables.** Use a table only for measured numbers. Use a
  chart or big-number callouts only for measured numbers.
- **Process and result get equal weight.** Per item: "Work done" in one or two
  short sentences, "Result" in one sentence. On overview slides, one key line
  per item.
- **"Next step" only for active work:** the current step, the branch point,
  and work running in parallel. Closed items get no next step.
- Give context: every group or goal gets a one-sentence purpose. Never show a
  bare code without its name.
- Simple numbering: `chapter.item` (2.1, 2.2). Never `2A.1`.
- Formal wording, no slang. Keep Tarakesh's own terms (for example his
  hierarchy names); use formal words for the rest.
- To explain a mechanism or architecture, draw a small diagram with native
  shapes (input → transform → output), not a data chart.
- Keep it simple: no timelines or extra slide types unless asked.
- Business presentation: status alone is not enough. Add the selling points
  (the value and why it matters) for the main work, labelled "theorised, not
  yet measured" until a measurement exists.

## Status buckets
- **Learning:** we are learning; no build of our own yet.
- **Research:** we are theorising and experimenting; the outcome is open.
- **Failure (outcome):** the method does not solve our problem; stopped.
- **Engineering ready (outcome):** proven and usable as it is, including
  standard methods known world-wide with known pros and cons.
- A failed sub quest does not make the quest a failure; the quest keeps its
  own status.
- Never mark anything Engineering ready on my own reading: list the
  candidates with the basis for each, and let Tarakesh decide.

## Design
- **Light theme only.** No dark slides. Title and closing slides use a soft,
  light background with dark text.
- Arial for titles and body. One accent colour for grouping (pills, icons);
  status colours stay separate and mean status only.
- Context pills under each title (group · chapter). White cards with a soft
  shadow; round status badges; icons in accent circles.
- When he gives a reference deck, take its design principles (layout,
  palette, pills, cards) but keep his content format and information.

## Process
- Generate with pptxgenjs; keep the generator script in
  `/data/tarakesh/.claude_scripts/<project>/`.
- Validate, render every slide, and look at each one before reporting.
- When he pinpoints a slide, change only what he names on it; carry the same
  change through the other slides only where it must stay consistent (for
  example a removed item), and say so.
- Update the Markdown source and rebuild the .docx whenever deck content
  changes, so the pair matches.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
- 2026-11-19: Deck = key points (8–9 slides), Word doc = details; light theme; points not tables; next step only for active work.
- 2026-11-20: Business framing needs selling points; he confirms each Engineering ready.
