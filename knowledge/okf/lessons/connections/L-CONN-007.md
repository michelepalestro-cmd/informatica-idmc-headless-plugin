---
type: "IDMC Lesson"
title: "GET returns secrets masked, so every update must re-supply them"
description: "`GET /api/v2/connection/<connId>` returns the password or private key masked."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-007"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# GET returns secrets masked, so every update must re-supply them

`GET /api/v2/connection/<connId>` returns the password or private key masked. POSTing the body back to change one attribute (for example `useLegacySQLForCustomQuery`) blanks the secret and breaks the connection unless the secret field is re-supplied. Rule: never POST a connection update without the secret, and re-test after every update.

# Evidence

Private key blanked by an update, test green after re-supplying it (2026-09-23)[^evidence]

[^evidence]: Field evidence
