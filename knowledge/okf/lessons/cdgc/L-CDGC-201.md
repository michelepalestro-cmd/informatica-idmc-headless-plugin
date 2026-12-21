---
type: "IDMC Lesson"
title: "A Tableau calculated field with a blank caption drops its whole data source from catalog lineage"
description: "If a Tableau data source holds a calculated field whose caption is blank (for example a single space, a common trick for empty table cells), the Tableau scanner logs 'Can not convert graph <datasource> ..."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-201"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Tableau calculated field with a blank caption drops its whole data source from catalog lineage

If a Tableau data source holds a calculated field whose caption is blank (for example a single space, a common trick for empty table cells), the Tableau scanner logs 'Can not convert graph <datasource> ... Trying to build asset from Calculation but it's name is blank' and leaves that data source's upstream out: no edge from the warehouse table or view to the data source, although the workbook, worksheets and dashboards are cataloged and the scan ends PARTIAL_COMPLETED. Give the field a real caption, or a no-break space (U+00A0), which renders the same but is not blank to the scanner; republish and rescan. Then MERGE the Tableau source's warehouse connection reference onto the warehouse catalog source (connection assignment, [L-CDGC-159](../cdgc/L-CDGC-159.md)) so the edge lands on the scanned view.

# Evidence

before: 0 downstream edges from the warehouse view; after the caption fix, republish, rescan and MERGE: view -> Tableau data source -> worksheets -> dashboard (2026-10-16)[^evidence]

[^evidence]: Field evidence
