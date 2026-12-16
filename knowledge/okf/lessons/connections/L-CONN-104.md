---
type: "IDMC Lesson"
title: "On PostgreSQL 15+ the PostgreSQL connector's primary/foreign-key metadata query fails, so imports carry no keys"
description: "The connector's key-metadata statement (the JDBC getImportedKeys/getExportedKeys SQL that starts `SELECT distinct null as pkcat,n.nspname as pkschema,...`) contains `CASE f.confdeltype WHEN 'c' THEN 0WHEN 'n' ...`: a nu…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-104"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# On PostgreSQL 15+ the PostgreSQL connector's primary/foreign-key metadata query fails, so imports carry no keys

The connector's key-metadata statement (the JDBC getImportedKeys/getExportedKeys SQL that starts `SELECT distinct null as pkcat,n.nspname as pkschema,...`) contains `CASE f.confdeltype WHEN 'c' THEN 0WHEN 'n' ...`: a numeric literal followed directly by a keyword. PostgreSQL 15 and later reject that with `ERROR: trailing junk after numeric literal at or near "0WHEN"`. The error is only in the database log (one per table read, e.g. 360 during a landing run of 180 tables); the mapping runs succeed, but imported objects and catalog assets come back without primary and foreign keys, so relationship discovery and key-based checks get nothing. Grep the server log for `0WHEN` to confirm. Workarounds: declare keys yourself in the rules and joins, or read keys from `pg_constraint` with a query of your own; check a newer connector build before relying on catalog keys.

# Evidence

360 x 'trailing junk after numeric literal at or near "0WHEN"' on PostgreSQL 16.15 during three landing runs through the native connector; the runs themselves succeeded[^evidence]

[^evidence]: Field evidence
