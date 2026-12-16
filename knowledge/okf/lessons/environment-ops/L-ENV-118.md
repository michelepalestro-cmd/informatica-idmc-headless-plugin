---
type: "IDMC Lesson"
title: "Enforce one writer on the served layer: a named repair login, the shared admin login read-only there, and an alert on any other writer"
description: "The query log showed writes to the served database from several logins (application, default admin, a test user, an ML user) although only the controlled publisher was meant to write it, and every repair ran as the shar…"
tags: ["environment-ops", "security"]
x-idmc-id: "L-ENV-118"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Enforce one writer on the served layer: a named repair login, the shared admin login read-only there, and an alert on any other writer

The query log showed writes to the served database from several logins (application, default admin, a test user, an ML user) although only the controlled publisher was meant to write it, and every repair ran as the shared admin login, so repairs could not be traced or limited. Give the publisher and the repair path their own logins, make the others read-only on the served database, and alert nightly on any write by another user.

# Evidence

4 unexpected writer logins on the served database in the query log; all repairs used the shared admin login (2026-10-29)[^evidence]

[^evidence]: Field evidence
