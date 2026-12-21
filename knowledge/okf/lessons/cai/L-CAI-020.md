---
type: "IDMC Lesson"
title: "Author CAI assets from scratch as repository-item XML inside a hand-built import package"
description: "Each asset is an `<aetgt:getResponse>` wrapping one `<types1:Item>` with Name, MimeType, Description, VersionLabel `1.0`, State `CURRENT`, Entry (the asset XML itself), GUID (22 random alphanumerics) and DisplayName."
tags: ["cai", "overturned"]
x-idmc-id: "L-CAI-020"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Author CAI assets from scratch as repository-item XML inside a hand-built import package

Each asset is an `<aetgt:getResponse>` wrapping one `<types1:Item>` with Name, MimeType, Description, VersionLabel `1.0`, State `CURRENT`, Entry (the asset XML itself), GUID (22 random alphanumerics) and DisplayName. Package the files as `Explore/<project>/<folder>/<name>.<TYPE>.xml`, add the real `<folder>.Folder.json` and `<project>.Project.json` copied from any genuine export of an object in that folder, an `exportMetadata.v2.json` that lists the folder, the project and each asset (`objectGuid`, `objectName`, `objectType`, `path`, `metadata.objectRefs` = dependency GUIDs, `additionalInfo.documentState: VALID`), `exportPackage.chksum` and a contents CSV. Import with OVERWRITE and `includeObjects:[<guids>]`, then publish in dependency order. Persist the GUIDs so a rebuild overwrites the same assets. Supersedes [L-CAI-100](../cai/L-CAI-100.md) and [L-CAI-101](../cai/L-CAI-101.md).

# Evidence

connector, connection and seven processes imported SUCCESSFUL and published (2026-09-25); the same assets migrated and published in a second org (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-100](../cai/L-CAI-100.md)
* [L-CAI-101](../cai/L-CAI-101.md)
