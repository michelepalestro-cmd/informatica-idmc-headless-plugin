---
type: "IDMC Lesson"
title: "Selective package build: keep closure and SYS refs in exportMetadata, match .dat files, regenerate checksum and contents CSV"
description: "To cut a subset out of a v3 export package: rebuild `exportMetadata.v2.json` from the selected objects plus their in-package `objectRefs` closure and container (Project/Folder) entries - keeping only the selected rows b…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-108"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Selective package build: keep closure and SYS refs in exportMetadata, match .dat files, regenerate checksum and contents CSV

To cut a subset out of a v3 export package: rebuild `exportMetadata.v2.json` from the selected objects plus their in-package `objectRefs` closure and container (Project/Folder) entries - keeping only the selected rows broke imports - and keep the `SYS/` Connection and AgentGroup refs of selected CDI assets; prune refs that point outside the kept set. Match each object to its file as `<path>/<name>.<TYPE>` + `.xml`, `.zip`, `.json` or `.dat` (Mass Ingestion types such as MI_TASK and MI_FILE_LISTENER serialize as `.dat`; missing that extension leaks unrelated MI files into the subset). Drop the old `exportPackage.chksum`, `exportMetadata.v2.json` and `ContentsofExportPackage_<name>.csv` and regenerate all three. Refines [L-MIG-019](../migration/L-MIG-019.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
