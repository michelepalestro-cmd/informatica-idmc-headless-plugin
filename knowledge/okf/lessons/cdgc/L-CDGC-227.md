---
type: "IDMC Lesson"
title: "Stitch a mapping that reads an agent-folder copy of object storage onto the storage catalog source: mirror the account/container path, MERGE onto the StorageAccount root"
description: "Sometimes a mapping reads files that a copy step (a File Ingestion task or a pre-processing command) puts in a Secure Agent folder."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-227"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stitch a mapping that reads an agent-folder copy of object storage onto the storage catalog source: mirror the account/container path, MERGE onto the StorageAccount root

Sometimes a mapping reads files that a copy step (a File Ingestion task or a pre-processing command) puts in a Secure Agent folder. The IICS catalog source then names the flat-file reference after that directory ([L-CDGC-160](../cdgc/L-CDGC-160.md)). A MERGE of a reference such as `_home_<user>_inbox` onto the storage source's Container root put the nodes under the storage source at `<storage-account>/<container>/home/<user>/inbox/<file>`. They looked like storage, but no scanned blob sat at that path, so the mapping's input stayed a node with no upstream. Make the paths equal instead. Have the copy step write to a directory named `/<storage-account>/<container>/`, and point the flat-file connection there. The reference is then `_<storage-account>_<container>`, and its file paths `<storage-account>/<container>/<file>` equal the scanned blobs' paths. MERGE it onto the StorageAccount root, as for a flat-file folder onto a File System FileServer: `POST .../ccgf-contentv2/api/v1/assignment/connectionAssignment?operationType=MERGE` with targetRootAsset `{"externalId": "<storageSourceId>://<storage-account>~com.infa.odin.models.file.azureblob.StorageAccount", "origin": "<storageSourceId>", "isCaseSensitive": false, "location": "<storageSourceId>://<storageSourceId>/<storage-account>"}`. The Azure Blob Storage catalog source (connection type Microsoft Azure Blob Storage V3, scanned on a Secure Agent) catalogs StorageAccount > Container > files, with files as class com.infa.odin.models.file.flat.FlatFile. Proven on Azure Blob. Other object stores whose scanner roots at an account or bucket should match paths the same way (untested).

# Evidence

The MERGE onto the Container left the mapping's input with no upstream. With the mirrored directory and the StorageAccount MERGE, the lineage read Salesforce -> Azure Blob -> mapping -> table -> view -> dashboard and passed an automated order check (2026-10-26)[^evidence]

[^evidence]: Field evidence
