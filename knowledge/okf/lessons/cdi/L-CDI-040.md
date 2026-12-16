---
type: "IDMC Lesson"
title: "A JDBC V2 target writes into the database bound on its connection; the object's schema is ignored"
description: "A synthesized mapping whose JDBC V2 target object named a scratch schema wrote into the database the connection is bound to, ignoring that schema."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-040"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A JDBC V2 target writes into the database bound on its connection; the object's schema is ignored

A synthesized mapping whose JDBC V2 target object named a scratch schema wrote into the database the connection is bound to, ignoring that schema. Parity and scratch runs against such targets need their own connection, and a run-time assertion that no parity task points at a live database. To point parity or scratch runs at another database, clone the connection (`GET /api/v2/connection/<id>`, change the name and the JDBC URL's database, `POST /api/v2/connection` without the id, test it) and bind the scratch mapping to that clone; never change the live connection's URL for a test.

# Evidence

a parity probe wrote 1,723 rows into the live table; no data lost because the content matched; parity runs against a scratch database still landed in the live database until a separate scratch connection was used (2026-09-29)[^evidence]

[^evidence]: Field evidence
