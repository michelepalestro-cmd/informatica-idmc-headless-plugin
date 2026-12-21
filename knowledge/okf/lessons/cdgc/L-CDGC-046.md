---
type: "IDMC Lesson"
title: "An IICS source rescan failed at Catalog Source Extraction after a file-based lane was added (open)"
description: "After flat-file based tasks were added to a cataloged project, rescans of the IICS source failed at the Catalog Source Extraction step while the earlier lineage assets stayed intact."
tags: ["cdgc", "error"]
x-idmc-id: "L-CDGC-046"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An IICS source rescan failed at Catalog Source Extraction after a file-based lane was added (open)

After flat-file based tasks were added to a cataloged project, rescans of the IICS source failed at the Catalog Source Extraction step while the earlier lineage assets stayed intact. Root cause not found as of 2026-09-26. Rescan once in a quiet window, read the extraction task, and bisect the include filter ([L-CDGC-027](../cdgc/L-CDGC-027.md)) to isolate the object.

# Evidence

Repeated FAILED status at the extraction step[^evidence]

[^evidence]: Field evidence
