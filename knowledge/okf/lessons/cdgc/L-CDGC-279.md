---
type: "IDMC Lesson"
title: "Parallel catalog asset reads get throttled and silently drop lineage: retry, slow down, count failures"
description: "Eight parallel threads reading `data360/search/v1/assets/<id>?segments=all` made many reads fail."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-279"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parallel catalog asset reads get throttled and silently drop lineage: retry, slow down, count failures

Eight parallel threads reading `data360/search/v1/assets/<id>?segments=all` made many reads fail. A crawler that skips failed reads lost 60% of the graph without any error (265 edges against 1,190 on a good run), and the end-to-end answer changed from 355 report-reaching assets to none. Retry each read with backoff (0, 2, 5, 10 s), use 4 threads, then re-read the still-failed assets one at a time, record their names, and show the count to the user. Compare the edge count with the last good run before trusting a smaller graph.

# Evidence

Same org, same day: 265 edges with 8 threads and no retry, 1,190 edges with retries and 0 failed reads[^evidence]

[^evidence]: Field evidence
