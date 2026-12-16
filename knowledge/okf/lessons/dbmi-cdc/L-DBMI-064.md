---
type: "IDMC Lesson"
title: "Unused logical replication slots on a CDC source fill its disk: find which slot the live CDC job uses before dropping the rest"
description: "On a demo PostgreSQL host that fed Database Ingestion CDC, leftover replication slots from earlier tasks kept retaining WAL: about 700 MB, which pushed the data disk to 92% against an 85% rule."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Unused logical replication slots on a CDC source fill its disk: find which slot the live CDC job uses before dropping the rest

On a demo PostgreSQL host that fed Database Ingestion CDC, leftover replication slots from earlier tasks kept retaining WAL: about 700 MB, which pushed the data disk to 92% against an 85% rule. Before dropping anything, map each slot in pg_replication_slots to a running CDC task (a polling job's slot shows active=f between cycles, [L-DBMI-016](../dbmi-cdc/L-DBMI-016.md)), drop only the orphans, and set max_slot_wal_keep_size so a forgotten slot cannot fill the disk again ([L-DBMI-014](../dbmi-cdc/L-DBMI-014.md)). Include a slot and disk check in every pre-demo checklist. Refines [L-DBMI-014](../dbmi-cdc/L-DBMI-014.md).

# Evidence

data disk 92% full; about 700 MB held by unused slots; left untouched pending a slot-to-task mapping (2026-10-12)[^evidence]

[^evidence]: Field evidence
