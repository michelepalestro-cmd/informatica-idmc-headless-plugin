---
type: "IDMC Lesson"
title: "DELETE /public/core/v3/users/{id} returns 405; delete through the collection and recreate"
description: "An endpoint table recorded GET, PUT, PATCH and DELETE on `/public/core/v3/users/{id}` as 405, although another section of the same corpus listed DELETE as supported."
tags: ["org-cleanup", "route"]
x-idmc-id: "L-CLEAN-029"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
status: "deprecated"
superseded_by: "/lessons/org-cleanup/L-CLEAN-009.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DELETE /public/core/v3/users/{id} returns 405; delete through the collection and recreate

An endpoint table recorded GET, PUT, PATCH and DELETE on `/public/core/v3/users/{id}` as 405, although another section of the same corpus listed DELETE as supported. DELETE answers 204. Was believed 2026-07-25 to 2026-09-28; overturned by [L-CLEAN-009](../org-cleanup/L-CLEAN-009.md).

# Evidence

endpoint table (2026-07-25)[^evidence]

[^evidence]: Field evidence
