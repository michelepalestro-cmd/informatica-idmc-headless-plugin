---
type: "IDMC Lesson"
title: "Ad-hoc managed file transfer without a task: mftsaas sendfiles / receivefiles on an Advanced FTP/FTPS/SFTP or AS2 connection"
description: "`POST <serverUrl>/mftsaas/api/v1/sendfiles/<connId>` {targetConnectionType (Advanced FTP V2 | Advanced FTPS V2 | Advanced SFTP V2 | AS2), srcDirectoryPath, tgtDirectoryPath (default '/'), srcFilePattern (regex allowed),…"
tags: ["dbmi-cdc", "route"]
x-idmc-id: "L-DBMI-067"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Ad-hoc managed file transfer without a task: mftsaas sendfiles / receivefiles on an Advanced FTP/FTPS/SFTP or AS2 connection

`POST <serverUrl>/mftsaas/api/v1/sendfiles/<connId>` {targetConnectionType (Advanced FTP V2 | Advanced FTPS V2 | Advanced SFTP V2 | AS2), srcDirectoryPath, tgtDirectoryPath (default '/'), srcFilePattern (regex allowed), deleteSourceFiles} pushes agent-side files to the remote server. `POST <serverUrl>/mftsaas/api/v1/receivefiles/<connId>` {sourceConnectionType, srcDirectoryPath (default '/'), tgtDirectoryPath, srcFilePattern, processFilesRecursively, afterFilePickupAction KEEP|DELETE|RENAME (needs suffix)|ARCHIVE (needs dir), skipDuplicateFiles, whenFileExists rename|overwrite|skip|stop|error} pulls them. Both return a runId; poll `GET <serverUrl>/mftsaas/api/v1/job/<runId>/status`. No file ingestion task is needed.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
