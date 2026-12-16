---
type: "IDMC Lesson"
title: "BigQuery full pushdown could not be enabled over REST"
description: "`POST /api/v2/mttask/<id>` with `sessionProperties {\"Pushdown Optimization\":\"Full\"}` persists, but pushdown does not happen, and `optimizationPlan` accepts any string, unvalidated."
tags: ["cdi", "wall", "OPT_63367"]
x-idmc-id: "L-CDI-042"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
status: "deprecated"
superseded_by: "/lessons/cdi/L-CDI-202.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BigQuery full pushdown could not be enabled over REST

`POST /api/v2/mttask/<id>` with `sessionProperties {"Pushdown Optimization":"Full"}` persists, but pushdown does not happen, and `optimizationPlan` accepts any string, unvalidated. Capture the UI's save request once (an XHR log) to learn the real property name and value. Until then, heavy warehouse logic runs as query sources. Setting the temporary-view property and `enableCrossSchemaPushdown` as well, with no write disposition on the targets, made the same kind of mapping push down (OPT_63367 in the session log). Was believed 2026-09-29 to 2026-09-30; overturned by [L-CDI-202](../cdi/L-CDI-202.md).

# Evidence

read-back showed the property; the session log showed no pushdown, and the run died with a reader GC-overhead OOM (baseline 62 s, 0 errors)[^evidence]

[^evidence]: Field evidence
