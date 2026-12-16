---
type: "IDMC Lesson"
title: "v2 connection update is replace-style: a partial body 403s on a missing name and unsent optional fields reset"
description: "`POST /api/v2/connection/<id>` with only the changed fields and no `Update-Mode: PARTIAL` header (L-CONN-142) answers 403 (missing `name`), and optional fields left out reset to defaults (for example a port of 0 came ba…"
tags: ["connections", "gotcha", "403"]
x-idmc-id: "L-CONN-145"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 connection update is replace-style: a partial body 403s on a missing name and unsent optional fields reset

`POST /api/v2/connection/<id>` with only the changed fields and no `Update-Mode: PARTIAL` header ([L-CONN-142](../connections/L-CONN-142.md)) answers 403 (missing `name`), and optional fields left out reset to defaults (for example a port of 0 came back as -1). Safe pattern: GET the connection, drop the read-only fields (`@type`, id, orgId, create/update/majorUpdateTime, createdBy/updatedBy, federatedId, connectorStatus, shortDescription, baseType, internal, isRtAttrsRefreshRequired, supportsCCIMultiGroup, metadataBrowsable, supportLabels, vaultEnabled, vaultEnabledParams, instanceDisplayName), overlay the changes, merge `connParams` key by key into the current connParams, set `@type: connection` and POST the whole object. Refines [L-CONN-006](../connections/L-CONN-006.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
