---
type: "IDMC Lesson"
title: "Tableau catalog source path filters are site/project/workbook patterns"
description: "The Tableau type's Metadata Filter Config takes Filter Type 'Path', Filter Conditions 'Pattern' and Filter Value patterns that the scanner splits on '/' into site, project and workbook (it logs them as `tableau.inputFil…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-200"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Tableau catalog source path filters are site/project/workbook patterns

The Tableau type's Metadata Filter Config takes Filter Type 'Path', Filter Conditions 'Pattern' and Filter Value patterns that the scanner splits on '/' into site, project and workbook (it logs them as `tableau.inputFilters.N=Include:<site>:<project>:<workbook>`). A bare workbook pattern such as `*Sales*` is matched against SITE names, and the scan fails at Test Connection with 'No sites matches given site patterns'. Use `*/<Project>/<Workbook pattern>`. Narrow filters matter on a shared server: other teams' workbooks would otherwise be cataloged.

# Evidence

first scan failed 'No sites matches given site patterns'; with */<project>/<workbook> patterns 5 workbooks and 14 dashboards were cataloged (2026-10-16)[^evidence]

[^evidence]: Field evidence
