---
type: "IDMC Lesson"
title: "JDBC V2 targets ignore truncateTarget: use runtimeAttrs \"Pre SQL\" (with the space)"
description: "A task writing through JDBC V2 does not honour `truncateTarget`."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-171"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# JDBC V2 targets ignore truncateTarget: use runtimeAttrs "Pre SQL" (with the space)

A task writing through JDBC V2 does not honour `truncateTarget`. For a full reload, set the target's `runtimeAttrs` to `{"Pre SQL": "TRUNCATE TABLE <t>"}`; the key needs the space, and `preSQL`/`PreSQL` are silently ignored. The MySQL JDBC jar goes in the agent's `ext/connectors/thirdparty/informatica.jdbc_v2/common`. The Pre SQL runs before the source is read, so a failed read leaves the target empty: see [L-CDI-208](../cdi/L-CDI-208.md) before relying on it for objects that downstream readers refresh from.

# Evidence

a landing lane into a MySQL-protocol warehouse ran full reloads this way; a failed source login left a lane's targets empty after the truncate (2026-09-26)[^evidence]

[^evidence]: Field evidence
