---
type: "IDMC Lesson"
title: "The documented MDM runtime plane is headless; the design plane is built for the Business 360 UI"
description: "Headless: record ingest, read by id, source-record (entity-xref) updates, record search and export, Reference 360 search, and the MCP fuzzy match."
tags: ["mdm", "law"]
x-idmc-id: "L-MDM-004"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The documented MDM runtime plane is headless; the design plane is built for the Business 360 UI

Headless: record ingest, read by id, source-record (entity-xref) updates, record search and export, Reference 360 search, and the MCP fuzzy match. No documented route, normally done in the UI: business-entity model authoring (fields, field groups, keys), publishing or deploying the model, registering source systems, match models, merge and survivorship rules (source ranking, trust), running match/merge and other jobs, and steward decisions. Plan the design clicks explicitly and script everything after them. Correction 2026-12-24: model objects and job starts do work over undocumented console routes ([L-MDM-132](../mdm/L-MDM-132.md), [L-MDM-133](../mdm/L-MDM-133.md)).

# Evidence

18 design-plane route shapes 404 with no 405 (2026-07-26/27); runtime calls 201/200 (2026-07-08, 2026-09-28)[^evidence]

[^evidence]: Field evidence
