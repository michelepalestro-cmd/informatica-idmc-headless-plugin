---
type: "IDMC Lesson"
title: "Postgres and API code traps met while testing apps"
description: "`psql -c \"SET ...\" -f file.sql` runs the SET in a separate session (put SET inside the file); a streaming handler that holds its auth DB session gets killed by idle-in-transaction timeouts (authenticate in a short-lived…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-058"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-13"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Postgres and API code traps met while testing apps

`psql -c "SET ..." -f file.sql` runs the SET in a separate session (put SET inside the file); a streaming handler that holds its auth DB session gets killed by idle-in-transaction timeouts (authenticate in a short-lived session); sweep orphan child rows with one catalog-driven pass over `pg_constraint`; `SELECT FOR UPDATE` loses its protection at an intermediate commit (use a transaction-scoped advisory lock); `boolean::text` is 'true'/'false' and enums need `::text` before `ILIKE`; two routers binding the same path silently shadow each other; `uvicorn --reload` runs one worker and serializes load; `httpx.Client` is not thread-safe (one client per thread, with timeouts).

# Evidence

Each fix verified by the failing test or race going green[^evidence]

[^evidence]: Field evidence
