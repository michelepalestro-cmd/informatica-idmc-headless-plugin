---
type: "IDMC Lesson"
title: "Swapping a mapping's connection: edit the GUID in place and do not add the new connection to objectRefs"
description: "IDMC GUIDs are 22 characters, so a connection GUID can be swapped in place inside a mapping entry (for example `bin/@3.bin`) without shifting offsets; recompute the path-keyed checksum lines of the changed entries and l…"
tags: ["migration", "gotcha"]
x-idmc-id: "L-MIG-020"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-19"}]
stale_after: "2026-12-17"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Swapping a mapping's connection: edit the GUID in place and do not add the new connection to objectRefs

IDMC GUIDs are 22 characters, so a connection GUID can be swapped in place inside a mapping entry (for example `bin/@3.bin`) without shifting offsets; recompute the path-keyed checksum lines of the changed entries and leave the GUID-keyed lines alone. Adding the new connection's GUID to `objectRefs` when that connection is not in the package breaks the import with `MigrationSvc_031`; the swapped GUID resolves in the target at import time.

# Evidence

the clone imported with checksumValid true and ran 52/52 rows into a different warehouse type (2026-08-19)[^evidence]

[^evidence]: Field evidence
