---
type: "IDMC Lesson"
title: "Read a connector's field names from the agent-side manifest instead of guessing"
description: "Every CCI connector ships its attribute list on the agent: `grep -o '\"attributeName\":\"[a-zA-Z_]*\"' <agent_home>/downloads/package-<CONNECTOR>.<ver>/CCIManifest.txt`, or the plugin XML under `<agent_home>/downloads/packa…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-003"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-16"}]
stale_after: "2027-01-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read a connector's field names from the agent-side manifest instead of guessing

Every CCI connector ships its attribute list on the agent: `grep -o '"attributeName":"[a-zA-Z_]*"' <agent_home>/downloads/package-<CONNECTOR>.<ver>/CCIManifest.txt`, or the plugin XML under `<agent_home>/downloads/package-<CONNECTOR>*/package/rdtm/plugins/*.xml`, which also states whether the type can carry credentials (`HASUSERNAME`/`HASUSERPASSWORD`). The other reliable sources are one UI-created connection of the same type, or a working connection read with `GET /api/v2/connection/<connId>`: copy its key set and change only what you need.

# Evidence

Settled the JDBC V2 and native PostgreSQL key sets (2026-06-27, 2026-07-26); BigQuery V2 from a working GET (2026-09-16)[^evidence]

[^evidence]: Field evidence
