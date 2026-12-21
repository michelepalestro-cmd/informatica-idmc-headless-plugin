---
type: "IDMC Lesson"
title: "Delete a record with ?sourceSystem=; deletes are soft"
description: "`DELETE .../business-entity/public/api/v1/entity/<runtimeId>/<id>?sourceSystem=<src>` needs the source-system qualifier."
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-029"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete a record with ?sourceSystem=; deletes are soft

`DELETE .../business-entity/public/api/v1/entity/<runtimeId>/<id>?sourceSystem=<src>` needs the source-system qualifier. Per the Customer 360 guide, deleted master and source records are not removed from the data store: their state changes from active to deleted, they cannot be updated, search leaves them out unless you filter for deleted records, and deleted source records can be restored. Deleting a master record leaves its source records active; deleting a source record keeps the master while any contributing source stays active, and deleting all contributing sources deletes the master. A UI soft delete also removes a record from API search.

# Evidence

delete qualifier observed (2026-07-08); semantics per the Customer 360 guide p.79[^evidence]

[^evidence]: Field evidence
