---
type: "IDMC Lesson"
title: "Three-tier MCP tool design: read, preview-then-confirm write, destructive with a resolved preview"
description: "Write tools return a preview (per field current vs proposed, or the resolved name and status of every run they would kill) unless `confirm=true`, so exploration never changes production."
tags: ["claude-method", "pattern"]
x-idmc-id: "L-METHOD-162"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Three-tier MCP tool design: read, preview-then-confirm write, destructive with a resolved preview

Write tools return a preview (per field current vs proposed, or the resolved name and status of every run they would kill) unless `confirm=true`, so exploration never changes production. Docstrings are the contract the model reads: state the blast radius, say where each id legally comes from (v3 federated id vs v2 id), and keep the order of operation in the module and tool docstrings. A stale docstring (resume said 'SUSPENDED or FAILED') counts as a bug. Delete tools that duplicate a push signal. Audit the principle against the code: here `run_mapping_task` was the one ungated write, and the README lists it as a defect. Refines [L-METHOD-013](../claude-method/L-METHOD-013.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
