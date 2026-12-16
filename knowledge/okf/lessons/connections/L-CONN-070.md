---
type: "IDMC Lesson"
title: "MongoDB connection body needs dbName"
description: "`instanceName:\"MongoDB\"`; `connParams` need `hostName`, `port` and `dbName` (not `databaseName` or `database`); one reference spells the host field `hostname`."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-070"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MongoDB connection body needs dbName

`instanceName:"MongoDB"`; `connParams` need `hostName`, `port` and `dbName` (not `databaseName` or `database`); one reference spells the host field `hostname`.

# Evidence

200 live (2026-07-26)[^evidence]

[^evidence]: Field evidence
