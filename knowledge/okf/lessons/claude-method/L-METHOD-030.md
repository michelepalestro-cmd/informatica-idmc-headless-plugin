---
type: "IDMC Lesson"
title: "Read back after every write; a 200 whose value reverts is a silent rejection"
description: "After every write, read the object back and compare the field you changed: a v2 `POST .../{id}` is checked with a `GET` of the same id (for example `scheduleId` after a bind); a v2 `DELETE` returns 200 and a read-back 4…"
tags: ["claude-method", "law", "403", "FRS_070", "FRS_082", "FRS_087", "FRS_200"]
x-idmc-id: "L-METHOD-030"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read back after every write; a 200 whose value reverts is a silent rejection

After every write, read the object back and compare the field you changed: a v2 `POST .../{id}` is checked with a `GET` of the same id (for example `scheduleId` after a bind); a v2 `DELETE` returns 200 and a read-back 403 means gone; a deleted schedule's GET returns an empty 200 shell, so check the list instead; FRS deletes report per item (`FRS_200` ok, `FRS_082` still published, `FRS_087` project not empty) and a read-back gives `FRS_070`; an FRS PATCH of `customAttributes` returned 204 and changed nothing. A `200` whose value reverts on read-back (a mapping-task connection retarget across connector types did this) is a silent rejection.

# Evidence

Read-backs caught reverted retargets, a 204 no-op PATCH and an empty-shell schedule GET[^evidence]

[^evidence]: Field evidence
