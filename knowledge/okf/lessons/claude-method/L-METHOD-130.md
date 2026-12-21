---
type: "IDMC Lesson"
title: "Reconcile predicted against realized counts after every bulk fill: a 2M-row gap exposed a silent TSV NULL-encoding bug"
description: "A class-recovery backfill predicted about 2M more recovered rows than it realized."
tags: ["claude-method", "pattern", "526"]
x-idmc-id: "L-METHOD-130"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-07-31"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-31"}]
stale_after: "2026-11-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reconcile predicted against realized counts after every bulk fill: a 2M-row gap exposed a silent TSV NULL-encoding bug

A class-recovery backfill predicted about 2M more recovered rows than it realized. The gap traced to a `sed` substitution that never matched real tabs, so `\N` stayed in a non-nullable column, ClickHouse read it as an empty string, and 6,526 keys never joined. When correct, prediction and realization matched within 3 rows. For every bulk fill or IDMC backfill, compute the expected changed-row count first (a dry-run SELECT), compare with the realized count afterwards, and stop on any gap above noise; convert NULL markers with a byte-safe parser (some source text was Windows-1252, so a UTF-8 decode crashed), not with sed.

# Evidence

Predicted vs realized gap about 2M rows before the fix, 3 rows after (2026-07-31)[^evidence]

[^evidence]: Field evidence
