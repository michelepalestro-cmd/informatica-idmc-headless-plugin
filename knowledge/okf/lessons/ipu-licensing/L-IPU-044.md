---
type: "IDMC Lesson"
title: "What counts against the job limit is not what bills IPUs"
description: "Taskflow runs count as jobs even though taskflow orchestration incurs no compute hours (L-IPU-005)."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-044"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# What counts against the job limit is not what bills IPUs

Taskflow runs count as jobs even though taskflow orchestration incurs no compute hours ([L-IPU-005](../ipu-licensing/L-IPU-005.md)). Calls to the address-verification MCP tool do not appear as IDMC jobs and do not count against the job limit, though they still consume the service's metered units. CAI processes and a running CDC job kept working at the cap. Budget jobs and IPUs as two separate ledgers.

# Evidence

Activity log and cap behaviour (2026-09-28); Measurement Guide[^evidence]

[^evidence]: Field evidence
