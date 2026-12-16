---
type: "IDMC Lesson"
title: "`session_replication_role=replica` silences triggers, but CDC still captures the change"
description: "A bulk fix run in one transaction with `SET session_replication_role = replica` suppresses ordinary triggers (for example `pg_notify` relays that would flood a real-time integration), while the changes are still written…"
tags: ["dbmi-cdc", "gotcha", "590"]
x-idmc-id: "L-DBMI-027"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# `session_replication_role=replica` silences triggers, but CDC still captures the change

A bulk fix run in one transaction with `SET session_replication_role = replica` suppresses ordinary triggers (for example `pg_notify` relays that would flood a real-time integration), while the changes are still written to WAL and captured by logical CDC within the normal latency. Take backups and an undo script first. Pre-flight before any bulk UPDATE on a CDC source table: list its triggers (`SELECT tgname, pg_get_triggerdef(t.oid) FROM pg_trigger t JOIN pg_class c ON c.oid = t.tgrelid WHERE c.relname IN ('<table>', ...) AND NOT tgisinternal`); a per-row `pg_notify` trigger feeding a real-time relay would turn a ~590-row key backfill into ~590 CAI-to-SaaS upserts. Then, in ONE explicit transaction: `SET LOCAL session_replication_role = replica`; `SHOW session_replication_role` and abort unless it returns `replica` (SET LOCAL has no effect outside a transaction block, for example on an autocommit connection); create backup tables of the old values; run the UPDATE; commit. Setting the parameter needs a superuser (or a role granted SET on it); if the SET fails, roll back before changing anything, and keep an undo script that restores from the backup tables.

# Evidence

changes reached the warehouse in about 30 s without firing the relay (2026-09-28); a trigger inventory before a ~587-row backfill found a per-row NOTIFY trigger feeding the CAI relay, and the backfill was re-guarded with SET LOCAL plus a SHOW check (2026-10-01)[^evidence]

[^evidence]: Field evidence
