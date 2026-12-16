---
type: "IDMC Lesson"
title: "Invoke an authenticated process at /active-bpel/rt/..."
description: "`GET|POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/rt/<ProcessApiName>` (the vendor form) or `.../active-bpel/rt/<orgIdV3>/<ProcessApiName>` (the form that answered in the field) authenticates with HT…"
tags: ["cai", "route", "403"]
x-idmc-id: "L-CAI-031"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Invoke an authenticated process at /active-bpel/rt/...

`GET|POST https://<pod>-cai.<domain>.informaticacloud.com/active-bpel/rt/<ProcessApiName>` (the vendor form) or `.../active-bpel/rt/<orgIdV3>/<ProcessApiName>` (the form that answered in the field) authenticates with HTTP Basic (an IDMC user name and password) or a session header: the Design guide documents `IDS-SESSION-ID: <v3 sessionId>`, and a field client sent `INFA-SESSION-ID` from the v3 login, cached it and retried once on 401/403. A process deployed for anonymous access answers 401/403 on this path; call it on `/public/rt/`. A process set to accept only API Gateway authorization needs an OAuth2 token from an API Manager client.

# Evidence

live 200 invokes (2026-07-06/07); a client fixed after 403 on every call to an anonymous process on the auth path (2026-07-08); Design guide pp.200-203[^evidence]

[^evidence]: Field evidence
