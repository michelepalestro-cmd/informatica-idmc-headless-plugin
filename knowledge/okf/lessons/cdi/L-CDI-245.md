---
type: "IDMC Lesson"
title: "A Salesforce datetime source field validates at precision 24, scale 0; a semi-join SOQL filter runs but hides the source from lineage"
description: "In a generated mapping, a Salesforce source field with nativeType `datetime` (platform date/time, precision 24, scale 0) passed source-definition validation and loaded into a warehouse timestamp column."
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-245"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce datetime source field validates at precision 24, scale 0; a semi-join SOQL filter runs but hides the source from lineage

In a generated mapping, a Salesforce source field with nativeType `datetime` (platform date/time, precision 24, scale 0) passed source-definition validation and loaded into a warehouse timestamp column. Precisions 29/0, 19/0 and 29/9 had stopped the session with "Field <name>'s precision is invalid" ([L-CDI-217](../cdi/L-CDI-217.md)). The source's SOQL filter (`readOptions.filterCondition`) may use a semi-join on another object at run time, for example `<lookupField> IN (SELECT Id FROM Account WHERE Name IN ('<a>','<b>'))` (Salesforce refuses a semi-join on the same object as the outer query), but the catalog cannot parse it and drops the source from lineage ([L-CDGC-196](../cdgc/L-CDGC-196.md)): prefer a literal list.

# Evidence

the first run stopped with the precision error (agent session log); precision 24 ran and loaded every row; the semi-join filter returned only the matching parents' rows (2026-10-13)[^evidence]

[^evidence]: Field evidence
