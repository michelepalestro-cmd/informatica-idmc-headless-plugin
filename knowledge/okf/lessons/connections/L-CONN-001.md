---
type: "IDMC Lesson"
title: "Create connections with type TOOLKIT_CCI and the connector name in instanceName"
description: "`POST <serverUrl>/api/v2/connection`, headers `icSessionId` and `Content-Type: application/json`, body `{\"@type\":\"connection\",\"name\":\"<name>\",\"type\":\"TOOLKIT_CCI\",\"instanceName\":\"<connector name exactly as Administrator…"
tags: ["connections", "route", "403", "APP_10519"]
x-idmc-id: "L-CONN-001"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-12"}]
stale_after: "2027-01-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create connections with type TOOLKIT_CCI and the connector name in instanceName

`POST <serverUrl>/api/v2/connection`, headers `icSessionId` and `Content-Type: application/json`, body `{"@type":"connection","name":"<name>","type":"TOOLKIT_CCI","instanceName":"<connector name exactly as Administrator shows it>","runtimeEnvironmentId":"<reId>","connParams":{...}}` (some proven bodies also carry the connector GUID, `agentId`, `agentGroupId` and `orgId`). The `type` is never the connector name: `"PostgreSQL"`, `"ClickHouse"` or a shortName such as `"PostgreSQLadapter"` return 403 APP_10519 'The connection type is not valid', which is easily misread as a licensing problem. A short type string alone fails; the full body works. Read the object back after the create. Exception: a SharePoint Online connection needs type TOOLKIT ([L-CONN-128](../connections/L-CONN-128.md)).

# Evidence

200 on three orgs and several connectors (2026-06-27, 2026-07-26, 2026-09-12); APP_10519 for flat bodies[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CONN-076](../connections/L-CONN-076.md)
