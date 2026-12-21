---
type: "IDMC Lesson"
title: "Before declaring objects gone, search by id, by exact type name and in other users' projects"
description: "Objects that a scan reported missing were still there: the scan used type `DBMI` (0 results, no error) instead of `DBMI_TASK`, and some clones sat in the project of the user who owned the clone source."
tags: ["migration", "overturned"]
x-idmc-id: "L-MIG-055"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before declaring objects gone, search by id, by exact type name and in other users' projects

Objects that a scan reported missing were still there: the scan used type `DBMI` (0 results, no error) instead of `DBMI_TASK`, and some clones sat in the project of the user who owned the clone source. Confirm by id with the exact type name and include other projects before concluding that objects were deleted or never created. Supersedes [L-MIG-068](../migration/L-MIG-068.md).

# Evidence

the objects were found and moved with ids preserved (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MIG-068](../migration/L-MIG-068.md)
