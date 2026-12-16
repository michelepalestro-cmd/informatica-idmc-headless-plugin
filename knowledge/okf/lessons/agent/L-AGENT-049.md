---
type: "IDMC Lesson"
title: "Data Quality runs inside the Data Integration Server"
description: "Enabling Data Quality adds no separate DQ app directory on the agent: the DQ runtime lives inside Data_Integration_Server (the DIS version bumps when DQ is enabled) with DQ libraries under `<DIS>/.../ICS/main/DQ`."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-049"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-27"}]
stale_after: "2026-10-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Data Quality runs inside the Data Integration Server

Enabling Data Quality adds no separate DQ app directory on the agent: the DQ runtime lives inside Data_Integration_Server (the DIS version bumps when DQ is enabled) with DQ libraries under `<DIS>/.../ICS/main/DQ`. Troubleshoot DQ runs through the DIS logs.

# Evidence

DQ libraries found under DIS; DIS version bumped on enablement (2026-06-27)[^evidence]

[^evidence]: Field evidence
