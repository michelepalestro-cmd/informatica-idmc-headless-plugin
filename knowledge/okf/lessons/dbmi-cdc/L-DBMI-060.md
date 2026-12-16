---
type: "IDMC Lesson"
title: "Create and run a File Ingestion (Mass Ingestion Files) task headless: POST /mftsaas/api/v1/mitasks, then POST job"
description: "All calls go to `https://<pod>.<domain>.informaticacloud.com/mftsaas/api/v1/` with the session header."
tags: ["dbmi-cdc", "recipe"]
x-idmc-id: "L-DBMI-060"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create and run a File Ingestion (Mass Ingestion Files) task headless: POST /mftsaas/api/v1/mitasks, then POST job

All calls go to `https://<pod>.<domain>.informaticacloud.com/mftsaas/api/v1/` with the session header. Create with `POST mitasks`. The body needs: `sourceType` CONNECTION with `sourceConnection {id, type: "Azure Blob"}`; `targetType` LOCAL_FOLDER with `targetConnection {type: "local"}` (case matters); `sourceParameters` as a map of STRINGS {filePatternFilter: "true", filePattern, filePatternType: WILDCARD, blobSourceLocation: "<container name>"} (not "/": with "/" the first run failed at listing, see the companion Blob Storage V3 File Ingestion lesson); `targetParameters` {targetDirectory, fileExistsAction: OVERWRITE}; `agentGroupId` = the runtime; and `location` {projectId, projectName, folderId, folderName}. Set the location at create time, because a later PUT refuses to change it. Run with `POST job` {"taskId": <id>}. The errors name the missing field, so iterate from a partial body (as with connections, [L-CONN-002](../connections/L-CONN-002.md)). The runtime needs the Mass Ingestion-Files service and the source connector selected (selections PUT, [L-CAI-066](../cai/L-CAI-066.md)). That PUT rolls the agent's services for a few minutes, so start no runs on that agent meanwhile. Use the task as a taskflow step that lands cloud-storage files on the agent before a mapping that needs local files. Proven with a Blob storage source and an agent-folder target.

# Evidence

a File Ingestion task created headless in its target folder and run as a taskflow step; the storage file mirrored to the agent folder and the next mapping read it (2026-10-26)[^evidence]

[^evidence]: Field evidence
