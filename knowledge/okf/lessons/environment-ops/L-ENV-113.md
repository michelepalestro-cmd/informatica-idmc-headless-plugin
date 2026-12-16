---
type: "IDMC Lesson"
title: "A nightly database backup that 'works' covered only 2 of the databases, failed every night on dictionaries, and re-copied its own backup tables"
description: "An inventory of every backup found that the scheduled cloud export named only two databases, so the gold, silver, bronze, site and ML databases had no cloud copy at all; it also exited 1 every night on five dictionary o…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-113"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A nightly database backup that 'works' covered only 2 of the databases, failed every night on dictionaries, and re-copied its own backup tables

An inventory of every backup found that the scheduled cloud export named only two databases, so the gold, silver, bronze, site and ML databases had no cloud copy at all; it also exited 1 every night on five dictionary objects (so its alert was permanently red and ignored), re-uploaded well over 100 GB of in-database '_bak' tables, and copied unchanged tables server-side each night instead of referencing them (eight full nightly sets, well over a terabyte). Before trusting a backup, list what it covers against the live database list (`SHOW DATABASES` vs the script's list), exclude backup/scratch tables by pattern, export dictionaries as schema only, make 'unchanged' a reference not a copy, and run a restore drill of one partition of the most important table into scratch with a row-count compare. Until the nightly covers a database, in-database repair copies are its only spare: do not drop them first. Refines [L-ENV-038](../environment-ops/L-ENV-038.md).

# Evidence

Scope 2 of 6 databases; red 8 nights running; over a terabyte of cloud sets; 0 restore drills ever run (measured 2026-10-29)[^evidence]

[^evidence]: Field evidence
