---
type: "IDMC Lesson"
title: "File Ingestion from Azure Blob Storage V3: set blobSourceLocation to the container name; '/' fails with 'Listing files failed: Unable to connect'"
description: "A File Ingestion and Replication task read from an Azure Blob Storage V3 connection that names the container and wrote to a local folder on a Secure Agent."
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# File Ingestion from Azure Blob Storage V3: set blobSourceLocation to the container name; '/' fails with 'Listing files failed: Unable to connect'

A File Ingestion and Replication task read from an Azure Blob Storage V3 connection that names the container and wrote to a local folder on a Secure Agent. With `sourceParameters.blobSourceLocation` = `/` its first run failed at listing with 'Listing files failed: Unable to connect', although the connection tested fine. With `blobSourceLocation` = the container name, every later run was SUCCESS. The task reads back as JSON: `sourceType` CONNECTION, `sourceConnection` {id, type 'Azure Blob'}, `targetConnection` {type 'local'}, `sourceParameters` (string values) {filePattern such as `*.pdf`, filePatternType WILDCARD, filePatternFilter, includeSubfolder, blobSourceLocation, batchSize, fileStability, checkDuplicate}, `targetParameters` {targetDirectory, fileExistsAction OVERWRITE}, `agentGroupId`, `filePickupOption` PATTERN. The runtime needs the Mass Ingestion Files service and the Blob V3 connector, and a selections PUT rolls the engines for a few minutes ([L-AGENT-042](../agent/L-AGENT-042.md)). To move the task between folders, FRS MoveEntities works (200).

# Evidence

Run 1 failed at listing with '/'; runs 2-5 SUCCESS with the container name, 2 files each; the task moved to an archive folder and back with MoveEntities 200 (2026-10-26)[^evidence]

[^evidence]: Field evidence
