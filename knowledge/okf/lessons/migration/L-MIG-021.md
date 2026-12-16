---
type: "IDMC Lesson"
title: "Anatomy of a v3 export package"
description: "Object files sit under `Explore/<project>/<folder>/<name>.<TYPE>.<ext>`: `.DBMI_TASK.dat` and `.TOOL_CONNECTION.dat` are plain JSON; CAI assets are `.PROCESS.xml`, `.AI_CONNECTION.xml` and `.AI_SERVICE_CONNECTOR.xml`; a…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-021"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anatomy of a v3 export package

Object files sit under `Explore/<project>/<folder>/<name>.<TYPE>.<ext>`: `.DBMI_TASK.dat` and `.TOOL_CONNECTION.dat` are plain JSON; CAI assets are `.PROCESS.xml`, `.AI_CONNECTION.xml` and `.AI_SERVICE_CONNECTOR.xml`; a mapping is a nested `<name>.DTEMPLATE.zip` holding `mappingTemplate.json`, `fileRecord.json`, `bin/@<n>.bin` and `metadata.meta`. Dependencies sit under `SYS/` (`<conn>.Connection.zip`, `<re>.AgentGroup.zip`), next to `<folder>.Folder.json` and `<project>.Project.json`. `exportMetadata.v2.json` lists `exportedObjects[]` (`objectGuid`, `objectName`, `objectType`, `path`, `metadata.objectRefs`, `additionalInfo`, and `repoInfo.repoHandle` = the v2 id), `exportPackage.chksum` holds the hashes, and a CSV lists the objects.

# Evidence

packages inspected and generated (2026-07-06 to 2026-09-29)[^evidence]

[^evidence]: Field evidence
