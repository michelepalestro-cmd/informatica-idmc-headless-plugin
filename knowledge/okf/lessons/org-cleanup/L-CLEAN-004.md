---
type: "IDMC Lesson"
title: "Check what uses an object before deleting it"
description: "FRS `POST .../frs/v1/GetInboundDocRefs` (who references this document) and `POST .../frs/v1/GetAllDependencies` (what it depends on) give exact used-by checks, and `GET /public/core/v3/objects/<id>/references?refType=us…"
tags: ["org-cleanup", "route"]
x-idmc-id: "L-CLEAN-004"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check what uses an object before deleting it

FRS `POST .../frs/v1/GetInboundDocRefs` (who references this document) and `POST .../frs/v1/GetAllDependencies` (what it depends on) give exact used-by checks, and `GET /public/core/v3/objects/<id>/references?refType=usedBy` is a second source. Move any candidate that a KEEP object uses back into KEEP; an address-verification entity stayed because a kept mapping used it. FRS `$metadata` needs `Accept: */*`; the request bodies of the two FRS actions were not recorded.

# Evidence

used-by checks kept a dependency out of the delete list (2026-09-28)[^evidence]

[^evidence]: Field evidence
