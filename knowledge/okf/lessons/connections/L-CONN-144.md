---
type: "IDMC Lesson"
title: "GET /api/v2/connector/metadata?connectorName= matches by name prefix and returns an array"
description: "`GET /api/v2/connector/metadata?connectorName=<name>` (e.g."
tags: ["connections", "fact"]
x-idmc-id: "L-CONN-144"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# GET /api/v2/connector/metadata?connectorName= matches by name prefix and returns an array

`GET /api/v2/connector/metadata?connectorName=<name>` (e.g. `SqlServer`, `Amazon S3 v2`) matches by prefix and returns an array of `connectorMetadata`, so check for several hits and pick the exact `name`; `attributes[].list` is a string array. CCI connectors return a single `agentGroupId` attribute plus `cciMeta`, a JSON-encoded string holding the real attribute definitions. `GET /api/v2/connector` also returns `orgId`, `description`, `updateTime`, `pluginId`, `guid`, `sdkType` and `displayName`, often without `type` or `publisher`. Refines [L-CONN-016](../connections/L-CONN-016.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
