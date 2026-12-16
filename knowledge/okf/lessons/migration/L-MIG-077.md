---
type: "IDMC Lesson"
title: "A package cloned from an export still carries the source objects' GUIDs: give the mapping and task fresh ones"
description: "A v3 export lists each object with its live GUID (exportMetadata objectGuid, mappingTemplate assetFrsGuid, the task's mapping reference)."
tags: ["migration", "gotcha", "500"]
x-idmc-id: "L-MIG-077"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A package cloned from an export still carries the source objects' GUIDs: give the mapping and task fresh ones

A v3 export lists each object with its live GUID (exportMetadata objectGuid, mappingTemplate assetFrsGuid, the task's mapping reference). A clone built from it under a new name and path imported as a new object in the cases seen, but the GUIDs still point at the source objects, so a clone of a still-existing object risks landing on it. Replace the mapping and task GUIDs with fresh 22-character ids everywhere they occur (outer files and the files inside the DTEMPLATE/MTT zips), then check that none of the old ones is left. When the template package listed its Project or Folder twice and both entries now carry the same id, the upload fails before anything is imported: 500 MigrationSvc_002 'Duplicate key <id> (attempted merging values ObjectInfo...)'. Keep one exportedObjects entry per (objectType, objectGuid).

# Evidence

3 parse mappings + 1 pickup cloned into a new project: the template GUIDs were live objects; after the swap 0 left, the source objects' update times unchanged; one upload refused with Duplicate key until the entries were deduplicated[^evidence]

[^evidence]: Field evidence
