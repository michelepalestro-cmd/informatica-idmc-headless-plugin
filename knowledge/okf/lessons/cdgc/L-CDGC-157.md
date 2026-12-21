---
type: "IDMC Lesson"
title: "An IICS catalog source harvests a mapping only through an in-scope mapping task"
description: "Take an IICS catalog source whose Metadata Extraction filter includes a project."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-157"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An IICS catalog source harvests a mapping only through an in-scope mapping task

Take an IICS catalog source whose Metadata Extraction filter includes a project. Mappings stored in that project were still missing from its metadata and lineage, because their mapping tasks lived in `Default`, outside the filter: the scanner reaches a mapping through an in-scope task. Moving the tasks into the scanned project with FRS `MoveEntities` (ids preserved) and running one rescan brings them in. With Metadata Change Option = Delete, the same rescan also drops whatever was moved out of scope, which changes catalog and CLAIRE answers. Rescan deliberately, and not right before a demo.

# Evidence

the source's scanned metadata held none of the mappings whose tasks sat in Default, and all of the mappings whose tasks were in scope[^evidence]

[^evidence]: Field evidence
