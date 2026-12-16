---
type: "IDMC Lesson"
title: "Git-based CAI CI/CD: snapshot, build once, back up the target, import, publish"
description: "Snapshot: export the project (list query `location==<project>`), unzip and expand nested zips into `src/`, delete the generated `*.zip`, `exportMetadata.v2.json`, `exportPackage.chksum` and contents CSV, clean `src/` fi…"
tags: ["migration", "pattern"]
x-idmc-id: "L-MIG-119"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Git-based CAI CI/CD: snapshot, build once, back up the target, import, publish

Snapshot: export the project (list query `location==<project>`), unzip and expand nested zips into `src/`, delete the generated `*.zip`, `exportMetadata.v2.json`, `exportPackage.chksum` and contents CSV, clean `src/` first so deletions and renames show in git, regenerate the publish list, commit. Build: copy `src/` to a work dir, apply per-environment transforms, re-zip nested objects and rebuild the package (metadata and checksums regenerated). Deploy per environment: export the target's current state as a backup artifact first, import, then publish from an ordered list. Build the package once and promote the same file from test to prod.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
