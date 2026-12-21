---
type: "IDMC Lesson"
title: "At most about 5 BigQuery readers per mapping on a small shared agent"
description: "Each BigQuery source (reader) takes Java heap in the DTM, and the heap is agent-wide, not settable per task."
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-129"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# At most about 5 BigQuery readers per mapping on a small shared agent

Each BigQuery source (reader) takes Java heap in the DTM, and the heap is agent-wide, not settable per task. With 7–8 readers in one mapping the DTM died with heap / GC-overhead errors; 6 worked once, and at most 5 (the splitter targets 4) was reliable. Select only the columns a pipeline needs, give STRING reader fields a small precision (256; 4000 made the reader allocate huge row buffers), and split big specs into connected components.

# Evidence

OOMs with 7–8 readers; the splits then ran clean[^evidence]

[^evidence]: Field evidence
