---
name: docs-as-md-not-artifact
description: Documentation = local file (Markdown source; .docx when it goes with a deck); no Artifact or Claude Docs unless asked
metadata:
  node_type: memory
  type: feedback
  originSessionId: 19f3c6b3-e764-4c98-88fc-b8164271027b
  modified: 2026-11-19T14:25:44.124Z
---

When Tarakesh asks for documentation, write a local Markdown file. When the document goes with a presentation, also build a Word .docx from that Markdown: the deck carries the key points, and the .docx carries the details. Do not create an Artifact or a Claude Docs document.

**Why:** On 19 Nov 2026 he rejected a Claude Docs doc ("no need for a artifact just a md file and a ppt later"). He later asked for the details to go into a Word document beside the deck.

**How to apply:** Write the .md in the project or `/data/tarakesh`, convert it to .docx when a deck is involved, and give both paths. Related: [[slides-points-not-tables]].
