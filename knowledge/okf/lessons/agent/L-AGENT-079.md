---
type: "IDMC Lesson"
title: "Secure Agent services and connectors can only be enabled in the Administrator UI"
description: "Because `POST /api/v2/agent/service`, `selectiveservices` and `POST /api/v2/agent` with `agentEngines[]` all failed or were silent no-ops, service and connector enablement was treated as a UI-only toggle ('the API is a…"
tags: ["agent", "wall"]
x-idmc-id: "L-AGENT-079"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "deprecated"
superseded_by: "/lessons/agent/L-AGENT-039.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Secure Agent services and connectors can only be enabled in the Administrator UI

Because `POST /api/v2/agent/service`, `selectiveservices` and `POST /api/v2/agent` with `agentEngines[]` all failed or were silent no-ops, service and connector enablement was treated as a UI-only toggle ('the API is a silent no-op'). The runtime-environment selections GET/PUT with `IDS-SESSION-ID` does it headless. Was believed 2026-07-04 to 2026-09-22; overturned by [L-AGENT-039](../agent/L-AGENT-039.md).

# Evidence

Overturned by a proven PUT with read-back (2026-09-28)[^evidence]

[^evidence]: Field evidence
