---
type: "IDMC Lesson"
title: "A Tableau dashboard window without <viewpoints> makes the scanner skip the whole workbook, and a Delete-mode rescan purges it"
description: "The Tableau scanner logs 'Could not process workbook <name> in project <project> because of Cannot invoke ...XmlViewpoints.getViewpoint() because the return value of ...XmlWindow.getViewpoints() is null' when a `<window…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-207"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Tableau dashboard window without <viewpoints> makes the scanner skip the whole workbook, and a Delete-mode rescan purges it

The Tableau scanner logs 'Could not process workbook <name> in project <project> because of Cannot invoke ...XmlViewpoints.getViewpoint() because the return value of ...XmlWindow.getViewpoints() is null' when a `<window class='dashboard'>` in the TWB has no `<viewpoints>` child (typical of generated workbooks whose text-only dashboards hold no worksheet). The workbook, its embedded data sources and its connection references are left out, the job still ends COMPLETED, and with Metadata Change Option = Delete everything previously cataloged for that workbook is purged, including the connection assignments (MERGE) on its warehouse references. Fix: write `<viewpoints />` in every dashboard window (Tableau renders it the same), republish, rescan, then re-run the reference MERGE ([L-CDGC-159](../cdgc/L-CDGC-159.md)). After a Tableau rescan, count the workbooks the source holds and grep the Sync log for 'Could not process workbook'.

# Evidence

scan COMPLETED with the workbook gone (workbooks 5 -> 4); after adding <viewpoints /> to 3 dashboard windows and republishing, the next scan cataloged the workbook and its 4 dashboards (2026-10-19)[^evidence]

[^evidence]: Field evidence
