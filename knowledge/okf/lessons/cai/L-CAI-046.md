---
type: "IDMC Lesson"
title: "URN mappings and listener event sources on restadmin"
description: "`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/urn/<orgIdV3>` reads all URN mappings (200 live)."
tags: ["cai", "route"]
x-idmc-id: "L-CAI-046"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# URN mappings and listener event sources on restadmin

`GET https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/restadmin/urn/<orgIdV3>` reads all URN mappings (200 live). `PUT .../restadmin/urn/` adds or updates a mapping and `DELETE` removes one or more (documented; the Monitor guide shows `Authorization: Bearer <session_id>`). Listener-based event sources start and stop with `POST .../active-bpel/local/restadmin/eventconnection/start` and `/stop` (documented).

# Evidence

GET live (2026-07-25); the rest documented (Monitor guide pp.54-57, 122-123)[^evidence]

[^evidence]: Field evidence
