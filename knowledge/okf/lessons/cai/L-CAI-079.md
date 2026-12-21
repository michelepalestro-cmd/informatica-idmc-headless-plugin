---
type: "IDMC Lesson"
title: "Two calls of the same upsert for one record within a second race, and the loser returns 500"
description: "When two callers (an application and a trigger relay) invoke the same CAI upsert process for the same record in the same second, one wins and the other gets HTTP 500, although the record is written."
tags: ["cai", "gotcha", "HTTP 500"]
x-idmc-id: "L-CAI-079"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Two calls of the same upsert for one record within a second race, and the loser returns 500

When two callers (an application and a trigger relay) invoke the same CAI upsert process for the same record in the same second, one wins and the other gets HTTP 500, although the record is written. Make one caller responsible per record per event (or serialize and dedupe), and have sync-status views keep the latest SUCCESS per record rather than the latest attempt.

# Evidence

status view after the fix: upserted 76 to 79, errors 13 to 10 (2026-09-28)[^evidence]

[^evidence]: Field evidence
