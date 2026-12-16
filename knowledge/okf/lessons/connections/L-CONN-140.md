---
type: "IDMC Lesson"
title: "SharePoint Online document-library write: the connector does not create a missing folder; the upload fails '<path> :Error 404 Not Found'"
description: "A mapping writing files to a document library (ServerRelativeUrl = target folder, Name = file, bytes from the connection's Attachment_File_Path on the agent, L-CONN-107) staged the files correctly but failed with `[FATA…"
tags: ["connections", "gotcha", "404"]
x-idmc-id: "L-CONN-140"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SharePoint Online document-library write: the connector does not create a missing folder; the upload fails '<path> :Error 404 Not Found'

A mapping writing files to a document library (ServerRelativeUrl = target folder, Name = file, bytes from the connection's Attachment_File_Path on the agent, [L-CONN-107](../connections/L-CONN-107.md)) staged the files correctly but failed with `[FATAL] /sites/<site>/Shared Documents/<folder>/<subfolder> :Error 404 Not Found` because the sub-folder did not exist. The writer posts to GetFolderByServerRelativeUrl(...)/Files/add and does not create the path. Create every target folder first (SharePoint REST `/_api/web/folders`, Microsoft Graph, or a pre-processing step) and make the folder names deterministic from the data. Refines [L-CONN-107](../connections/L-CONN-107.md).

# Evidence

Task 1b: files staged on the agent, upload FAILED 404 for a not-yet-created per-solicitation folder (2026-10-13); later runs after the folders existed transferred every version at the Salesforce file sizes[^evidence]

[^evidence]: Field evidence
