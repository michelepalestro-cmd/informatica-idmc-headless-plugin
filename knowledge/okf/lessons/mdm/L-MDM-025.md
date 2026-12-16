---
type: "IDMC Lesson"
title: "Search and export records with /search/public/api/v1/search; one query stops at 10,000"
description: "`POST https://<pod>-mdm.<domain>.informaticacloud.com/search/public/api/v1/search` with the three identity headers (JWT from `client_id=cdlg_app`) and `{\"search\":\"*\",\"entityType\":\"c360.person\",\"recordOffset\":0,\"recordsT…"
tags: ["mdm", "overturned"]
x-idmc-id: "L-MDM-025"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Search and export records with /search/public/api/v1/search; one query stops at 10,000

`POST https://<pod>-mdm.<domain>.informaticacloud.com/search/public/api/v1/search` with the three identity headers (JWT from `client_id=cdlg_app`) and `{"search":"*","entityType":"c360.person","recordOffset":0,"recordsToReturn":1000}` pages through master records. One query returns at most 10,000 records in total, so export a larger entity as a union of term and prefix-wildcard queries, dedupe by id, and check the union count against the entity count. Supersedes [L-MDM-069](../mdm/L-MDM-069.md).

# Evidence

19,253 of 19,255 and 7,689 of 7,689 records exported for two entities (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-069](../mdm/L-MDM-069.md)
