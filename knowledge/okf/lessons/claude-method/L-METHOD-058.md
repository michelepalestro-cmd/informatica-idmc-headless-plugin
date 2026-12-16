---
type: "IDMC Lesson"
title: "Build IDMC observability collectors that cannot lie"
description: "A read-only exporter pulls v2/v3 platform data and catalog search counts on a schedule into snapshot tables (features, connectors, catalog sources, scan jobs, KPIs) with a snapshot timestamp."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-058"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Build IDMC observability collectors that cannot lie

A read-only exporter pulls v2/v3 platform data and catalog search counts on a schedule into snapshot tables (features, connectors, catalog sources, scan jobs, KPIs) with a snapshot timestamp. Iterate every runtime environment from `GET /api/v2/runtimeEnvironment` (no break after the first) and stamp an environment column on every row; append to time-series tables (job runs, agent health) and replace only status snapshots; run exactly one scheduled writer (a stale second writer re-polluted snapshots); name probe assets with markers (`zz_`, `_probe`, `deleteme`) and filter them out of KPIs; label proxy estimates `estimate=true, billed=false` next to billed metering rows.

# Evidence

Multi-environment rows appeared only after all-environment iteration; a stale second writer was found and removed[^evidence]

[^evidence]: Field evidence
