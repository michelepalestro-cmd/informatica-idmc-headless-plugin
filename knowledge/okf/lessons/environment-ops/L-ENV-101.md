---
type: "IDMC Lesson"
title: "A data volume mounted with 'nofail' can silently miss the boot: the database then starts on an empty directory and the data looks gone"
description: "After a power cycle, systemd skipped the data volume's mount because the LVM volume was not active in time ('nofail' turns a failed mount into a silent skip), so the database container's bind mount <mount>/<db-dir> reso…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-101"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-01"}]
stale_after: "2026-11-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A data volume mounted with 'nofail' can silently miss the boot: the database then starts on an empty directory and the data looks gone

After a power cycle, systemd skipped the data volume's mount because the LVM volume was not active in time ('nofail' turns a failed mount into a silent skip), so the database container's bind mount <mount>/<db-dir> resolved to an empty directory on the root disk. The database came up healthy but with missing databases and empty tables; the real files were intact on the unmounted volume. Diagnose with `findmnt <mount>` (no output = not mounted) and a read-only mount of the device elsewhere to confirm the size; recover by stopping the writers and the database, `mount <mount>` (the empty shadow directory is hidden under the mountpoint, nothing is deleted), then starting the database before the writers. Prevent it: replace `nofail` with an ordering dependency (`x-systemd.before=docker.service` plus `RequiresMountsFor=<mount>` on docker.service, [L-ENV-032](../environment-ops/L-ENV-032.md)) or a pre-start check that refuses to start the database when the mount is absent. A Secure Agent reading that database through JDBC sees empty tables, not an error. Refines [L-ENV-032](../environment-ops/L-ENV-032.md).

# Evidence

Database reported 0 rows on a 209,657-row table and missing databases after a power-on; the unmounted volume held about 63 GB; one remount restored every count (2026-08-01)[^evidence]

[^evidence]: Field evidence
