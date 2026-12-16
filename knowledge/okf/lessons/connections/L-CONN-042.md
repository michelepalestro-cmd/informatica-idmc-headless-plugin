---
type: "IDMC Lesson"
title: "Never flip a BigQuery V2 connection from Simple to Hybrid mode"
description: "Updating a BigQuery V2 connection to `connectorType=Hybrid` through `POST /api/v2/connection/<connId>` returns 200 but breaks every mapping that uses Full pushdown / direct read: '4005 - Direct Read Mode with Hybrid con…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-042"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never flip a BigQuery V2 connection from Simple to Hybrid mode

Updating a BigQuery V2 connection to `connectorType=Hybrid` through `POST /api/v2/connection/<connId>` returns 200 but breaks every mapping that uses Full pushdown / direct read: '4005 - Direct Read Mode with Hybrid connection mode is not supported'. Keep Simple mode and fix type issues in the schema instead.

# Evidence

All 22 mappings failed with 4005 until reverted (2026-07-04)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-080](../connections/L-CONN-080.md)
