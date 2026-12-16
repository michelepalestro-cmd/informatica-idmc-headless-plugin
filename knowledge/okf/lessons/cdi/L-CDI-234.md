---
type: "IDMC Lesson"
title: "A mapping with many pipelines opens a reader and a writer connection per pipeline even in a strict load order, and they linger"
description: "A landing mapping with 49 source-to-target pipelines, each in its own target load order group (the session log shows group N, concurrent set 1, one after another), still opened a new reader and a new writer JDBC connect…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-234"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A mapping with many pipelines opens a reader and a writer connection per pipeline even in a strict load order, and they linger

A landing mapping with 49 source-to-target pipelines, each in its own target load order group (the session log shows group N, concurrent set 1, one after another), still opened a new reader and a new writer JDBC connection for every pipeline, and the connections closed lazily. With pipelines of about 0.3 s, a database role with CONNECTION LIMIT 10 failed at the 24th pipeline with `[SDK_APP_COM_20000] too many connections for role`, after 3,643 rows had landed (the task ends failed; the earlier tables stay loaded). Sampling `pg_stat_activity` every second during later runs showed peaks of 14 reader and 11 writer connections for 49 to 70 pipelines. Give the roles such a mapping uses a limit of about 40 (after checking the server's max_connections headroom), or split the mapping.

# Evidence

failure at pipeline 24 with a limit of 10; with a limit of 40, runs of 49, 61 and 70 pipelines succeeded (8,208 / 11,732 / 8,993 rows) with peaks of 14 reader / 11 writer connections[^evidence]

[^evidence]: Field evidence
