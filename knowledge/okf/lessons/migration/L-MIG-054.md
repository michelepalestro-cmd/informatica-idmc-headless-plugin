---
type: "IDMC Lesson"
title: "Move and copy assets with FRS MoveEntities and CopyEntities; ids are preserved"
description: "The public v3 API has no move verb."
tags: ["migration", "route", "FRS_108", "FRS_200"]
x-idmc-id: "L-MIG-054"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Move and copy assets with FRS MoveEntities and CopyEntities; ids are preserved

The public v3 API has no move verb. `POST https://<pod>.<domain>.informaticacloud.com/frs/api/v1/MoveEntities` (header `IDS-SESSION-ID: <v2 icSessionId>`) with `{"xferSpec":{"targetLocationId":"<folderId>","sourceSpecArr":[{"sourceEntityId":"<frsGuid>","mergeTags":""}]}}` (batches of 25) returns `value[].statusArr[]` with `resultValue` FRS_200 per item. GUIDs and v2 task ids are preserved, so schedules, taskflows and callers keep working, even during a run. `CopyEntities` takes the same `xferSpec`; profiles cannot be moved (FRS_108).

# Evidence

95 assets moved with ids unchanged while a run finished 46/46 (2026-09-24)[^evidence]

[^evidence]: Field evidence
