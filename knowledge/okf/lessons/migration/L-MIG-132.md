---
type: "IDMC Lesson"
title: "On an import poll timeout or an interrupted call, never start a second import: read the job back first"
description: "An import is an asynchronous job (L-MIG-011): when the poll times out, the client is killed or the start call fails without a clear answer, the job may still be running or may already have committed."
tags: ["migration", "process"]
x-idmc-id: "L-MIG-132"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# On an import poll timeout or an interrupted call, never start a second import: read the job back first

An import is an asynchronous job ([L-MIG-011](../migration/L-MIG-011.md)): when the poll times out, the client is killed or the start call fails without a clear answer, the job may still be running or may already have committed. Read it back with `GET /public/core/v3/import/<jobId>` (and `?expand=objects`, `/log`) until it leaves IN_PROGRESS, QUEUED or NOT_STARTED, and act on that state. Treat anything but SUCCESSFUL as not promoted. Starting a second import of the same package doubles the work and, with OVERWRITE, can replace objects the first job already landed. `idmc_export_import.py` exits 1 and prints the `status <jobId>` command for every outcome but SUCCESSFUL.

# Evidence

Rule drawn from the async import job (L-MIG-011) and from interrupted calls that had already run (L-CLEAN-017); the toolkit enforces it (2026-11-20)[^evidence]

[^evidence]: Field evidence
