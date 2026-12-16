---
type: "IDMC Lesson"
title: "Assets with duplicate runtime catalog rows or no runtime entry cannot be published, unpublished or deleted"
description: "Two stuck states need Informatica support, or at least a designer attempt."
tags: ["cai", "wall", "FRS_082", "FRS_087"]
x-idmc-id: "L-CAI-078"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Assets with duplicate runtime catalog rows or no runtime entry cannot be published, unpublished or deleted

Two stuck states need Informatica support, or at least a designer attempt. (a) The CAI runtime holds two catalog rows for one asset, so both publish and unpublish fault with "singleton sequence ... 2 items". (b) The asset has no runtime entry, so they fault with `AvrEntryNotFoundFault`. Either way the asset stays flagged published, FRS refuses to delete it (`FRS_082`) and its project cannot be emptied (`FRS_087`). Record them and move on.

# Evidence

two legacy assets left after a cleanup removed 81 of 83 (2026-09-28)[^evidence]

[^evidence]: Field evidence
