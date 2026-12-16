---
type: "IDMC Lesson"
title: "More than about five BigQuery readers in one mapping exhaust a small agent's DTM heap"
description: "When consolidating loads into one mapping, keep BigQuery source readers per mapping at about five or fewer on a small agent (six worked once, seven to eight failed with GC-overhead / Java heap errors), or raise the DTM…"
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-057"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# More than about five BigQuery readers in one mapping exhaust a small agent's DTM heap

When consolidating loads into one mapping, keep BigQuery source readers per mapping at about five or fewer on a small agent (six worked once, seven to eight failed with GC-overhead / Java heap errors), or raise the DTM heap ([L-AGENT-056](../agent/L-AGENT-056.md)). Select only the needed columns and give STRING fields a small reader precision (256; 4000 made the reader allocate huge row buffers).

# Evidence

OOM with more than 5 BigQuery readers (2026-09-29)[^evidence]

[^evidence]: Field evidence
