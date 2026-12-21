---
type: "IDMC Lesson"
title: "A Tableau V2 connection test passes with a wrong password and a bogus host; a Tableau V3 test is a real sign-in"
description: "The IDMC Tableau V2 connection answered 'The test for this connection was successful.' with a wrong password and with a host that does not exist, so its test proves nothing."
tags: ["connections", "gotcha", "403", "APP_105060"]
x-idmc-id: "L-CONN-117"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Tableau V2 connection test passes with a wrong password and a bogus host; a Tableau V3 test is a real sign-in

The IDMC Tableau V2 connection answered 'The test for this connection was successful.' with a wrong password and with a host that does not exist, so its test proves nothing. Tableau V3 (URL `http(s)://<tableau-server>:<port>`, no /api suffix, Tableau Server type) signs in for real: with the server reachable GET /api/v2/connection/test/<id> returned 200, and with it unreachable 403 APP_105060 "Connect to <host>:<port> [...] failed: Connection refused" (or a hang over 120 s on a fresh agent JVM). Prove a BI connection with a negative test (bad password) before trusting a green test.

# Evidence

V2: green with wrong password and bogus host; V3: 200 through a reachable path, APP_105060 'Connection refused' without it (2026-10-16, 2026-10-19)[^evidence]

[^evidence]: Field evidence
