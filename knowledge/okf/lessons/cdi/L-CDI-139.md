---
type: "IDMC Lesson"
title: "Parity for marts that stamp now(): exclude the stamp, check freshness"
description: "Marts that set `run_at`/`ingested_at` with `now()` can never reach full-row parity with a live copy."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-139"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Parity for marts that stamp now(): exclude the stamp, check freshness

Marts that set `run_at`/`ingested_at` with `now()` can never reach full-row parity with a live copy. Assert parity on all other columns (0 rows only in A, 0 only in B) and check separately that the timestamp is fresh. For heavy queries over federated or remote views, compute parity in one execution, e.g. `SELECT countIf(cnt != 2) FROM (SELECT ..., count() cnt FROM (<A> UNION ALL <B>) GROUP BY ...)`.

# Evidence

parity 0/0 excluding the stamp; the stamp fresh on every row[^evidence]

[^evidence]: Field evidence
