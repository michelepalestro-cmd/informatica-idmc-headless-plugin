---
type: "IDMC Lesson"
title: "DELETE /public/core/v3/users/{id} returns 204"
description: "`DELETE https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/users/<userId>` with header `INFA-SESSION-ID` returns 204 and removes the user; confirm with `GET /public/core/v3/users`."
tags: ["auth", "overturned"]
x-idmc-id: "L-AUTH-058"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DELETE /public/core/v3/users/{id} returns 204

`DELETE https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/users/<userId>` with header `INFA-SESSION-ID` returns 204 and removes the user; confirm with `GET /public/core/v3/users`. 29 users were removed this way in one org cleanup. Back up the user list first, and keep the system and service users ([L-AUTH-061](../auth/L-AUTH-061.md)).

# Evidence

204 plus read-back, 29 users removed (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-084](../auth/L-AUTH-084.md)
