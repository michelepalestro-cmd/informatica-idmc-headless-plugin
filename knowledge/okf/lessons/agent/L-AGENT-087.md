---
type: "IDMC Lesson"
title: "The BigQuery V2 403 APP_105060 and the PostgreSQL 'connector not registered' errors are permanent walls"
description: "Adapter errors on one agent were declared permanent runtime walls."
tags: ["agent", "wall", "403", "APP_105060"]
x-idmc-id: "L-AGENT-087"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-23"}]
stale_after: "2027-01-21"
status: "deprecated"
superseded_by: "/lessons/agent/L-AGENT-045.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The BigQuery V2 403 APP_105060 and the PostgreSQL 'connector not registered' errors are permanent walls

Adapter errors on one agent were declared permanent runtime walls. After the agent was re-provisioned on a newer core, all four affected connections tested green. Was believed 2026-09-21 to 2026-09-22; overturned by [L-AGENT-045](../agent/L-AGENT-045.md).

# Evidence

4/4 tests green (2026-09-23)[^evidence]

[^evidence]: Field evidence
