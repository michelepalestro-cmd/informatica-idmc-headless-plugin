---
type: "IDMC Lesson"
title: "Near-zero metered usage means nothing has ever run in the org"
description: "A metering export whose only line is a trivial API Center charge (for example 0.0000133 IPU) independently confirms that no integration job has ever executed in the org; use it as corroborating evidence before diagnosin…"
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Near-zero metered usage means nothing has ever run in the org

A metering export whose only line is a trivial API Center charge (for example 0.0000133 IPU) independently confirms that no integration job has ever executed in the org; use it as corroborating evidence before diagnosing 'broken' runs.

# Evidence

Metering export on a new sub-org (2026-07-26)[^evidence]

[^evidence]: Field evidence
