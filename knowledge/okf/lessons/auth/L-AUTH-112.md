---
type: "IDMC Lesson"
title: "securityLog q= filter: entryTime range joined by 'and', other fields appended with ';', window at most 14 days"
description: "`GET /public/core/v3/securityLog?limit=100&skip=<m>&q=entryTime>=\"<ISO ms Z>\" and entryTime<=\"<ISO ms Z>\";actionCategory==\"<cat>\";actor==\"<user>\";objectName==\"<name>\"` filters server-side, and the results are under `ent…"
tags: ["auth", "recipe"]
x-idmc-id: "L-AUTH-112"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# securityLog q= filter: entryTime range joined by 'and', other fields appended with ';', window at most 14 days

`GET /public/core/v3/securityLog?limit=100&skip=<m>&q=entryTime>="<ISO ms Z>" and entryTime<="<ISO ms Z>";actionCategory=="<cat>";actor=="<user>";objectName=="<name>"` filters server-side, and the results are under `entries[]`. The CLI's help says the date range is at most 14 days, so split longer audits into 14-day windows. Page with skip until `entries` is empty. Refines [L-AUTH-075](../auth/L-AUTH-075.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
