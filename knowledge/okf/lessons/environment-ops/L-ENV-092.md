---
type: "IDMC Lesson"
title: "DROP OWNED BY inside one database also revokes the role's CONNECT on every database: never use it to trim one database's grants"
description: "To remove an integration role's grants from a single database, `DROP OWNED BY <role>` was run while connected to that database."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-092"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DROP OWNED BY inside one database also revokes the role's CONNECT on every database: never use it to trim one database's grants

To remove an integration role's grants from a single database, `DROP OWNED BY <role>` was run while connected to that database. Besides the objects and grants in that database, PostgreSQL also revokes the role's privileges on SHARED objects, which include CONNECT on every database of the cluster. The integration's next run failed within seconds with `permission denied for database <another db>` on its first connection test, although no grant in that other database had been touched. Remove one database's grants with `REVOKE ALL ON ALL TABLES IN SCHEMA <s> FROM <role>` (plus USAGE on the schemas and CONNECT on that one database) instead, and after any role cleanup re-run a connection test for every database the role still needs. Repair: `GRANT CONNECT ON DATABASE <db> TO <role>` for each database; table-level grants in the other databases survive.

# Evidence

one DROP OWNED in one database removed CONNECT from 9 databases; a mapping task failed on its first connection test; CONNECT re-granted on 9 databases and the 15 positive/negative access checks passed again[^evidence]

[^evidence]: Field evidence
