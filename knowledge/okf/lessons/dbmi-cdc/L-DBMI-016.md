---
type: "IDMC Lesson"
title: "A slot used by a polling DBMI job shows `active=f` between cycles; never drop a live slot"
description: "DBMI polls its slot, so `pg_replication_slots.active` is false between cycles while `confirmed_flush_lsn` keeps advancing and retained WAL stays small."
tags: ["dbmi-cdc", "law"]
x-idmc-id: "L-DBMI-016"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A slot used by a polling DBMI job shows `active=f` between cycles; never drop a live slot

DBMI polls its slot, so `pg_replication_slots.active` is false between cycles while `confirmed_flush_lsn` keeps advancing and retained WAL stays small. Judge a slot by its lag and by end-to-end freshness, never by the active flag. Cleanup scripts must refuse to drop a slot unless its job is known to be undeployed for good; after a cutover that reused a slot, that slot is the live one.

# Evidence

10-second slot samples showed lag 0 bytes at nearly every sample while active=f (2026-09-28); the host cleanup script was made check-only (2026-09-29)[^evidence]

[^evidence]: Field evidence
