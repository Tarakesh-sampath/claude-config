---
name: dsh-evaluation-setup
description: "DeepSeek Harness evaluation project — goal (data-heavy agent work with Gemma), container stack layout, and decisions made so far"
metadata:
  node_type: memory
  type: project
  originSessionId: 9f4abdec-50bf-4f35-a15b-a9c60bca8259
  modified: 2026-11-16T11:21:35.377Z
---

Since 2026-11-16 the user evaluates DeepSeek Harness (`dsh`, upstream checkout at /data/tarakesh/deepseek-harness/deepseek-harness, unmodified) for data-heavy work: reference validation against online sources, dataset synthesis, full-corpus passes, dependency-guided (DAG) reading, document ingestion (chunking, OCR).

Model: gemma-4-26b-a4b-it on SGLang at 10.10.180.241:30004 (128K context, accepts images). Not 10.10.180.214.

Layout under /data/tarakesh/deepseek-harness/: `harness-stack/` (compose: dsh-harness container on internal network, mitmproxy egress logger, DNS watcher, `traffic_report.py`), `web-stack/` (SearXNG + self-hosted Firecrawl behind nginx rate limits), `plugins/web-search-searxng/`, `tools/firecrawl-mcp/` (allowlist proxy: scrape + map only), `cfg/gemma.patch.yml`, `workspace/`.

**Why:** user explicitly wanted nothing installed on the host (host Node 24/build removed) and wants to see any egress beyond model, SearXNG, Firecrawl.
**How to apply:** run harness work only in the container; check `traffic_report.py` after runs; web UI is published on 10.10.180.48:3080 (token changes on restart). Related: [[dsh-gemma-behavior]].
