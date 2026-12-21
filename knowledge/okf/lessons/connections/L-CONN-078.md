---
type: "IDMC Lesson"
title: "JDBC V2 takes credentials in connParams.user like other connectors"
description: "JDBC V2 credentials were sent as `connParams.user` / `password`, copied from other connectors."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-078"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/connections/L-CONN-047.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 takes credentials in connParams.user like other connectors

JDBC V2 credentials were sent as `connParams.user` / `password`, copied from other connectors. The manifest names them `username` and `password`, and `user` does nothing. Was believed until 2026-07-26; overturned by [L-CONN-047](../connections/L-CONN-047.md).

# Evidence

Manifest read (2026-07-26)[^evidence]

[^evidence]: Field evidence
