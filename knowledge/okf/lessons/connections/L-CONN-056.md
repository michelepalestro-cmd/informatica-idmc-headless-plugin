---
type: "IDMC Lesson"
title: "JDBC V2 targets ignore truncateTarget: use the 'Pre SQL' runtime attribute, with the space"
description: "For a full reload through JDBC V2 set the target's `runtimeAttrs` to `{\"Pre SQL\": \"TRUNCATE TABLE <t>\"}`."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-056"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 targets ignore truncateTarget: use the 'Pre SQL' runtime attribute, with the space

For a full reload through JDBC V2 set the target's `runtimeAttrs` to `{"Pre SQL": "TRUNCATE TABLE <t>"}`. The key must be exactly `Pre SQL` with the space; `preSQL` and `PreSQL` are silently ignored. The Pre SQL runs before the source is read, so a failed read leaves the target empty: for reloads that downstream objects refresh from, prefer a stage-and-swap or a key-sync mirror ([L-CDI-208](../cdi/L-CDI-208.md)).

# Evidence

Reloads truncate as expected (2026-09-24/26); a failed source login after the truncate left a lane's targets empty (2026-09-26)[^evidence]

[^evidence]: Field evidence
