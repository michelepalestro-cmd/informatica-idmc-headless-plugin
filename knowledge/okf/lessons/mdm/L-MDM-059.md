---
type: "IDMC Lesson"
title: "A record-API 404 'metadata ... cannot be found during load' means the business entity is not deployed"
description: "With `MDM_MATCH_MODEL` count 0 and the record API answering 404, the runtime was thought never to have activated, and a UI deploy was treated as the single gate."
tags: ["mdm", "error", "404"]
x-idmc-id: "L-MDM-059"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
status: "deprecated"
superseded_by: "/lessons/mdm/L-MDM-006.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A record-API 404 'metadata ... cannot be found during load' means the business entity is not deployed

With `MDM_MATCH_MODEL` count 0 and the record API answering 404, the runtime was thought never to have activated, and a UI deploy was treated as the single gate. The entity had been addressed by its design GUID; by its runtime id it answered 200, and hundreds of active records already existed. Was believed 2026-07-04 to 2026-07-06; overturned by [L-MDM-006](../mdm/L-MDM-006.md).

# Evidence

404 with the design GUID (2026-07-04)[^evidence]

[^evidence]: Field evidence
