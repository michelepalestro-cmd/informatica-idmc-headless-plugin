---
type: "IDMC Lesson"
title: "Repair a restart-looping Process Server, then guard its port after every upgrade"
description: "1) Back up `apps/process-engine` bin, conf and data."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-073"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repair a restart-looping Process Server, then guard its port after every upgrade

1) Back up `apps/process-engine` bin, conf and data. 2) Change `localhost:5432/activevos` to a free port (for example 5433) in `<peVersion>/bin/*.sh` and in the context descriptor. 3) In the embedded Postgres `user.conf` set that port and `listen_addresses='localhost'` (not '*'). 4) Stop the looping Tomcat and re-run Informatica's own `deploy.sh` with the LCM environment captured from the live process (schema created, Liquibase updates, exit 0). 5) Restore `conf/Catalina/localhost/process-engine.xml` from the backup. 6) Verify status 200 and agent details RUNNING. An auto-upgrade ships a new version directory with the 5432 scripts again, so run a root cron port guard (for example every 10 min) that re-applies the port.

# Evidence

Status 200 and Process Server RUNNING/RUNNING for the first time since install; stayed up afterwards (2026-09-24 to 2026-09-26)[^evidence]

[^evidence]: Field evidence
