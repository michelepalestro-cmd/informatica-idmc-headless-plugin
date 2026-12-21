---
type: "IDMC Lesson"
title: "The Process Server's embedded Postgres port 5432 is hardcoded and collides with any local Postgres"
description: "Every process-engine script uses port 5432 and `server_status.sh` is only `pg_isready -p 5432`."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-071"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Process Server's embedded Postgres port 5432 is hardcoded and collides with any local Postgres

Every process-engine script uses port 5432 and `server_status.sh` is only `pg_isready -p 5432`. If any other Postgres listens on 5432 on the agent host, each start logs a false 'PostgreSQL database has started'; `prepareDB.sh` then runs `db_init.sh` against the wrong database, fails, and deletes the embedded data directory, so the deploy never completes. Check for a port collision before enabling Application Integration on a shared host.

# Evidence

Empty embedded data directory, no Postgres process despite the 'started' line (2026-09-24)[^evidence]

[^evidence]: Field evidence
