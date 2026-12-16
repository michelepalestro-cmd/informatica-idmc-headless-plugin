---
type: "IDMC Lesson"
title: "The CDI SharePoint Online connector can WRITE files: a document-library INSERT row = folder (ServerRelativeUrl) + file name (Name); the bytes come from Attachment_File_Path on the agent"
description: "Read from the connector's own runtime adapter (SharePointInsert / CreateFolder / AttachFileToFolder): for a document library target, each INSERT row needs ServerRelativeUrl = the folder's server-relative URL (created wi…"
tags: ["connections", "route"]
x-idmc-id: "L-CONN-107"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CDI SharePoint Online connector can WRITE files: a document-library INSERT row = folder (ServerRelativeUrl) + file name (Name); the bytes come from Attachment_File_Path on the agent

Read from the connector's own runtime adapter (SharePointInsert / CreateFolder / AttachFileToFolder): for a document library target, each INSERT row needs ServerRelativeUrl = the folder's server-relative URL (created with /_api/web/folders when missing) and Name (Title is accepted as a fallback) = the file name; the connector opens <connection Attachment_File_Path>/<Name> on the Secure Agent and posts it to GetFolderByServerRelativeUrl('<folder>')/Files/add(url='<Name>'). There is no overwrite parameter, so a name that already exists fails: version names upstream (<title> (v2).pdf) or move the old folder aside before a re-run. For a plain list the same INSERT creates an item (Title) and, with Attachments=true, attaches the file to it. Declare only the fields you map (ServerRelativeUrl, Name) on the target. The bytes must be on the agent before the session starts: stage them in the mapping task's pre-processing command (one command, exit 1 on failure so the task fails visibly), and give the write connection its own Attachment_File_Path (the read side downloads into the same attribute). Newer evidence: [L-CONN-140](../connections/L-CONN-140.md).

# Evidence

adapter 10.4.x read from its runtime jar (method-level string/call dump); a mapping CRM files -> Expression -> library target imports and validates; the write itself waits on the write-scope grant (L-CONN-111)[^evidence]

[^evidence]: Field evidence
