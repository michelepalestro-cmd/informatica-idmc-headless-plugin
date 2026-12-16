---
type: "IDMC Lesson"
title: "v2 connection reads: search by uiType and runtime, source/target by name with searchPattern, runtime-attribute metadata"
description: "`GET /api/v2/connection/search?uiType=<type>&runtimeEnvironmentId=<reId>` (or `&agentId=`) lists the connections of a type usable by that runtime."
tags: ["connections", "route", "403", "APP_13405"]
x-idmc-id: "L-CONN-143"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 connection reads: search by uiType and runtime, source/target by name with searchPattern, runtime-attribute metadata

`GET /api/v2/connection/search?uiType=<type>&runtimeEnvironmentId=<reId>` (or `&agentId=`) lists the connections of a type usable by that runtime. `GET /api/v2/connection/{source|target}/<connId>` and `/{source|target}/name/<url-encoded name>` take `searchPattern` (case-insensitive substring, applied server-side) and return `connListItem` objects (`id`, `name`), at most 200 per request. `GET /api/v2/connection/{source|target}/<connId>/metadata` returns `runtimeAttribute` objects (`name`, `uniqueName`, `dataType`, `defaultValue`, `label`, `mandatory`, `maxLength`, `sessionVarAllowed`, `possibleValues[]`); a connector without runtime attributes answers 403 `APP_13405` 'The connection has no object.'. With `Accept: application/json` all of these return JSON although the TPN docs show XML. Refines [L-CONN-016](../connections/L-CONN-016.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
