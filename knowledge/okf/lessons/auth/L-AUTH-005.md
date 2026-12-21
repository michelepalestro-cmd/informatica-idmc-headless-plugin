---
type: "IDMC Lesson"
title: "Log in at the domain host; send authenticated platform calls to the pod host"
description: "All three logins go to `https://<domain>.informaticacloud.com`: `POST /saas/public/core/v3/login`, `POST /ma/api/v2/user/login` and `POST /identity-service/api/v1/Login`."
tags: ["auth", "route", "404"]
x-idmc-id: "L-AUTH-005"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Log in at the domain host; send authenticated platform calls to the pod host

All three logins go to `https://<domain>.informaticacloud.com`: `POST /saas/public/core/v3/login`, `POST /ma/api/v2/user/login` and `POST /identity-service/api/v1/Login`. Every authenticated v2 and v3 call then goes to the pod base returned in `baseApiUrl` or `serverUrl`. The entry host answered the login but returned 404 on `/public/core/v3/objects`, and the pod host returned 404 for the login path on one pod.

# Evidence

v3 objects 200 on the pod host and 404 on the entry host; login 404 on the pod host (2026-09-21/22)[^evidence]

[^evidence]: Field evidence
