---
type: "IDMC Lesson"
title: "Feed a Structure Parser from the document itself instead of a listing file: read the PDF as a header-less flat file, keep one row with a filter (the row limit does not apply to flat-file reads), and pass a fixed path"
description: "To make the document the lineage source and drop the helper CSV, make the flat-file source object the PDF itself."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-275"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Feed a Structure Parser from the document itself instead of a listing file: read the PDF as a header-less flat file, keep one row with a filter (the row limit does not apply to flat-file reads), and pass a fixed path

To make the document the lineage source and drop the helper CSV, make the flat-file source object the PDF itself. Give it code page ISO-8859-1 (every byte is a valid character), no header (headerLineNo 0, first data row 1) and `retainMetadata` true, so the run keeps the design-time column instead of re-reading field names from a header-less file. The source's `readOptions.rowLimit` = 1 was IGNORED for the flat-file read. All 1,782 lines of the PDF were read, and each one sent the file through the CLAIRE Structure Parser again, a hang of more than 15 minutes. Keep the one row with a filter instead: advancedFilterCondition `SUBSTR(<column>, 1, 5) = '%PDF-'` (the PDF's first line). Give the Structure Parser a constant file path from an Expression. The mapping's IICS reference is then the PDF, which maps onto the cataloged storage file. Re-import with OVERWRITE to keep the mapping id, so the task and the taskflow stay unchanged.

# Evidence

with rowLimit 1 a 1,782-line PDF read every line and the parser ran for more than 15 minutes; with the header-line filter it parsed once, and lineage showed the storage file upstream of the mapping (2026-10-26)[^evidence]

[^evidence]: Field evidence
