---
type: "IDMC Lesson"
title: "CAI assets stuck with duplicate runtime rows or no runtime entry cannot be deleted"
description: "If the CAI runtime holds two catalog rows for one asset, publish and unpublish both fault with 'singleton sequence ..."
tags: ["org-cleanup", "wall", "FRS_082", "FRS_087"]
x-idmc-id: "L-CLEAN-012"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI assets stuck with duplicate runtime rows or no runtime entry cannot be deleted

If the CAI runtime holds two catalog rows for one asset, publish and unpublish both fault with 'singleton sequence ... 2 items'; an asset with no runtime entry faults with `AvrEntryNotFoundFault`. Both stay flagged published, so FRS refuses the delete (FRS_082) and their projects cannot be emptied (FRS_087). This needs Informatica support or a UI attempt.

# Evidence

2 of 83 legacy CAI objects left behind (2026-09-28)[^evidence]

[^evidence]: Field evidence
