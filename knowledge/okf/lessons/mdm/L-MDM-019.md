---
type: "IDMC Lesson"
title: "Ingest a source record with a bare field map and a string trustScore"
description: "`POST https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<runtimeId>?sourceSystem=<sourceSystemId>` with the three identity headers and a bare JSON field map (not wrapped in `fields`, `…"
tags: ["mdm", "overturned"]
x-idmc-id: "L-MDM-019"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ingest a source record with a bare field map and a string trustScore

`POST https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<runtimeId>?sourceSystem=<sourceSystemId>` with the three identity headers and a bare JSON field map (not wrapped in `fields`, `attributes` or `record`) returns 201 `{"approvalRequired":false,"id":"MDM...","businessId":"MDM..."}`. For `c360.person`, `firstName` and `lastName` are required (`fullName` is computed), and `trustScore` must be a string such as `"85"`. The source system id must be a registered source (for example `c360.<system>.system`). Supersedes [L-MDM-061](../mdm/L-MDM-061.md).

# Evidence

201 per record for 10 real records, state ACTIVE, validation passed, SEARCH_INDEXED (2026-07-08)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-061](../mdm/L-MDM-061.md)
