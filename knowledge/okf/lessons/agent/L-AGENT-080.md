---
type: "IDMC Lesson"
title: "Enabling a connector adapter on an agent has no REST verb, and jar copies do not work"
description: "Mid-September, connector adapters (for example BigQuery V2 and flat file) were believed enable-able only in Administrator."
tags: ["agent", "wall"]
x-idmc-id: "L-AGENT-080"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-09-23"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
status: "deprecated"
superseded_by: "/lessons/agent/L-AGENT-039.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Enabling a connector adapter on an agent has no REST verb, and jar copies do not work

Mid-September, connector adapters (for example BigQuery V2 and flat file) were believed enable-able only in Administrator. The managed MCP `secureagentmanagement` enabled connectors the same day, a CSVFile connection worked headless the next day, and the selections PUT made connector selection fully headless on 2026-09-28. The part that stays true: copying adapter jars into the agent does not enable a connector ([L-CONN-020](../connections/L-CONN-020.md)). Was believed 2026-09-20 to 2026-09-23; overturned by [L-AGENT-039](../agent/L-AGENT-039.md).

# Evidence

MCP enumeration 2026-09-23; CSVFile test green 2026-09-24; selections PUT 2026-09-28[^evidence]

[^evidence]: Field evidence
