---
type: "IDMC Lesson"
title: "Salesforce queryAll can keep listing rows after emptyRecycleBin, but only for a while"
description: "With 'Include archived and deleted rows' (queryAll) and the SOQL filter IsDeleted = true, a CDI Salesforce source returned exactly the Ids that REST getDeleted listed for the past 14 days (count match on 8 objects, Id m…"
tags: ["connections", "gotcha", "538"]
x-idmc-id: "L-CONN-091"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce queryAll can keep listing rows after emptyRecycleBin, but only for a while

With 'Include archived and deleted rows' (queryAll) and the SOQL filter IsDeleted = true, a CDI Salesforce source returned exactly the Ids that REST getDeleted listed for the past 14 days (count match on 8 objects, Id match 538 of 538 on two objects), with deletes up to 9 days old, although the process that deleted them empties the Recycle Bin after each delete. Salesforce documents this as temporary: 'After records are deleted from the Recycle Bin using this call, they can be queried using queryAll() for some time. Typically this time is 24 hours, but can be shorter or longer.' (SOAP API, emptyRecycleBin()), and getDeleted returns results 'for no more than 15 days previous to the day the call is executed'. So an incremental read with queryAll can flag hard deletes (IsDeleted = 1) while Salesforce still lists them, but completeness needs a key-sync reconcile ([L-CDI-215](../cdi/L-CDI-215.md)).

# Evidence

queryAll probe vs getDeleted on 8 objects; Salesforce API documentation (2026-10-04)[^evidence]

[^evidence]: Field evidence
