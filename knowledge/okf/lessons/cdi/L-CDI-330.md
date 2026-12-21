---
type: "IDMC Lesson"
title: "Read transformation order and connection parameterization from mttask parameters[], not the mapping"
description: "mttask `parameters[]` and the mapping's `parameters[]` can list Source and Target in different orders, and `GET /api/v2/mapping/<id>` has no reliable path, location or folder, so build task documentation from the task."
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-330"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read transformation order and connection parameterization from mttask parameters[], not the mapping

mttask `parameters[]` and the mapping's `parameters[]` can list Source and Target in different orders, and `GET /api/v2/mapping/<id>` has no reliable path, location or folder, so build task documentation from the task. The transformation name is `parameters[].name` stripped of the surrounding `$` (label is often just the connection's display label). Connection parameterization appears as `uiProperties.connectionParameterized` (the STRING "true"/"false", not a boolean), `uiProperties.connDefault` (default connection name), `uiProperties.paramName`, `uiProperties['paramType-mapping']=="Connection"`, and `runtimeParameterData.connectionParameterName` / `isConnectionRuntimeParameter` (boolean). These keys are not in the public field table; parse defensively. Refines [L-CDI-007](../cdi/L-CDI-007.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
