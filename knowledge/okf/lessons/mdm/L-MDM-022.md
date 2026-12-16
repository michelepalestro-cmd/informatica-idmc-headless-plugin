---
type: "IDMC Lesson"
title: "Record ingest is not idempotent: a re-post created new master ids"
description: "Posting the same source record again created new master ids, so a retry loop can duplicate records."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-022"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Record ingest is not idempotent: a re-post created new master ids

Posting the same source record again created new master ids, so a retry loop can duplicate records. Track what was ingested (a client-side tally or checkpoint) and reconcile before re-posting. A later plan assumed a POST per (source, key) is an upsert; that assumption was never tested.

# Evidence

new master ids on re-post (2026-07-08); upsert assumption in a 2026-08-03 plan, untested[^evidence]

[^evidence]: Field evidence
