---
type: "IDMC Lesson"
title: "Switch an existing task between Write truncate and Write append"
description: "`GET /api/v2/mttask/<id>`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-051"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Switch an existing task between Write truncate and Write append

`GET /api/v2/mttask/<id>`. If `$Target$.oprRuntimeAttrs.writeDisposition` already equals the wanted value, stop. Otherwise set `{"writeMode":"Bulk","writeDisposition":"Write append"}` (or "Write truncate"), drop `orgId, createTime, updateTime, createdBy, updatedBy`, and POST the body back to `/api/v2/mttask/<id>`.

# Evidence

append-only snapshot tasks ran on every scheduled cycle after the switch[^evidence]

[^evidence]: Field evidence
