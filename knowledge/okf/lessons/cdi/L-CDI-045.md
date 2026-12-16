---
type: "IDMC Lesson"
title: "APP_13400 \"Compute capacity exceeded\" comes from a throttled target warehouse"
description: "`APP_13400 Compute capacity exceeded` on a connection fetch came from the warehouse's capacity throttle, not from IDMC."
tags: ["cdi", "error", "APP_13400"]
x-idmc-id: "L-CDI-045"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# APP_13400 "Compute capacity exceeded" comes from a throttled target warehouse

`APP_13400 Compute capacity exceeded` on a connection fetch came from the warehouse's capacity throttle, not from IDMC. Tasks against the throttled warehouse ran but wrote 0 rows with "DTM process terminated". Fix capacity: pause the jobs hitting it, then suspend and resume the capacity.

# Evidence

the capacity throttle on the warehouse side; tasks wrote 0 rows until capacity was restored[^evidence]

[^evidence]: Field evidence
