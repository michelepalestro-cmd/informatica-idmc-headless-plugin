---
type: "IDMC Lesson"
title: "Put files that were loaded outside IDMC at the far left of lineage: catalog header-only copies with a File System source, then publish one curated file-to-table edge per file"
description: "When something other than IDMC loads raw files into the warehouse, no mapping reads them, so lineage starts at the raw tables."
tags: ["cdgc", "pattern"]
x-idmc-id: "L-CDGC-233"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Put files that were loaded outside IDMC at the far left of lineage: catalog header-only copies with a File System source, then publish one curated file-to-table edge per file

When something other than IDMC loads raw files into the warehouse, no mapping reads them, so lineage starts at the raw tables. Stage header-only copies of the files (column names and no rows, so no personal data lands on the agent) in a folder on the scanning Secure Agent's host. Catalog the folder with a File System catalog source on that agent, then publish one curated core.DataSetDataFlow per file -> raw table ([L-CDGC-179](../cdgc/L-CDGC-179.md); flat-file assets are accepted endpoints). An upstream walk from the gold tables then roots at the files: file -> raw -> mapping tasks -> silver -> gold. If IDMC itself reads the files, prefer the reference MERGE onto the File System root ([L-CDGC-160](../cdgc/L-CDGC-160.md)) to curated edges. Newer evidence: [L-CDGC-236](../cdgc/L-CDGC-236.md).

# Evidence

4 export files cataloged as header-only copies, with 4 curated edges; upstream checks from 3 gold and DQ tables passed, with the files as the only source roots besides reference tables (2026-10-29)[^evidence]

[^evidence]: Field evidence
