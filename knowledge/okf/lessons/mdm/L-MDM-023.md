---
type: "IDMC Lesson"
title: "Send source-system updates to entity-xref, never to the master entity"
description: "Source-system updates belong on `/business-entity/public/api/v1/entity-xref/{...}` (GET, PUT and PATCH documented, not exercised); writing source data onto the master `entity` resource corrupts the master record."
tags: ["mdm", "law"]
x-idmc-id: "L-MDM-023"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Send source-system updates to entity-xref, never to the master entity

Source-system updates belong on `/business-entity/public/api/v1/entity-xref/{...}` (GET, PUT and PATCH documented, not exercised); writing source data onto the master `entity` resource corrupts the master record. PATCH matters only in MDM, on entity and entity-xref.

# Evidence

vendor material and the skill's per-service rule (2026-07-25/26) [doc][^evidence]

[^evidence]: Field evidence
