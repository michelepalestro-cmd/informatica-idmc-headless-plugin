---
type: "IDMC Lesson"
title: "Development, taskflow orchestration and reads are free; runs, previews and scans are metered"
description: "The Measurement Guide says development in any org incurs no compute hours except when it invokes test or run jobs; UI data preview does incur compute hours; Taskflow and Linear Taskflow orchestration of other jobs incur…"
tags: ["ipu-licensing", "law"]
x-idmc-id: "L-IPU-005"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-03"}]
stale_after: "2027-01-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Development, taskflow orchestration and reads are free; runs, previews and scans are metered

The Measurement Guide says development in any org incurs no compute hours except when it invokes test or run jobs; UI data preview does incur compute hours; Taskflow and Linear Taskflow orchestration of other jobs incurs no compute hours (the tasks it runs do). Recorded as 0 IPU in practice: creating or editing mapping tasks, connections, schedules and catalog-source configs, migration clones and imports, connection create/test/delete, user groups and role bindings, and metering-export reads. Billable: task runs, catalog scans and profiles, DaaS lookups, serverless runtime hours, and every backing service call behind a managed MCP tool (MCP itself was not metered during the preview, so an agent looping on prompts can burn real IPUs while the MCP line reads zero). Do not stall author-time work behind a spend gate.

# Evidence

Documented (Measurement Guide); observed 0-IPU author-time work (2026-07-04 to 2026-07-26)[^evidence]

[^evidence]: Field evidence
