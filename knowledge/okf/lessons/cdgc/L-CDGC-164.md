---
type: "IDMC Lesson"
title: "Describe a scanned (technical) asset with a PATCH of core.description alone"
description: "`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<identity>?scheme=internal` with `[{\"operation\": \"add\", \"segment\": \"summary\", \"attributes\": {\"core.description\": \"<text>\"}}]` sets the desc…"
tags: ["cdgc", "gotcha", "400"]
x-idmc-id: "L-CDGC-164"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Describe a scanned (technical) asset with a PATCH of core.description alone

`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<identity>?scheme=internal` with `[{"operation": "add", "segment": "summary", "attributes": {"core.description": "<text>"}}]` sets the description of a table, view or column. A patch that also carries `core.name` answers 400 'Asset name update not supported for technical assets' (business assets accept both, [L-CDGC-053](../cdgc/L-CDGC-053.md)). Bursts of these patches hit 429: back off and retry.

# Evidence

400 with core.name, success with core.description alone on tables and views; 429 under a burst, then success after a back-off[^evidence]

[^evidence]: Field evidence
