---
type: "IDMC Lesson"
title: "The embedded PostgreSQL port 5432 is hard-coded and collides with any local Postgres"
description: "Every process-engine script uses `localhost:5432/activevos`, and `server_status.sh` is only `pg_isready -p 5432`."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-069"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-24"}]
stale_after: "2027-01-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The embedded PostgreSQL port 5432 is hard-coded and collides with any local Postgres

Every process-engine script uses `localhost:5432/activevos`, and `server_status.sh` is only `pg_isready -p 5432`. If another PostgreSQL listens on 5432 on the agent host, each start logs a false "PostgreSQL database has started"; `prepareDB.sh` then runs `db_init.sh` against that other database, fails, and deletes the engine's `data/PostGreSql` directory, so the deploy never completes. Check `ss -ltnp` for 5432 before enabling Application Integration on a shared host.

# Evidence

empty embedded data directory and no engine PostgreSQL process despite the 'started' log line (2026-09-23/24)[^evidence]

[^evidence]: Field evidence
