---
type: "IDMC Lesson"
title: "Native PostgreSQL connection body (and its drifting key names)"
description: "`type:\"TOOLKIT_CCI\"`, `instanceName:\"PostgreSQL\"`, connector GUID `com.informatica.adapter.postgres`."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-027"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Native PostgreSQL connection body (and its drifting key names)

`type:"TOOLKIT_CCI"`, `instanceName:"PostgreSQL"`, connector GUID `com.informatica.adapter.postgres`. The parameter set on a September 2026 connection was `hostName`, `port`, `database`, `userName`, `password`, `authenticationType`, `encryptionMethod`, plus `agentId`, `agentGroupId` and `orgId`; there is no schema parameter (do not send `schemaName`). Earlier proven bodies also sent `encryptionMethod:"noEncryption"`, `tlsv1_2:false`, `sslv3:false`, `validateServerCertificate:false`. The accepted `authenticationType` value and user key drifted between connector builds and pods: `Database` ('Basic' rejected as 'not a valid choice', June), `UserIdPassword` with `userName` (a DataDirect driver rename; `user` gave an NPE 'error [null]', July), and `Standard` with `user` and both `databaseName` and `database` (another pod, July). Copy the key set from a UI-created or working connection of the same type ([L-CONN-003](../connections/L-CONN-003.md)).

# Evidence

Native PostgreSQL connections tested 200 on four orgs (2026-06-27, 2026-07-07, 2026-07-26, 2026-09-23)[^evidence]

[^evidence]: Field evidence
