---
type: "IDMC Lesson"
title: "An unconsumed slot pins WAL: create it at the switch, cap retention, watch the lag"
description: "A logical slot that no job consumes keeps WAL until `max_slot_wal_keep_size` is reached, and then the slot is invalidated."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-014"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An unconsumed slot pins WAL: create it at the switch, cap retention, watch the lag

A logical slot that no job consumes keeps WAL until `max_slot_wal_keep_size` is reached, and then the slot is invalidated. Create a migration's new slot only right before the switch (a slot created days early can fill a nearly full disk), and expect a stopped job's slot to start retaining WAL. Check with `SELECT slot_name, active, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), confirmed_flush_lsn)) FROM pg_replication_slots;`. Newer evidence: [L-DBMI-064](../dbmi-cdc/L-DBMI-064.md).

# Evidence

disk about 95% full during planning; retention capped at 8 GB (2026-09-26 to 2026-09-28)[^evidence]

[^evidence]: Field evidence
