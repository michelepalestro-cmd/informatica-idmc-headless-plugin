---
type: "IDMC Lesson"
title: "A semi-join in a Salesforce source's SOQL filter drops that source from catalog lineage"
description: "The IICS catalog source parses each Salesforce source's SOQL filter (`readOptions.filterCondition`, shown in the task metadata as the 'SOQL Filter Condition' attribute)."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-196"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A semi-join in a Salesforce source's SOQL filter drops that source from catalog lineage

The IICS catalog source parses each Salesforce source's SOQL filter (`readOptions.filterCondition`, shown in the task metadata as the 'SOQL Filter Condition' attribute). A semi-join such as `<field> IN (SELECT Id FROM Account WHERE Name IN ('<a>','<b>'))` fails with `ERROR ... SalesforceSOQLFailedProcessingHandler ... ParseException: Parse error (InputMismatch) on token: '<field>'` in the scanner log, and the source object is silently left out: the target columns it feeds have no upstream, the task's inbound lineage lists only the other sources, and the catalog job still ends COMPLETED. The run itself works. For lineage, filter on literal values instead (for example `<field> IN ('<id1>','<id2>')`), then run the task once ([L-CDGC-197](../cdgc/L-CDGC-197.md)).

# Evidence

scanner debug log of two syncs (ParseException on the semi-join filter); the agency source of the same mapping (plain filter) linked, the documents source (semi-join) did not; column lineage of its target columns empty (2026-10-13)[^evidence]

[^evidence]: Field evidence
