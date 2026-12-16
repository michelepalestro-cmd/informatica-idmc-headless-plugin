---
type: "IDMC Lesson"
title: "A SPLIT of a connection reference the catalog assigns by location does not hold: the next scan assigns it again"
description: "A Tableau catalog source's warehouse connection reference was SPLIT from a dead catalog source, and the SPLIT job COMPLETED."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-226"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A SPLIT of a connection reference the catalog assigns by location does not hold: the next scan assigns it again

A Tableau catalog source's warehouse connection reference was SPLIT from a dead catalog source, and the SPLIT job COMPLETED. During the next scan of the Tableau source the reference read ASSIGNED again: the catalog resolves references by location (referenceAssignmentStrategy LOCATION). The scanner kept opening the dead connection and the scan hung for its full hour. To keep a connection out of a scan, change what the scanning source covers (for example a new catalog source scoped to the workbooks you need), or retire the target source, instead of relying on SPLIT. Refines [L-CDGC-159](../cdgc/L-CDGC-159.md) and [L-CDGC-211](../cdgc/L-CDGC-211.md): SPLIT undoes an assignment, but automatic assignment can redo it.

# Evidence

SPLIT job COMPLETED just before a rescan; during the rescan the reference read resolved=ASSIGNED and the job hung 60 min on the same connection; a new scoped source scanned COMPLETED in 819 s (2026-10-26)[^evidence]

[^evidence]: Field evidence
