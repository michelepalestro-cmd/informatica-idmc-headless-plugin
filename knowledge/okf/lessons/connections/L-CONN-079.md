---
type: "IDMC Lesson"
title: "If a connector appears in GET /api/v2/connector, the org can use it"
description: "The connector list (hundreds of types) was read as the org's usable set."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-079"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-021.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# If a connector appears in GET /api/v2/connector, the org can use it

The connector list (hundreds of types) was read as the org's usable set. It is a type catalog; the agent's selections and adapter registry decide what runs. Was believed until 2026-07-26; overturned by [L-CONN-021](../connections/L-CONN-021.md).

# Evidence

Adapter registry inspected (2026-07-26)[^evidence]

[^evidence]: Field evidence
