---
type: "IDMC Lesson"
title: "Set connection secrets headless on the host that holds them"
description: "GET the full body; set `connParams.password` (or `connParams.privateKey`; for Salesforce the top-level `username`, `password` and `securityToken`); POST it back to `/api/v2/connection/<connId>`; then `GET /api/v2/connec…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-008"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Set connection secrets headless on the host that holds them

GET the full body; set `connParams.password` (or `connParams.privateKey`; for Salesforce the top-level `username`, `password` and `securityToken`); POST it back to `/api/v2/connection/<connId>`; then `GET /api/v2/connection/test/<connId>`. Read each secret from a 0600 file at run time inside the script, on the host that holds it, so it never reaches a transcript or command line. Connections that arrive by migration import carry no passwords: bind them to the target runtime environment, set every secret this way and test each one on the target agent before any run.

# Evidence

8 of 8 imported connections tested 200 on the target agent (2026-09-28); 3 connections fixed after a password rotation (2026-09-16)[^evidence]

[^evidence]: Field evidence
