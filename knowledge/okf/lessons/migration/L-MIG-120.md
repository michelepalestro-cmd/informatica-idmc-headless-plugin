---
type: "IDMC Lesson"
title: "Vendor-CLI workspace layout: per-object sidecar JSON and .nzip folders for nested zips"
description: "The old IICS Asset Management CLI (`iics extract`) writes each object file plus a hidden sidecar `.<name>.<TYPE>.json` holding that object's `exportedObjects` entries and its dependencies' entries; `iics package -w <wor…"
tags: ["migration", "fact"]
x-idmc-id: "L-MIG-120"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Vendor-CLI workspace layout: per-object sidecar JSON and .nzip folders for nested zips

The old IICS Asset Management CLI (`iics extract`) writes each object file plus a hidden sidecar `.<name>.<TYPE>.json` holding that object's `exportedObjects` entries and its dependencies' entries; `iics package -w <workspace> -f <list>` rebuilds `exportMetadata.v2.json` and the checksums from these sidecars. Nested zips (DTEMPLATE, MTT, SYS Connection and AgentGroup) are kept expanded as `<name>.<TYPE>.zip.nzip/` folders by a helper. `<folder>.Folder.json` and `<project>.Project.json` are OData FRS entity dumps (`"type":"OData.frs.Folder"`, `"id":"Folders(<guid>)"`). Package lists name `Explore/<project>.Project` or `Explore/<project>/<folder>.Folder`; publish lists name `Explore/<project>/<folder>/<name>.<TYPE>` without `.xml`.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
