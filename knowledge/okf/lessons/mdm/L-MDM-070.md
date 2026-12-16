---
type: "IDMC Lesson"
title: "Bulk soft-delete of MDM SaaS records: sourceSystem=c360.default.system"
description: "`DELETE https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<businessEntity>/<id>?sourceSystem=c360.default.system` with headers `IDS-SESSION-ID` and `X-INFA-ORG-ID: <orgIdV3>` returns 2…"
tags: ["mdm", "route", "400", "500"]
x-idmc-id: "L-MDM-070"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Bulk soft-delete of MDM SaaS records: sourceSystem=c360.default.system

`DELETE https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<businessEntity>/<id>?sourceSystem=c360.default.system` with headers `IDS-SESSION-ID` and `X-INFA-ORG-ID: <orgIdV3>` returns 200 `{approvalRequired:false}`, and a GET of the record then returns 404. Without the parameter the answer is 400 'Missing required parameter sourceSystem'. For bulk: search the first page (`POST /search/public/api/v1/search`, 500 records), filter by `_meta.creationDate`, delete with about 6 parallel calls, pause for the index, and repeat. About 500 records/min; about 27k records took about 50 min. Deletes are soft ([L-MDM-029](../mdm/L-MDM-029.md)).

# Evidence

26,943 records deleted; search hits 0 afterwards (2026-09-30)[^evidence]

[^evidence]: Field evidence
