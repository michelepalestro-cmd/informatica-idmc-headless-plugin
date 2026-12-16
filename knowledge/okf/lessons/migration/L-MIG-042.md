---
type: "IDMC Lesson"
title: "Repoint callers with a flip tool: remap by id, block unmapped ids, back up, write in place"
description: "Offer `status | plan | apply --group <g> --execute | rollback --backup <ts> --execute`."
tags: ["migration", "process"]
x-idmc-id: "L-MIG-042"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repoint callers with a flip tool: remap by id, block unmapped ids, back up, write in place

Offer `status | plan | apply --group <g> --execute | rollback --backup <ts> --execute`. Remap v2 ids by the source org prefix and v3 ids from the id map, never by name; swap host literals most specific first; refuse any file that would keep an unmapped source id; render a whole group first (all-or-nothing), back each file up with an UNDO log and a manifest, and write in place (same inode, because bind-mounted files keep the old inode otherwise). Comment out crons whose target side is not ready, rebuild and recreate services at an idle moment, verify (org id, agent, services), and read secrets from 0600 files at apply time without printing them.

# Evidence

verify passed per group; smoke 7/7 (2026-09-28)[^evidence]

[^evidence]: Field evidence
