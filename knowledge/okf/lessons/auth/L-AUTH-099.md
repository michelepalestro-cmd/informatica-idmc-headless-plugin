---
type: "IDMC Lesson"
title: "v3 userGroups and roles lists cap limit at 200 (V3API_IDSError_003); there is no get-by-id for users or groups"
description: "`GET /public/core/v3/userGroups?limit=1000` and `/roles?limit=1000` answer 400 `V3API_IDSError_003` 'Invalid value in limit parameter: must be between 0 and 200'; page with `limit=200&skip=<n>` (the client pages users a…"
tags: ["auth", "gotcha", "400", "405"]
x-idmc-id: "L-AUTH-099"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 userGroups and roles lists cap limit at 200 (V3API_IDSError_003); there is no get-by-id for users or groups

`GET /public/core/v3/userGroups?limit=1000` and `/roles?limit=1000` answer 400 `V3API_IDSError_003` 'Invalid value in limit parameter: must be between 0 and 200'; page with `limit=200&skip=<n>` (the client pages users at 200 too). `GET /public/core/v3/users/<id>` is 405 with `Allow: DELETE`; fetch one user with `q=userId==<id>` or `q=userName==<name>` (the only filterable fields, exact match). userGroups has no get-by-id or by-name route either: filter with `q=userGroupName=="<name>"` or scan the pages. Role details come from `GET /public/core/v3/roles?q=roleName=="<name>"&expand=privileges` (`/roles/<id>` is not a route).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
