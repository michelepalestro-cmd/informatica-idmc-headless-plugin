---
type: "IDMC Lesson"
title: "A new add-on connector type is registered in the org by one UI-created connection"
description: "The connector package can be on the agent while the cloud-side connector type is not yet registered for the org; then `POST /api/v2/connection` fails with 403 'no connector with type=<shortName>' (for example `GoogleBig…"
tags: ["connections", "wall", "403", "APP_10519"]
x-idmc-id: "L-CONN-005"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A new add-on connector type is registered in the org by one UI-created connection

The connector package can be on the agent while the cloud-side connector type is not yet registered for the org; then `POST /api/v2/connection` fails with 403 'no connector with type=<shortName>' (for example `GoogleBigQueryV2`) or APP_10519 'connection type not valid', for every body shape (full CCI with GUID and instanceName, type=shortName, no instanceName, instanceName=GUID). Creating ONE connection of that type in Administrator > Connections registers it; afterwards the same REST body creates and manages connections of that type. Proven in July 2026 for BigQuery V2 and native PostgreSQL; not re-tested since connector selection became headless ([L-AGENT-039](../agent/L-AGENT-039.md)), which may or may not register the type.

# Evidence

403 on four body shapes, then 200 after one UI-created connection (2026-06-28 to 2026-07-08)[^evidence]

[^evidence]: Field evidence
