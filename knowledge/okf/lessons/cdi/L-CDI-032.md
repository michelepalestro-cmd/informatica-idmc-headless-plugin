---
type: "IDMC Lesson"
title: "From-scratch import packages are accepted when metadata and checksums are right"
description: "A package you build yourself imports fine if it has: - the object files under `Explore/<project>/<folder>/`; - the real `<folder>.Folder.json` and `<project>.Project.json`, copied from any genuine export in that folder,…"
tags: ["cdi", "overturned", "400"]
x-idmc-id: "L-CDI-032"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# From-scratch import packages are accepted when metadata and checksums are right

A package you build yourself imports fine if it has: - the object files under `Explore/<project>/<folder>/`; - the real `<folder>.Folder.json` and `<project>.Project.json`, copied from any genuine export in that folder, or `exportedObjects` entries with the real project and folder GUIDs; - an `exportMetadata.v2.json` listing folder, project and each object (`objectGuid`, `objectName`, `objectType`, `path`, `metadata.objectRefs`, `additionalInfo`); - a correct `exportPackage.chksum`. `400 MigrationSvc_030` is what an empty or invalid multipart gets.

# Evidence

generated mapping, CAI and taskflow packages imported SUCCESSFUL, `checksumValid:true`[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDI-181](../cdi/L-CDI-181.md)
