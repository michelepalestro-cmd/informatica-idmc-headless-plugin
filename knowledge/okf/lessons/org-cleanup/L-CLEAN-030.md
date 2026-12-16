---
type: "IDMC Lesson"
title: "An FRS delete is DELETE /frs/api/v1/Documents('<id>')"
description: "A runbook note recorded `Documents('<id>')` as the repository delete."
tags: ["org-cleanup", "route"]
x-idmc-id: "L-CLEAN-030"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-25"}]
stale_after: "2027-01-23"
status: "deprecated"
superseded_by: "/lessons/org-cleanup/L-CLEAN-005.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An FRS delete is DELETE /frs/api/v1/Documents('<id>')

A runbook note recorded `Documents('<id>')` as the repository delete. That call gives 403; `BaseEntities('<id>')`, the call the Explore UI makes, deletes. Was believed 2026-09-25 to 2026-09-26; overturned by [L-CLEAN-005](../org-cleanup/L-CLEAN-005.md).

# Evidence

runbook note (2026-09-25)[^evidence]

[^evidence]: Field evidence
