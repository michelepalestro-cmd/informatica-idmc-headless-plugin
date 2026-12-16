---
type: "IDMC Lesson"
title: "Move tasks into a folder with FRS MoveEntities; ids, schedules and history survive"
description: "New v2 tasks and workflows are created in `Default`."
tags: ["cdi", "overturned"]
x-idmc-id: "L-CDI-016"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Move tasks into a folder with FRS MoveEntities; ids, schedules and history survive

New v2 tasks and workflows are created in `Default`. Move them with `POST https://<pod>.<domain>.informaticacloud.com/frs/api/v1/MoveEntities` (or `/frs/v1/MoveEntities`), header `IDS-SESSION-ID: <v2 icSessionId>`, body `{"xferSpec":{"targetLocationId":"<folder frsGuid>","sourceSpecArr":[{"sourceEntityId":"<frsGuid>","mergeTags":""}]}}`, at most 25 ids per call. The v2 id, `mappingId`, schedule bindings and run history are unchanged. v3 `/objects/{id}/move` is 404. `CopyEntities` takes the same `xferSpec`. Data Quality profiles could not be moved.

# Evidence

`XFER_200` "Operation succeeded on 10 artifacts"; FRS_200 per item; runs unchanged afterwards[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-177](../cdi/L-CDI-177.md)
