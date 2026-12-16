---
type: "IDMC Lesson"
title: "What the CDI SharePoint Online connector reads: one object per list or library, root rows, and a recursive download of every file"
description: "Objects are one per SharePoint list or document library, hidden system lists included; there is no site, version, permission or list-catalog object."
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-102"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What the CDI SharePoint Online connector reads: one object per list or library, root rows, and a recursive download of every file

Objects are one per SharePoint list or document library, hidden system lists included; there is no site, version, permission or list-catalog object. Reading a document library returns one row per folder or file at the library root with 12 properties (TimeCreated, TimeLastModified, UniqueId, ServerRelativeUrl, Name, ProgID, WelcomePage, IsWOPIEnabled, Exists, ExistsWithException, ExistsAllowThrowForPolicyFailures, ItemCount, which is empty for files); size, ETag, version label, author, editor and content type are not exposed. The same read downloads every file of the library, recursively, to the connection's Attachment_File_Path, which must already exist and be writable by the agent user; Preserve Directory Structure = YES keeps the library tree. Preview Data shows only the root rows and ignores the advanced properties. As a source: single object or parameter, filter yes, sort no; as a target: Insert, Update, Upsert, Delete, Data Driven; lookups (cached and uncached) use the read settings.

# Evidence

a run that landed the library's root rows and downloaded all 27 documents (sizes matching the library); field list and capabilities read from the designer[^evidence]

[^evidence]: Field evidence
