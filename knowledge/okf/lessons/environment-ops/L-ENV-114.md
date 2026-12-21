---
type: "IDMC Lesson"
title: "Repair 'backups' kept as tables inside the database pile up: hundreds of copy tables on a 91 % full disk"
description: "Every data repair lane took its own full copy of the partition it touched (`<table>_<partition>_<pass>_bak`, wave snapshots, pre-migration copies), and nobody dropped them, so one partition had six stacked copies and th…"
tags: ["environment-ops", "pattern"]
x-idmc-id: "L-ENV-114"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-29"}]
stale_after: "2027-02-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repair 'backups' kept as tables inside the database pile up: hundreds of copy tables on a 91 % full disk

Every data repair lane took its own full copy of the partition it touched (`<table>_<partition>_<pass>_bak`, wave snapshots, pre-migration copies), and nobody dropped them, so one partition had six stacked copies and the database disk reached 91 %. Policy that replaced it: two backups only, both off the server (a nightly set of every kept database, and one frozen baseline = the OLDEST copy of each repaired pair, in cold storage with a 90-day expiry); a repair takes a partition backup only for the minutes of its swap and drops it once verified, keeping a small field-level undo ledger (old value, new value per cell) for 90 days; a janitor drops any unregistered `_bak`/`_snap_`/`__pre_`/scratch table older than 7 days; every drop re-checks the table is unchanged since the inventory, unread for 7 days and referenced by no view. Mutations need free disk, so this matters before any large IDMC write.

# Evidence

Hundreds of copy tables (about a third of the disk) for about 150 table-partition pairs; keeping only the oldest per pair cut that to about a third; disk 91 % used (2026-10-29)[^evidence]

[^evidence]: Field evidence
