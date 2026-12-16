---
type: "IDMC Lesson"
title: "Repair a restart-looping Process Server"
description: "(1) Back up `apps/process-engine/bin`, `conf` and `data` in one tar as the undo."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-071"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repair a restart-looping Process Server

(1) Back up `apps/process-engine/bin`, `conf` and `data` in one tar as the undo. (2) Change `localhost:5432/activevos` to a free port (for example 5433) in `<peVersion>/bin/*.sh` and in the context descriptor. (3) In the embedded PostgreSQL `user.conf` set that port and `listen_addresses = 'localhost'` (not `'*'`). (4) Stop the looping Tomcat and re-run Informatica's own `deploy.sh` with the LCM environment captured from the live process (schema created, Liquibase updated, exit 0). (5) Restore `conf/Catalina/localhost/process-engine.xml` from the backup. (6) Verify `/process-engine/status` 200 and agent details RUNNING/RUNNING.

# Evidence

RUNNING for the first time since its install and stable afterwards (2026-09-24)[^evidence]

[^evidence]: Field evidence
