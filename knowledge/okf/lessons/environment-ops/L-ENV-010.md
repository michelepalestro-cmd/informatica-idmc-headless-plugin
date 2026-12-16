---
type: "IDMC Lesson"
title: "Run warehouse and database reads where the key and the client already live"
description: "If the host lacks the warehouse client or the key, run the script inside a container that has both: `sudo docker exec -i <container> python -` with the script on stdin."
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-010"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Run warehouse and database reads where the key and the client already live

If the host lacks the warehouse client or the key, run the script inside a container that has both: `sudo docker exec -i <container> python -` with the script on stdin. For a private PostgreSQL reachable only from one VM, use the database or app container so the password never leaves it: `sudo docker exec -i <pg-container> sh -c 'PGPASSWORD=$POSTGRES_PASSWORD psql -U <user> -d <db> -f -'`, feeding SQL through a quoted heredoc (`<<'EOSQL'`) so `$` and backslashes survive. Strip a SQLAlchemy driver suffix (`postgresql+psycopg://`) before handing a `DATABASE_URL` to psql, and cast JSON columns to `::text` before `count(distinct ...)`.

# Evidence

Reads confirmed through a controller container and a database container[^evidence]

[^evidence]: Field evidence
