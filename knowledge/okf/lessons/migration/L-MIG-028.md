---
type: "IDMC Lesson"
title: "MigrationSvc_031 on a mapping import: rule out package defects, then treat it as transient"
description: "A mapping package can upload (200 `checksumValid:true`) and still fail on start with 500 `MigrationSvc_031 ..."
tags: ["migration", "error", "500"]
x-idmc-id: "L-MIG-028"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-08-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MigrationSvc_031 on a mapping import: rule out package defects, then treat it as transient

A mapping package can upload (200 `checksumValid:true`) and still fail on start with 500 `MigrationSvc_031 ... type [DTEMPLATE] ... An error occurred while loading the mapping`. In July a known-good, already-live package failed identically, which pointed at a transient service fault (retry later or open a support case); later clones and synthesized mappings imported fine. The same code also comes from package defects (a dangling objectRef, another failing object, a TOOL_CONNECTION), so check those first.

# Evidence

85-124 July failures with 0 recoveries, then clean DTEMPLATE imports (2026-08-19, 2026-09-29)[^evidence]

[^evidence]: Field evidence
